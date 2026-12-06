"""Fault localization: rank facts by lexical overlap with the commands that currently fail."""
import re
from .alloy_utils import identifiers, parse_blocks


def command_vocab(tests):
    """label -> identifiers used by the assertion/predicate that the command runs."""
    asserts, preds = parse_blocks(tests, "assert"), parse_blocks(tests, "pred")
    vocab = {}
    for m in re.finditer(r"^(\w+):\s*(check|run)\s+(\w+)", tests, re.M):
        label, _, target = m.groups()
        vocab[label] = identifiers(asserts.get(target) or preds.get(target) or "")
    return vocab


def rank_facts(facts, failing, vocab):
    """Return (ranked fact indices, scores). Score = overlap with the vocabulary of failing commands."""
    scores = []
    for _, body in facts:
        ids = identifiers(body)
        scores.append(sum(len(ids & vocab.get(c, set())) for c in failing))
    order = sorted(range(len(facts)), key=lambda i: (-scores[i], i))
    return order, scores
