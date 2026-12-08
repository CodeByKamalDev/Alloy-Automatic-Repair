"""External baselines: ARepair and BeAFix, run on the same faults with the same
information as this project's methods (the SEEN commands only), then judged by
the SAME evaluation as every other method (held-out commands + bounded
equivalence at scope 4). Results are appended to the dataset's raw result file
with method = "AREPAIR" / "BEAFIX", so --report and --stats include them.

  bash baselines/setup_baselines.sh                 (once)
  python -m src.main --dataset a4f --external-baselines
  python -m src.main --external-baselines           (hand-written models: BeAFix only)

How each tool gets the problem
  ARepair  needs AUnit tests (a concrete world + expected outcome). The Alloy4Fun
           models' tests are exactly that, so every seen command becomes
               pred tK {...}   run tK for 3 expect 1   (world must be allowed)
                               run tK for 3 expect 0   (world must not be allowed)
           The hand-written models' tests are properties (assertions), which ARepair
           cannot take -> ARepair is reported as not applicable there.
  BeAFix   repairs expressions marked {#m#() ...} and uses commands with `expect`
           as its oracle. Every fact body is marked (BeAFix gets no localization
           from us) and the seen commands are given with their expected outcome.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from . import dataset as ds
from .alloy_utils import _match_brace, render, split_facts
from .equivalence import equivalent
from .validator import evaluate, save_cache

TOOLS = Path("baselines/tools")
AREPAIR = TOOLS / "ARepair"
BEAFIX = TOOLS / "BeAFix-2.8.7.jar"
TIMEOUT = int(__import__("os").environ.get("EXTERNAL_TIMEOUT", 300))   # seconds per fault and tool
SEP = ";" if __import__("os").name == "nt" else ":"


# ---------------------------------------------------------------------------
# inputs
# ---------------------------------------------------------------------------
def seen_commands(tests):
    """[(label, kind, target, scope_text)] of the seen commands."""
    out = []
    for m in re.finditer(r"^(seen_\w+):\s*(check|run)\s+(\w+)\s+(for\s+.*)$", tests, re.M):
        out.append(m.groups())
    return out


def _test_preds(tests):
    """The pred/assert definitions of tests.als (everything except commands)."""
    return "\n".join(l for l in tests.splitlines() if not re.match(r"^\w+:\s*(check|run)\b", l)) + "\n"


def arepair_tests(tests):
    """AUnit test file from the seen commands of an Alloy4Fun model."""
    lines = []
    preds = _test_preds(tests)
    for label, kind, target, scope in seen_commands(tests):
        if kind == "run" and re.match(r"t\d+$", target):
            lines.append(f"run {target} {scope} expect 1")
        elif kind == "check" and target.startswith("Not_"):
            lines.append(f"run {target[4:]} {scope} expect 0")
        else:
            return None                      # property test: not AUnit
    # ARepair only treats predicates whose name starts with "test" as tests
    return re.sub(r"\bt(\d+)\b", r"test\1", preds + "\n".join(lines) + "\n")


def beafix_model(faulty_text, tests, marks=None):
    """Faulty model with fact bodies marked ({#m#() ...}), plus the seen commands with `expect`.
    BeAFix expects the suspicious locations to be marked (as in its own evaluation), so when
    the faulty facts are known (`marks`) only those are marked; otherwise every fact is."""
    base, facts = split_facts(faulty_text)
    if marks and not any(n in marks for n, _ in facts):
        marks = None
    marked = [(n, "{#m#() " + b + "}" if not marks or n in marks else b) for n, b in facts]
    cmds = [f"{kind} {target} {scope} expect {0 if kind == 'check' else 1}"
            for _, kind, target, scope in seen_commands(tests)]
    return render(base, marked) + "\n" + _test_preds(tests) + "\n".join(cmds) + "\n"


def unmark(text):
    """Remove any leftover {#m#(...) expr} marks: keep expr in parentheses."""
    while True:
        m = re.search(r"\{\s*#m#\([^)]*\)", text)
        if not m:
            return text
        end = _match_brace(text, m.start())
        text = text[:m.start()] + "(" + text[m.end():end] + ")" + text[end + 1:]


# ---------------------------------------------------------------------------
# running the tools
# ---------------------------------------------------------------------------
def run_arepair(faulty_text, tests, scope=3):
    aunit = arepair_tests(tests)
    if aunit is None:
        return dict(status="not-applicable", reason="ARepair needs AUnit (instance) tests; "
                                                     "this model has property tests")
    jars = ["build", "libs/alloy.jar", "libs/aparser-1.0.jar"] + \
        sorted(str(p.relative_to(AREPAIR)) for p in (AREPAIR / "deps").glob("*.jar"))
    cp = SEP.join(str((AREPAIR / j).resolve()) for j in jars)
    work = Path(tempfile.mkdtemp())
    try:
        (work / ".hidden").mkdir()
        (work / "model.als").write_text(faulty_text, encoding="utf-8")
        (work / "tests.als").write_text(aunit, encoding="utf-8")
        t0 = time.perf_counter()
        try:
            p = subprocess.run(["java", f"-Djava.library.path={(AREPAIR / 'sat-solvers').resolve()}",
                                "-cp", cp, "patcher.Patcher", "-m", "model.als", "-t", "tests.als",
                                "-s", str(scope), "-c", "3", "-g", "all-combinations", "-e",
                                "-h", "1000", "-p", "10", "-d", "10000"],
                               cwd=work, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=TIMEOUT)
            out = p.stdout + p.stderr
        except subprocess.TimeoutExpired:
            return dict(status="timeout", seconds=TIMEOUT, candidates=0)
        sec = time.perf_counter() - t0
        tried = sum(int(x) for x in re.findall(r"number of combinations tried: (\d+)", out))
        fixed = "All tests pass." in out and (work / ".hidden" / "fix.als").exists()
        return dict(status="plausible" if fixed else "no-repair", seconds=sec, candidates=tried,
                    repaired=(work / ".hidden" / "fix.als").read_text(encoding="utf-8") if fixed else None)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def run_beafix(faulty_text, tests, marks=None):
    work = Path(tempfile.mkdtemp())
    try:
        model = work / "model.als"
        model.write_text(beafix_model(faulty_text, tests, marks), encoding="utf-8")
        t0 = time.perf_counter()
        try:
            # The BeAFix release jar does not bundle SAT4J: without it every candidate fails with
            # NoClassDefFoundError and is reported as invalid. Alloy's jar provides it.
            sat = AREPAIR / "libs" / "alloy.jar"
            if not sat.exists():
                sat = Path(os.environ.get("ALLOY_JAR", "alloy.jar"))
            cp = str(BEAFIX.resolve()) + SEP + str(sat.resolve())
            p = subprocess.run(["java", "-Djava.awt.headless=true", "-cp", cp,
                                "edu.mit.csail.sdg.alloy4whole.AStrykerCLI", str(model), "REPAIR",
                                "--timeout", str(max(1, TIMEOUT // 60)), "--maxdepth", "3"],
                               cwd=work, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=TIMEOUT + 60)
            out = p.stdout + p.stderr
        except subprocess.TimeoutExpired:
            return dict(status="timeout", seconds=TIMEOUT, candidates=0)
        sec = time.perf_counter() - t0
        rep = work / "model_repair.als"
        m = re.search(r"Examined:\s*(\d+)", out)
        fixed = "REPAIR FOUND" in out and rep.exists()
        return dict(status="plausible" if fixed else "no-repair", seconds=sec,
                    candidates=int(m.group(1)) if m else 0,
                    repaired=unmark(rep.read_text(encoding="utf-8")) if fixed else None)
    finally:
        shutil.rmtree(work, ignore_errors=True)


# ---------------------------------------------------------------------------
# driver
# ---------------------------------------------------------------------------
def run_external(dataset="handwritten", seed=None, tools=("AREPAIR", "BEAFIX")):
    from .main import models, raw_path
    if not (AREPAIR / "build" / "patcher").exists() or not BEAFIX.exists():
        raise SystemExit("external tools not installed — run:  bash baselines/setup_baselines.sh")
    raw = raw_path(seed, dataset)
    records = json.loads(raw.read_text(encoding="utf-8")) if raw.exists() else []
    done = {(r["model"], r["fault"], r["method"]) for r in records}
    for m in models():
        spec, tests = ds.load_model(m)
        base, _ = split_facts(spec)
        fdir = ds.faults_dir(m, seed)
        if not (fdir / "index.json").exists():
            continue
        for f in json.loads((fdir / "index.json").read_text(encoding="utf-8")):
            ftext = (fdir / f"{f['id']}.als").read_text(encoding="utf-8")
            for tool in tools:
                if (m, f["id"], tool) in done:
                    continue
                marks = {str(i).split(":")[0].strip() for i in f.get("injected", [])}
                r = run_arepair(ftext, tests) if tool == "AREPAIR" else run_beafix(ftext, tests, marks)
                if r["status"] == "not-applicable":       # not counted as a failure
                    print(m, f["id"], tool, "not applicable:", r["reason"], flush=True)
                    continue
                rec = dict(model=m, fault=f["id"], order=f["order"], method=tool,
                           plausible=False, candidates=r.get("candidates", 0),
                           seconds=round(r.get("seconds", 0.0), 3), edit_size=0, edits=[],
                           held_pass=None, equivalent=None, correct=False, overfit=False,
                           tool_status=r["status"], external=True)
                if seed is not None:
                    rec["seed"] = seed
                if r.get("repaired"):
                    # keep the reference's signatures/predicates, take the tool's facts
                    _, rfacts = split_facts(r["repaired"])
                    rtext = render(base, rfacts)
                    rec["repaired_facts"] = rfacts          # used by --review-sheet / --independent-check
                    ev = evaluate(rtext, tests)
                    if ev is not None:
                        rec["plausible"] = bool(ev[0] == ev[1])    # re-checked with our Alloy 6
                        rec["seen_pass"] = bool(ev[0] == ev[1])
                        rec["held_pass"] = bool(ev[2] == ev[3])
                        eq = equivalent(spec, rtext, scope=4)
                        rec["equivalent"] = eq
                        rec["overfit"] = bool(rec["seen_pass"] and not rec["held_pass"])
                        rec["correct"] = bool(rec["seen_pass"] and rec["held_pass"] and eq is True)
                        rec["edit_size"] = sum(1 for (n, b), (n2, b2) in
                                               zip(sorted(split_facts(ftext)[1]), sorted(rfacts))
                                               if " ".join(b.split()) != " ".join(b2.split()))
                        if eq is None:
                            rec["equivalence_error"] = True
                    else:
                        rec["validation_error"] = True
                records.append(rec)
                print(m, f["id"], tool, r["status"], "correct" if rec["correct"] else "", flush=True)
            raw.parent.mkdir(parents=True, exist_ok=True)
            raw.write_text(json.dumps(records, indent=1, ensure_ascii=False), encoding="utf-8")
            save_cache()
