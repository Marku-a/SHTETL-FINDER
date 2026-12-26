#!/usr/bin/env python3
"""Print search patterns for a surname: one-letter wildcards and spelling swaps."""
import argparse
import re

GROUPS = [
    ("cz", "ch", "tsch", "tch"), ("sz", "sh", "sch"), ("w", "v"), ("k", "c", "ck"),
    ("s", "z"), ("i", "y", "j"), ("ks", "x"), ("u", "ó", "oo"), ("rz", "ż"),
    ("ł", "l"), ("e", "a"),
]


def wildcards(name):
    """Replace one letter at a time with '?'. Letters only."""
    out = [name[:i] + "?" + name[i + 1:] for i, c in enumerate(name) if c.isalpha()]
    return list(dict.fromkeys(out))


def swaps(name):
    """Spellings that differ from the name by one likely swap."""
    low, out = name.lower(), []
    for group in GROUPS:
        for a in group:
            for m in re.finditer(re.escape(a), low):
                # skip a single letter that is part of a longer unit, such as the s in sz
                unit = any(len(g) > len(a) and low.startswith(g, s)
                           for gr in GROUPS for g in gr
                           for s in range(max(0, m.start() - len(g) + 1), m.start() + 1)
                           if s + len(g) >= m.end())
                if unit:
                    continue
                out += [low[:m.start()] + b + low[m.end():] for b in group if b != a]
    return [w.capitalize() for w in dict.fromkeys(out) if w != low]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("surname")
    a = p.parse_args()
    print("One-letter wildcards:", *wildcards(a.surname), sep="\n  ")
    print("Likely spellings (search ideas, not evidence):", *swaps(a.surname), sep="\n  ")
