"""Run Alloy Analyzer (exec, JSON receipt) and report a pass/fail verdict per command."""
import hashlib, json, os, subprocess, tempfile, time, shutil
from pathlib import Path

ALLOY_JAR = Path(os.environ.get("ALLOY_JAR", "alloy.jar"))
JAVA_FLAGS = ["-Xshare:auto", "-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC", "-Djava.awt.headless=true"]
CACHE_FILE = Path("results/cache.json")
_cache = json.loads(CACHE_FILE.read_text()) if CACHE_FILE.exists() else {}


def save_cache():
    CACHE_FILE.parent.mkdir(exist_ok=True)
    CACHE_FILE.write_text(json.dumps(_cache))


def run_alloy(text, timeout=60):
    """Return ({cmd: {'type','has_instance'}}, seconds) or (None, seconds) on error/timeout."""
    key = hashlib.sha1(text.encode()).hexdigest()
    if key in _cache:
        return _cache[key]["res"], _cache[key]["sec"]
    if not ALLOY_JAR.exists():
        raise FileNotFoundError(f"Alloy JAR not found: {ALLOY_JAR} (set ALLOY_JAR)")
    tmp = Path(tempfile.mkdtemp())
    try:
        src = tmp / "m.als"
        src.write_text(text, encoding="utf-8")
        t0 = time.perf_counter()
        try:
            p = subprocess.run(["java", *JAVA_FLAGS, "-jar", str(ALLOY_JAR), "exec", "-q", "-f", "-t", "json",
                                "-o", str(tmp / "out"), str(src)], capture_output=True, text=True, timeout=timeout)
            ok = p.returncode == 0 and (tmp / "out" / "receipt.json").exists()
        except subprocess.TimeoutExpired:
            ok = False
        sec = time.perf_counter() - t0
        res = None
        if ok:
            rec = json.loads((tmp / "out" / "receipt.json").read_text())
            res = {n: {"type": c["type"], "has_instance": bool(c.get("solution") and c["solution"][0].get("instances"))}
                   for n, c in rec["commands"].items()}
        _cache[key] = {"res": res, "sec": sec}
        return res, sec
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def verdicts(res):
    """check passes when no counterexample exists; run passes when an instance exists."""
    return {n: (not r["has_instance"]) if r["type"] == "check" else r["has_instance"] for n, r in res.items()}


def evaluate(text, tests):
    """-> (seen_pass, seen_total, held_pass, held_total, seconds); None if the spec does not compile."""
    res, sec = run_alloy(text + "\n" + tests)
    if res is None:
        return None
    v = verdicts(res)
    seen = [ok for n, ok in v.items() if n.startswith("seen_")]
    held = [ok for n, ok in v.items() if n.startswith("held_")]

    # Both test groups must contain at least one command.
    if not seen or not held:
        return None

    return sum(seen), len(seen), sum(held), len(held), sec
