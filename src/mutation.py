"""Edit operators on fact bodies. The same operators are used (a) to inject faults and
(b) as the edit neighbourhood of the repair search; templates only add/remove constraints."""
import re
from .alloy_utils import parse_sig_fields

# (regex for the token, list of replacements, operator family)
OPERATORS = [
    (r"\ball\b", ["some"], "quantifier"),
    (r"\bsome\b", ["all", "one", "lone", "no"], "quantifier/multiplicity"),
    (r"\bone\b", ["lone", "some"], "multiplicity"),
    (r"\blone\b", ["one", "some"], "multiplicity"),
    (r"\bno\b", ["some", "lone"], "multiplicity"),
    (r"\bin\b", ["="], "in<->="),
    (r"(?<![<>=!])=(?![>=])", ["in"], "in<->="),
    (r"\+", ["&"], "union<->intersection"),
    (r"&", ["+"], "union<->intersection"),
    (r"-(?!>)", ["+"], "diff->union"),
    (r"\band\b", ["or"], "and<->or"),
    (r"\bor\b", ["and"], "and<->or"),
    (r"<=", ["<"], "comparison"),
    (r">=", [">"], "comparison"),
]


def token_edits(facts, fact_indices):
    """Single-token replacement edits inside the given facts."""
    for fi in fact_indices:
        name, body = facts[fi]
        for pattern, repls, family in OPERATORS:
            for m in re.finditer(pattern, body):
                for r in repls:
                    new_body = body[:m.start()] + r + body[m.end():]
                    new = list(facts)
                    new[fi] = (name, new_body)
                    yield new, f"{name}: '{m.group(0)}'->'{r}' ({family})"


def drop_edits(facts, fact_indices):
    for fi in fact_indices:
        new = facts[:fi] + facts[fi + 1:]
        yield new, f"drop fact {facts[fi][0]}"


def template_edits(base, facts):
    """Add-constraint templates instantiated from the sig fields of the model."""
    k = 0
    for sig, f, tgt in parse_sig_fields(base):
        bodies = [
            f"all x: {sig} | one x.{f}", f"all x: {sig} | lone x.{f}", f"all x: {sig} | some x.{f}",
            f"all y: {tgt} | lone {f}.y", f"all y: {tgt} | some {f}.y",
        ]
        if sig == tgt:
            bodies += [f"no x: {sig} | x in x.^{f}", f"no x: {sig} | x in x.{f}", f"{f} = ~{f}"]
        for b in bodies:
            if any(b == fb for _, fb in facts):
                continue
            k += 1
            yield facts + [(f"Tpl{k}", b)], f"add template [{b}]"
