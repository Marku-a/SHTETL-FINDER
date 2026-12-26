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


def spell(n):
    """The usual letters for a number up to 999."""
    out = ""
    for v, c in sorted(((v, c) for c, v in VALUES.items()), reverse=True):
        while n >= v:
            if n in (15, 16):
                return out + "ט" + spell(n - 9)
            out, n = out + c, n - v
    return out


def options(kind, text):
    """Numbers that a partly worn day or year can be. '?' stands for one letter."""
    chars = letters(text)
    if not chars:
        raise ValueError("write the letters in Hebrew, with ? for each one you are not sure of")
    if kind == "year" and len(chars) > 3 and chars[0] in "ה?" and chars[1] in "ת?":
        tries = (chars, chars[1:])
    else:
        tries = (chars,)
    out = []
    for n in range(1, 31) if kind == "day" else range(400, 800):
        forms = {spell(n)}
        if n % 100 in (15, 16):
            forms.add(spell(n - n % 100) + "י" + spell(n % 10))
        # the order of the letters is sometimes changed to avoid or make a word
        forms |= {f[:-2] + f[-1] + f[-2] for f in forms if kind == "year" and len(f) > 2}
        if any(len(f) == len(t) and all(a in ("?", b) for a, b in zip(t, f)) for f in forms for t in tries):
            out.append(n)
    return out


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
    w = s.add_parser("options", help="what a partly worn day or year can be")
    w.add_argument("kind", choices=("day", "year"))
    w.add_argument("letters", help="? for each letter you are not sure of")
    o = p.parse_args()
    if o.cmd == "acrostic":
        with open(o.file, encoding="utf-8") as f:
            print(acrostic(f.read().splitlines(), [n for n in o.names.split(",") if n.strip()]))
    elif o.cmd == "options":
        try:
            found = options(o.kind, o.letters)
        except ValueError as e:
            p.error(str(e))
        print(", ".join(f"{spell(n)} = {n if o.kind == 'day' else 5000 + n}" for n in found)
              or "Nothing fits. Check the letters that you marked as clear.")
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
