"""Light-weight parsing helpers for Alloy specifications (facts, sigs, identifiers)."""
import re

KEYWORDS = {
    "all", "some", "no", "one", "lone", "set", "sig", "fact", "pred", "assert", "check", "run",
    "for", "in", "and", "or", "not", "implies", "iff", "else", "disj", "let", "extends", "abstract",
    "univ", "none", "iden", "Int", "but", "exactly", "this", "seq", "sum", "expect",
}


def _match_brace(text, open_pos):
    depth = 0
    for i in range(open_pos, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i
    raise ValueError("unbalanced braces")


def split_facts(text):
    """Return (base_text_without_facts, [(name, body), ...]) preserving fact order."""
    facts, base, pos = [], [], 0
    for m in re.finditer(r"\bfact\b\s*(\w+)?\s*\{", text):
        if m.start() < pos:
            continue
        end = _match_brace(text, m.end() - 1)
        base.append(text[pos:m.start()])
        facts.append((m.group(1) or f"anon{len(facts)}", text[m.end():end].strip()))
        pos = end + 1
    base.append(text[pos:])
    return "".join(base).strip() + "\n", facts


def render(base, facts):
    parts = [base]
    for name, body in facts:
        parts.append(f"fact {name} {{\n  {body}\n}}\n")
    return "\n".join(parts)


def identifiers(text):
    return {w for w in re.findall(r"[A-Za-z_]\w*", text) if w not in KEYWORDS}


def parse_blocks(text, kind):
    """Map name -> body for `pred name {..}` / `assert name {..}` blocks."""
    out = {}
    for m in re.finditer(rf"\b{kind}\b\s+(\w+)\s*(?:\[[^\]]*\])?\s*\{{", text):
        end = _match_brace(text, m.end() - 1)
        out[m.group(1)] = text[m.end():end]
    return out


def parse_sig_fields(base):
    """Yield (sig, field, target) for simple binary fields `f: [mult] Target`."""
    res = []
    for m in re.finditer(r"\bsig\s+(\w+)(?:\s+extends\s+\w+)?\s*\{([^}]*)\}", base):
        for fld in m.group(2).split(","):
            fm = re.match(r"\s*(\w+)\s*:\s*(?:set|one|lone|some)?\s*(\w+)\s*$", fld)
            if fm:
                res.append((m.group(1), fm.group(1), fm.group(2)))
    return res
