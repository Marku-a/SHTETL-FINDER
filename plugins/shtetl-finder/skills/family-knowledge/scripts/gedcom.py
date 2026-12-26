#!/usr/bin/env python3
"""Read a family tree file (GEDCOM 5.5 or 7): summary, search, one person, direct ancestors, impossible dates."""
import argparse
import datetime as dt
import re
import sys
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

LINE = re.compile(r"^\s*(\d+)\s+(?:(@[^@\s]+@)\s+)?([A-Za-z0-9_]+)(?: (.*))?$")
EVENTS = {
    "BIRT": "Born", "CHR": "Christened", "BAPM": "Baptised", "DEAT": "Died", "BURI": "Buried", "CREM": "Cremated",
    "EMIG": "Emigrated", "IMMI": "Immigrated", "NATU": "Naturalized", "RESI": "Lived", "OCCU": "Trade",
    "CENS": "Census", "EVEN": "Event", "FACT": "Fact", "RELI": "Religion", "TITL": "Title", "EDUC": "Education",
}
MARRIAGE = {"MARR": "Married", "DIV": "Divorced", "ENGA": "Engaged"}
ANSEL_MARKS = {0xE0: "\u0309", 0xE1: "\u0300", 0xE2: "\u0301", 0xE3: "\u0302", 0xE4: "\u0303", 0xE5: "\u0304",
               0xE6: "\u0306", 0xE7: "\u0307", 0xE8: "\u0308", 0xE9: "\u030c", 0xEA: "\u030a", 0xEE: "\u030b",
               0xF0: "\u0327", 0xF1: "\u0328", 0xF2: "\u0323"}
ANSEL_LETTERS = {0xA1: "Ł", 0xA2: "Ø", 0xA3: "Đ", 0xA5: "Æ", 0xA6: "Œ", 0xB1: "ł", 0xB2: "ø", 0xB3: "đ",
                 0xB5: "æ", 0xB6: "œ", 0xB8: "ı", 0xCF: "ß"}
MAX_AGE = 110
OPEN = 9999  # "after 1910" has no last year


class Node:
    def __init__(self, xref, tag, value):
        self.xref, self.tag, self.value, self.kids = xref, tag, value, []

    def all(self, *tags):
        return [k for k in self.kids if k.tag in tags]

    def get(self, tag):
        return next((k.value for k in self.kids if k.tag == tag), "")


def ansel(raw):
    out, marks = [], ""
    for b in raw:
        if b in ANSEL_MARKS:
            marks += ANSEL_MARKS[b]
            continue
        out.append((chr(b) if b < 128 else ANSEL_LETTERS.get(b, "\ufffd")) + marks)
        marks = ""
    return unicodedata.normalize("NFC", "".join(out))


def decode(raw, encoding=None):
    """Text and the encoding used."""
    if encoding:
        return raw.decode(encoding, "replace"), encoding
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16"), "utf-16"
    if raw[:2] in (b"0\0", b"\0" + b"0"):
        enc = "utf-16-le" if raw[1:2] == b"\0" else "utf-16-be"
        return raw.decode(enc, "replace"), enc
    m = re.search(rb"[\r\n]\s*1 CHAR ([^\r\n]+)", raw[:20000])
    char = m[1].decode("ascii", "replace").strip().upper() if m else ""
    if char == "ANSEL":
        # some programs write ANSEL in the header and UTF-8 in the file
        try:
            return raw.decode("utf-8-sig"), "utf-8"
        except UnicodeDecodeError:
            return ansel(raw), "ansel"
    try:
        return raw.decode("utf-8-sig"), "utf-8"
    except UnicodeDecodeError:
        page = re.search(r"125\d", char)
        if page and page[0] != "1252":
            return raw.decode("cp" + page[0], "replace"), "cp" + page[0]
        return raw.decode("cp1252", "replace"), "cp1252 (a guess)"


def read_bytes(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist() if n.lower().endswith(".ged") and not n.startswith("__MACOSX")]
            if len(names) != 1:
                raise ValueError(f"expected one .ged file in the zip, found {len(names)}")
            return z.read(names[0])
    return Path(path).read_bytes()


def parse(text):
    """Top-level records, and how many lines could not be read."""
    records, stack, bad = [], [], 0
    for line in re.split(r"\r\n|\r|\n", text):
        if not line.strip():
            continue
        m = LINE.match(line)
        if not m:
            bad += 1
            # programs that break a long note without CONT
            if stack and stack[-1].tag in ("NOTE", "TEXT", "CONT", "CONC"):
                stack[-1].value += "\n" + line.strip()
            continue
        level, xref, tag, value = int(m[1]), m[2], m[3].upper(), (m[4] or "").replace("@@", "@")
        if re.fullmatch(r"@[^@\s]+@\s+", value):
            value = value.strip()  # a pointer
        if level > len(stack):
            bad += 1
            continue
        del stack[level:]
        node = Node(xref, tag, value)
        (stack[-1].kids if stack else records).append(node)
        stack.append(node)

    def join(node):
        for k in node.kids:
            join(k)
            if k.tag in ("CONT", "CONC"):
                node.value += ("\n" if k.tag == "CONT" else "") + k.value
        node.kids = [k for k in node.kids if k.tag not in ("CONT", "CONC")]

    for r in records:
        join(r)
    return records, bad


