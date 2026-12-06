"""Guided repair search (mutation + templates + localization) and the baselines/ablations."""
import random
import re
from .alloy_utils import render
from .localization import command_vocab, rank_facts
from .mutation import token_edits, drop_edits, template_edits
from .validator import run_alloy, verdicts

# beam / first_improve / use_loc / use_tpl / use_drop
METHODS = {
    "PROPOSED": dict(beam=3, first_improve=False, use_loc=True, use_tpl=True, use_drop=True),
    "NO_LOC": dict(beam=3, first_improve=False, use_loc=False, use_tpl=True, use_drop=True),
    "NO_TPL": dict(beam=3, first_improve=False, use_loc=True, use_tpl=False, use_drop=True),
    "MUT_ONLY": dict(beam=1, first_improve=True, use_loc=False, use_tpl=False, use_drop=False),
}
MAX_DEPTH = 3


def seen_only(tests):
    """Remove held-out commands: the search must never see them."""
    return "\n".join(l for l in tests.splitlines() if not l.startswith("held_"))


def _fitness(base, facts, tests_seen):
    res, sec = run_alloy(render(base, facts) + "\n" + tests_seen)
    if res is None:
        return -1, None, sec
    v = verdicts(res)
    return sum(v.values()), v, sec


def _candidates(base, facts, ver, vocab, cfg, rng):
    failing = [c for c, ok in (ver or {}).items() if not ok]
    if cfg["use_loc"]:
        order, scores = rank_facts(facts, failing, vocab)
        hot = [i for i in order if scores[i] > 0]
        cold = [i for i in order if scores[i] == 0]
    else:
        hot, cold = list(range(len(facts))), []

    def edits(idx):
        out = list(token_edits(facts, idx))
        if cfg["use_drop"]:
            out += list(drop_edits(facts, idx))
        return out

    cands = []
    for i in hot:
        cands += edits([i])
    if cfg["use_tpl"]:
        cands += list(template_edits(base, facts))
    for i in cold:
        cands += edits([i])
    if not cfg["use_loc"]:
        rng.shuffle(cands)
    return cands


def repair(base, faulty_facts, tests, method, budget=40, seed=0):
    cfg, rng = METHODS[method], random.Random(seed)
    tests_seen = seen_only(tests)
    vocab = command_vocab(tests_seen)
    score0, ver0, sec0 = _fitness(base, faulty_facts, tests_seen)
    total = len(ver0) if ver0 else 0
    tried, spent = 0, 0.0
    visited = {render(base, faulty_facts)}
    frontier = [(score0, faulty_facts, [], ver0)]
    best = frontier[0]
    for _ in range(MAX_DEPTH):
        nxt = []
        for score, facts, edits, ver in frontier:
            for cand, desc in _candidates(base, facts, ver, vocab, cfg, rng):
                text = render(base, cand)
                if text in visited:
                    continue
                if tried >= budget:
                    break
                visited.add(text)
                s, v, sec = _fitness(base, cand, tests_seen)
                tried += 1
                spent += sec
                entry = (s, cand, edits + [desc], v)
                if s == total:
                    return dict(plausible=True, facts=cand, edits=entry[2], candidates=tried, seconds=spent)
                if s >= 0:
                    nxt.append(entry)
                    if s > best[0]:
                        best = entry
                    if cfg["first_improve"] and s > score:
                        break
        if not nxt or tried >= budget:
            break
        nxt.sort(key=lambda e: (-e[0], len(e[2])))
        frontier = [e for e in nxt if e[0] > frontier[0][0]][:1] if cfg["first_improve"] else nxt[:cfg["beam"]]
        if not frontier:
            break
    return dict(plausible=False, facts=best[1], edits=best[2], candidates=tried, seconds=spent)
