"""Bounded equivalence of two specifications' facts (same sigs/preds), checked with Alloy."""
from .alloy_utils import split_facts
from .validator import run_alloy, verdicts

SCOPE = 4


def equivalent(reference_text, candidate_text, scope=SCOPE):
    base, ref_facts = split_facts(reference_text)
    _, cand_facts = split_facts(candidate_text)
    ref = "\n".join(b for _, b in ref_facts)
    cand = "\n".join(b for _, b in cand_facts)
    model = (f"{base}\npred RefF {{\n{ref}\n}}\npred RepF {{\n{cand}\n}}\n"
             f"assert EqAssert {{ RefF iff RepF }}\neq_check: check EqAssert for {scope}\n")
    res, _ = run_alloy(model)
    return None if res is None else verdicts(res)["eq_check"]
