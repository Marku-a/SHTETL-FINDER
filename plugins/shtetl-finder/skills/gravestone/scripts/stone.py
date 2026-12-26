#!/usr/bin/env python3
"""Gravestone helper: look for names in the letters of the lines, and read Hebrew years."""
import argparse
import unicodedata

FINALS = str.maketrans("ךםןףץ", "כמנפצ")
VALUES = dict(zip("אבגדהוזחטיכלמנסעפצקרשת",
                  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90,
                   100, 200, 300, 400]))
MIN_NAME = 2


def letters(text):
    """Hebrew letters only, finals made regular; '?' stays as an unread letter."""
    text = unicodedata.normalize("NFKD", text).translate(FINALS)
    return "".join(c for c in text if c in VALUES or c == "?")


def sequences(lines):
    rows = [x for x in lines if letters(x)]
    halves = [h for x in rows for h in x.split("/") if letters(h)]
    seq = {"first letters of the lines": [letters(x)[0] for x in rows],
           "last letters of the lines": [letters(x)[-1] for x in rows]}
    if len(halves) > len(rows):
        seq["first letters of the half lines"] = [letters(h)[0] for h in halves]
    return {k: "".join(v) for k, v in seq.items()}


def find(seq, name):
    """Yield (position, clear, worn) for each place the name fits; '?' fits any letter."""
    for i in range(len(seq) - len(name) + 1):
        part = seq[i:i + len(name)]
        if all(p in ("?", n) for p, n in zip(part, name)):
            worn = part.count("?")
            if worn < len(name):
                yield i + 1, len(name) - worn, worn


def verdict(where, size, worn):
    if size <= 3:
        return "short name, may be chance"
    if worn * 2 >= size:
        return "too few readable letters, hypothesis at most"
    if where != "first letters of the lines":
        return "unusual pattern, hypothesis until the photo and another source support it"
    if worn:
        return "worn letters: strong hypothesis only if the name is known from another source"
    return "full match: now check every letter on the photo"


def acrostic(lines, names):
    seqs = sequences(lines)
    out = [f"{k}: {v}" for k, v in seqs.items()]
    hits = 0
    for raw in names:
        name = letters(raw).replace("?", "")
        if len(name) < MIN_NAME:
            out.append(f"skipped '{raw.strip()}': needs at least {MIN_NAME} Hebrew letters")
            continue
        for where, seq in seqs.items():
            for pos, clear, worn in find(seq, name):
                hits += 1
                out.append(f"{raw.strip()}: {where}, starting at {pos}; {clear} clear, "
                           f"{worn} worn. {verdict(where, len(name), worn)}")
    if names and not hits:
        out.append("None of the names fit these patterns. That does not rule out another pattern.")
    return "\n".join(out)


def total_of(text):
    """Plain sum of the letters, for a chronogram."""
    chars = letters(text)
    if not chars or "?" in chars:
        raise ValueError("write only readable Hebrew letters")
    return sum(VALUES[c] for c in chars)


def year(text):
    chars = letters(text)
    if not chars or "?" in chars:
        raise ValueError("write the year in readable Hebrew letters")
    # a leading heh before a hundreds letter stands for the fifth thousand
    if len(chars) > 1 and chars[0] == "ה" and VALUES[chars[1]] >= 100:
        chars = chars[1:]
    total = sum(VALUES[c] for c in chars)
    if total >= 1000:
        raise ValueError("the letters add up to 1000 or more; check which letters are marked")
    return total, 5000 + total


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("acrostic", help="text file: one stone line per line, ? = unread, / = half line")
    a.add_argument("file")
    a.add_argument("--names", default="", help="comma-separated names in Hebrew letters")
    y = s.add_parser("year", help="Hebrew year letters")
    y.add_argument("letters")
    m = s.add_parser("sum", help="add up the marked letters of a chronogram")
    m.add_argument("letters")
    o = p.parse_args()
    if o.cmd == "acrostic":
        with open(o.file, encoding="utf-8") as f:
            print(acrostic(f.read().splitlines(), [n for n in o.names.split(",") if n.strip()]))
    else:
        try:
            if o.cmd == "sum":
                total = total_of(o.letters)
                full = 5000 + total
            else:
                total, full = year(o.letters)
        except ValueError as e:
            p.error(str(e))
        print(f"{total}, as a year without thousands: the Hebrew year {full} (autumn {full - 3761} to autumn {full - 3760})")