def years(date):
    """(first, last, exact) year of a date, or None. Hebrew years are converted roughly."""
    date = date.upper()
    if "FRENCH" in date or "B.C" in date or "BCE" in date:
        return None
    found = [int(y) for y in re.findall(r"(?<![\d/])(\d{3,4})(?!\d)", re.sub(r"\(.*?(\)|$)", "", date))]
    hebrew = "HEBREW" in date
    if hebrew:
        found = [y - 3760 for y in found]
    if not found:
        return None
    exact = not hebrew and not re.search(r"ABT|EST|CAL|BEF|AFT|INT|FROM|TO\b|ABOUT|CIRCA|\?|~", date)
    no_end = re.search(r"\bAFT|\bFROM\b(?!.*\bTO\b)", date)
    return min(found), OPEN if no_end else max(found), exact


def plain(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s.replace("ł", "l").replace("/", " ")).strip()


class Tree:
    def __init__(self, records, today=None):
        self.today = today or dt.date.today().year
        self.by = {r.xref: r for r in records if r.xref}
        self.people = {r.xref: r for r in records if r.tag == "INDI" and r.xref}
        self.families = {r.xref: r for r in records if r.tag == "FAM" and r.xref}
        self.sources = [r for r in records if r.tag == "SOUR"]
        self.parents, self.children, self.unions, self.not_birth = {}, {}, {}, set()
        for fid, f in self.families.items():
            couple = [k.value for k in f.all("HUSB", "WIFE") if k.value in self.people]
            kids = [k.value for k in f.all("CHIL") if k.value in self.people]
            for p in couple:
                self.unions.setdefault(p, []).append(fid)
                self.children.setdefault(p, []).extend(kids)
            for c in kids:
                self.parents.setdefault(c, []).extend(p for p in couple if p not in self.parents.get(c, []))
            # adopted, foster and step children
            for k in f.all("CHIL"):
                if k.value not in self.people:
                    continue
                pedi = [c.get("PEDI") for c in self.people[k.value].all("FAMC") if c.value == fid]
                for tag, rel in (("HUSB", k.get("_FREL")), ("WIFE", k.get("_MREL"))):
                    if any(x.strip().upper() not in ("", "BIRTH", "NATURAL", "BIOLOGICAL") for x in pedi + [rel]):
                        self.not_birth.update((k.value, p.value) for p in f.all(tag))
        self.born_by = self._born_by()

    def _born_by(self):
        """The latest year each person can have been born, from their own dates or their descendants'."""
        limit, fixed = {}, set()
        for i, p in self.people.items():
            y = self.year(i, "BIRT", "CHR", "BAPM")
            if y and y[1] != OPEN:
                limit[i] = y[1]
                fixed.add(i)
                continue
            dated = [e for e in p.kids if e.tag in EVENTS]
            dated += [e for f in self.unions.get(i, []) for e in self.families[f].all(*MARRIAGE)]
            ends = [y[1] for y in (years(e.get("DATE")) for e in dated) if y and y[1] != OPEN]
            if ends:
                limit[i] = min(ends)
        queue, old = list(limit), self.today - MAX_AGE
        while queue:
            c = queue.pop()
            for p in self.parents.get(c, []):  # at least 12 years older than the child
                if p not in fixed and limit.get(p, OPEN) > max(limit[c] - 12, old):
                    limit[p] = limit[c] - 12
                    queue.append(p)
        return limit

    def names(self, i):
        out = []
        for n in self.people[i].all("NAME"):
            full = re.sub(r"\s+", " ", n.value.replace("/", " ")).strip()
            if not full:
                full = " ".join(x for x in (n.get("GIVN"), n.get("SURN")) if x)
            kind = n.get("TYPE")
            extra = [f"{k.tag.strip('_').lower()}: {k.value}" for k in n.all("NICK", "_MARNM", "_AKA", "_HEB", "ROMN",
                                                                         "FONE", "TRAN") if k.value]
            note = ", ".join(([kind.lower()] if kind else []) + extra)
            out.append(full + (f" ({note})" if note else ""))
        return [x for x in out if x] or ["(no name)"]

    def year(self, i, *tags):
        for tag in tags:
            for e in self.people[i].all(tag):
                y = years(e.get("DATE"))
                if y:
                    return y
        return None

    def living(self, i):
        """True unless something shows that the person has died."""
        def says_so(e):
            if e.value.strip().upper() not in ("", "N", "NO", "LIVING"):
                return True
            return any(k.value.strip().upper() not in ("", "LIVING")
                       for k in e.all("DATE", "PLAC", "CAUS", "AGE", "ADDR"))

        if any(says_so(e) for e in self.people[i].all("DEAT", "BURI", "CREM")):
            return False
        return self.born_by.get(i, OPEN) > self.today - MAX_AGE

    def line(self, i, show_living=False):
        name = self.names(i)[0]
        if self.living(i) and not show_living:
            return f"{i.strip('@')}  {name}  [may be living, details hidden]"
        dates = []
        for tag, short in (("BIRT", "b."), ("DEAT", "d.")):
            for e in self.people[i].all(tag)[:1]:
                bits = ", ".join(x for x in (e.get("DATE"), e.get("PLAC")) if x)
                if bits:
                    dates.append(f"{short} {bits}")
        n = len(self.cited(self.people[i]))
        return f"{i.strip('@')}  {name}  {'; '.join(dates) or 'no dates'}  [sources: {n or 'none'}]"

    def cited(self, node):
        """Source citations anywhere under a record, as text."""
        out = []
        for k in node.kids:
            if k.tag == "SOUR":
                rec = self.by.get(k.value)
                title = (rec.get("TITL") or rec.get("ABBR") or k.value) if rec else k.value
                out.append(", ".join(x for x in (title or "(no title)", k.get("PAGE")) if x).replace("\n", " "))
            else:
                out += self.cited(k)
        return list(dict.fromkeys(out))

    def events(self, node, labels):
        out = []
        for e in node.kids:
            if e.tag not in labels:
                continue
            what = e.get("TYPE") if e.tag in ("EVEN", "FACT") else ""
            value = "" if e.value.strip().upper() in ("Y", "N") else e.value
            bits = [x for x in (what, value, e.get("DATE"), e.get("PLAC")) if x]
            src = self.cited(e)
            out.append(f"{labels[e.tag]}: {', '.join(bits) or 'yes, no details'}"
                       + (f"  [source: {'; '.join(src)}]" if src else "  [no source]"))
        return out

    def person(self, i, show_living=False):
        p = self.people[i]
        out = [f"{i.strip('@')}  " + " | ".join(self.names(i))]
        if self.living(i) and not show_living:
            out.append("May be living: details hidden. Do not copy them into the research.")
        else:
            out += self.events(p, EVENTS)
            general = [k for k in p.kids if k.tag == "SOUR"]
            holder = Node(None, "", "")
            holder.kids = general
            out += [f"Source for the person: {s}" for s in self.cited(holder)]
            for n in p.all("NOTE", "SNOTE"):
                rec = self.by.get(n.value)
                out.append("Note: " + (rec.value if rec else n.value))
        for q in self.parents.get(i, []):
            out.append(("Parent, not by birth: " if (i, q) in self.not_birth else "Parent: ") + self.line(q, show_living))
        for fid in self.unions.get(i, []):
            f = self.families[fid]
            others = [k.value for k in f.all("HUSB", "WIFE") if k.value in self.people and k.value != i]
            hide = not show_living and any(self.living(x) for x in [i] + others)
            for x in others:
                out.append("Spouse: " + self.line(x, show_living))
            if not hide:
                out += ["  " + e for e in self.events(f, MARRIAGE)]
            for k in f.all("CHIL"):
                if k.value in self.people:
                    out.append("  Child: " + self.line(k.value, show_living))
        return "\n".join(out)

    def ancestors(self, i, show_living=False):
        out, level, seen, gen = [], [i], {i}, 0
        while level:
            out.append(f"Generation {gen}")
            out += ["  " + self.line(x, show_living) for x in level]
            up = []
            for x in level:
                for q in self.parents.get(x, []):
                    if q not in seen:
                        seen.add(q)
                        up.append(q)
            level, gen = up, gen + 1
        return "\n".join(out)

    def find(self, text):
        words = plain(text).split()
        return [i for i in self.people if all(w in plain(" ".join(self.names(i))) for w in words)]

    def loops(self):
        """People who are their own ancestors."""
        left = dict.fromkeys(self.people)
        for links, back in ((self.parents, self.children), (self.children, self.parents)):
            todo = list(left)
            while todo:
                i = todo.pop()
                if i in left and not any(x in left for x in links.get(i, [])):
                    del left[i]
                    todo += back.get(i, [])
        out = []
        for i in left:
            up, level = set(), {i}
            while level:
                level = {q for x in level for q in self.parents.get(x, [])} - up
                up |= level
            if i in up:
                out.append(i)
        return out

    def problems(self):
        """Things that cannot be right. Only dates that are given as exact are compared."""
        out = []

        def exact(i, *tags):
            y = self.year(i, *tags)
            return y if y and y[2] else None

        for i in self.people:
            who = f"{i.strip('@')} {self.names(i)[0]}"
            if self.living(i):
                continue
            b, d = exact(i, "BIRT"), exact(i, "DEAT")
            if b and d and d[1] < b[0]:
                out.append(f"{who}: died ({d[1]}) before birth ({b[0]})")
            elif b and d and d[0] - b[1] > MAX_AGE:
                out.append(f"{who}: lived more than {MAX_AGE} years ({b[0]}-{d[1]})")
            for p in self.parents.get(i, []):
                if self.living(p) or (i, p) in self.not_birth:
                    continue
                pb, pd = exact(p, "BIRT"), exact(p, "DEAT")
                mother = self.people[p].get("SEX").upper() == "F"
                par = f"parent {p.strip('@')} {self.names(p)[0]}"
                if b and pb and b[1] - pb[0] < 12:
                    out.append(f"{who}: born {b[0]}, but {par} was born {pb[0]}")
                elif b and pb and mother and b[0] - pb[1] > 55:
                    out.append(f"{who}: born {b[0]}, when {par} was over 55 (born {pb[0]})")
                if b and pd and b[0] > pd[1] + (0 if mother else 1):
                    out.append(f"{who}: born {b[0]}, after {par} died ({pd[1]})")
        out += [f"{i.strip('@')} {self.names(i)[0]}: is listed as their own ancestor" for i in self.loops()]
        same = {}
        for i in self.people:
            y = self.year(i, "BIRT")
            if y and not self.living(i):
                same.setdefault((plain(self.names(i)[0]), y[0]), []).append(i.strip("@"))
        out += [f"Maybe entered twice: {', '.join(v)} ({k[0]}, {k[1]})" for k, v in same.items() if len(v) > 1]
        return out

    def summary(self):
        surnames, places, all_years, unsourced, living = Counter(), Counter(), [], 0, 0
        for i, p in self.people.items():
            surnames.update({m.strip() for n in p.all("NAME") for m in re.findall(r"/([^/]+)/", n.value)[:1]
                             if m.strip()})
            unsourced += not self.cited(p)
            living += self.living(i)
            if not self.living(i):
                places.update({e.get("PLAC") for e in p.kids if e.get("PLAC")})
                y = self.year(i, "BIRT", "DEAT")
                if y:
                    all_years += [x for x in y[:2] if x != OPEN]
        out = [f"People: {len(self.people)}. Families: {len(self.families)}. Source records: {len(self.sources)}.",
               f"People with no source at all: {unsourced}. May be living: {living}."]
        if all_years:
            out.append(f"Years, without the living: {min(all_years)}-{max(all_years)}")
        for label, c in (("Surnames", surnames), ("Places", places)):
            if c:
                out.append(f"{label}: " + "; ".join(f"{k} ({v})" for k, v in c.most_common(20))
                           + (f"; and {len(c) - 20} more" if len(c) > 20 else ""))
        return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--find", metavar="NAME")
    g.add_argument("--person", metavar="ID")
    g.add_argument("--ancestors", metavar="ID")
    p.add_argument("--encoding", help="only if the letters come out wrong, such as cp1255 or cp1250")
    p.add_argument("--include-living", action="store_true", help="show details of people who may be living")
    a = p.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        text, enc = decode(read_bytes(a.file), a.encoding)
    except (OSError, ValueError, LookupError, zipfile.BadZipFile) as e:
        sys.exit(f"Could not read the file: {e}")
    records, bad = parse(text)
    tree = Tree(records)
    if not tree.people:
        sys.exit("No people found. Is this a GEDCOM file?")
    if a.find:
        hits = tree.find(a.find)
        print("\n".join(tree.line(i, a.include_living) for i in hits)
              or "No match. Try part of the name, or another spelling.")
        return
    if a.person or a.ancestors:
        i = f"@{(a.person or a.ancestors).strip('@')}@"
        if i not in tree.people:
            sys.exit(f"No person {i}. Use --find to get the ID.")
        print((tree.person if a.person else tree.ancestors)(i, a.include_living))
        return
    print(tree.summary())
    print(f"Encoding: {enc}." + (f" Lines that could not be read: {bad}." if bad else ""))
    bad_facts = tree.problems()
    if bad_facts:
        print(f"\nCheck these ({len(bad_facts)}):")
        print("\n".join("- " + x for x in bad_facts[:40]))
        if len(bad_facts) > 40:
            print(f"- and {len(bad_facts) - 40} more")


if __name__ == "__main__":
    main()
