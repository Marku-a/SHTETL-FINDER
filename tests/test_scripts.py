"""Run with: python3 -m unittest discover -s tests"""
import copy
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SK = Path(__file__).resolve().parent.parent / "plugins/shtetl-finder/skills"
for d in ("research", "gravestone", "booklet", "read-document", "family-knowledge"):
    sys.path.insert(0, str(SK / d / "scripts"))
import build_booklet as bb  # noqa: E402
import dates  # noqa: E402
import gedcom  # noqa: E402
import mark_document  # noqa: E402
import names  # noqa: E402
import stone  # noqa: E402
from PIL import Image  # noqa: E402


class Dates(unittest.TestCase):
    def test_julian(self):
        for j, g in [("1890-05-03", "1890-05-15"), ("1900-02-28", "1900-03-12"),
                     ("1900-02-29", "1900-03-13"), ("1900-03-01", "1900-03-14"),
                     ("1917-10-25", "1917-11-07"), ("1582-10-05", "1582-10-15")]:
            self.assertEqual(dates.julian(j).isoformat(), g)
        for bad in ("1901-02-29", "1901-13-01", "1901-04-31"):
            self.assertRaises(ValueError, dates.julian, bad)

    def test_hebrew(self):
        for h, g in [((5784, "Tishrei", 1), "2023-09-16"), ((5785, "Tishrei", 1), "2024-10-03"),
                     ((5784, "Nisan", 15), "2024-04-23"), ((5784, "Adar2", 14), "2024-03-24"),
                     ((5708, "Iyar", 5), "1948-05-14"), ((5785, "Kislev", 25), "2024-12-26"),
                     ((5650, "Iyar", 25), "1890-05-15"), ((5783, "Tevet", 10), "2023-01-03")]:
            self.assertEqual(dates.hebrew(*h).isoformat(), g, h)
        self.assertEqual(dates.hebrew(5784, "Heshvan", 1), dates.hebrew(5784, "Cheshvan", 1))
        self.assertRaises(ValueError, dates.hebrew, 650, "Iyar", 1)
        self.assertRaises(ValueError, dates.hebrew, 5785, "Adar2", 1)
        self.assertRaises(ValueError, dates.hebrew, 5785, "Iyar", 30)

    def test_year_lengths(self):
        for y in range(5500, 5800):
            n = dates._new_year(y + 1) - dates._new_year(y)
            self.assertIn(n, (383, 384, 385) if dates.is_leap(y) else (353, 354, 355))
            months = 13 if dates.is_leap(y) else 12
            self.assertEqual(sum(dates._month_days(y, m) for m in range(1, months + 1)), n)


class Names(unittest.TestCase):
    def test_wildcards(self):
        self.assertEqual(names.wildcards("Abc"), ["?bc", "A?c", "Ab?"])
        self.assertIn("ר?זן", names.wildcards("רוזן"))

    def test_swaps(self):
        got = names.swaps("Szwarc")
        for w in ("Schwarc", "Shwarc", "Szvarc", "Szwark"):
            self.assertIn(w, got)
        self.assertNotIn("Zzwarc", got)  # the s of sz stays whole


class Stone(unittest.TestCase):
    LINES = ['פ"נ', "אבל כבד לנו", "בכו בנים", "רבים ספדו", "הלך לעולמו", "מנוחתו כבוד"]

    def test_clear(self):
        out = stone.acrostic(self.LINES, ["אברהם"])
        self.assertIn("5 clear, 0 worn", out)
        self.assertIn("full match", out)

    def test_worn_and_missing(self):
        worn = list(self.LINES)
        worn[3] = "?בים ספדו"
        self.assertIn("4 clear, 1 worn", stone.acrostic(worn, ["אברהם"]))
        self.assertIn("None of the names", stone.acrostic(self.LINES, ["שלמה"]))
        self.assertIn("None of the names", stone.acrostic(["?", "?", "?", "?"], ["יעקב"]))

    def test_half_lines(self):
        out = stone.acrostic(["יום מר / עת בכי", "קול נהי / בית אבל"], ["יעקב"])
        self.assertIn("first letters of the half lines, starting at 1; 4 clear", out)
        self.assertIn("unusual pattern", out)

    def test_chronogram(self):
        self.assertEqual(stone.total_of("השלום"), 381)

    def test_year(self):
        self.assertEqual(stone.year('תר"ן'), (650, 5650))
        self.assertEqual(stone.year('ה\'תש"ח'), (708, 5708))
        self.assertRaises(ValueError, stone.year, "abc")


class Booklet(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.d = Path(self.t.name)
        Image.new("RGB", (800, 600), "white").save(self.d / "a.jpg")
        self.data = {"lang": "he", "title": "משפחת <רוזן>", "people": [
            {"id": "a", "name": "הרש", "parents": [], "level": "proven"},
            {"id": "b", "name": "אברם", "parents": ["a"], "level": "strong"}],
            "chapters": [{"title": "הרש", "items": [
                {"claim": "אופה", "level": "proven", "basis": "document", "image": "a.jpg",
                 "source": "ארכיון, 55", "frames": [{"n": 1, "original": "Герш"}]}]}]}

    def tearDown(self):
        self.t.cleanup()

    def test_builds(self):
        self.assertEqual(bb.check(self.data, self.d, False), [])
        out = bb.build(self.data, self.d, bb.LABELS["he"])
        self.assertIn('dir="rtl"', out)
        self.assertIn("&lt;רוזן&gt;", out)
        self.assertIn("data:image/jpeg;base64,", out)

    def test_refuses(self):
        it = self.data["chapters"][0]["items"][0]
        it["basis"] = "index"
        self.assertTrue(any("proven" in x for x in bb.check(self.data, self.d, False)))
        it.update(basis="document", source="")
        self.assertTrue(any("source" in x for x in bb.check(self.data, self.d, False)))
        self.data["people"][1]["living"] = True
        self.assertTrue(any("living" in x for x in bb.check(self.data, self.d, False)))
        self.assertFalse(any("living" in x for x in bb.check(self.data, self.d, True)))

    def test_document_needs_image(self):
        Image.new("RGB", (80, 60), "white").save(self.d / "b.jpg")
        it = self.data["chapters"][0]["items"][0]
        it.update(level="strong", image=None)
        self.assertTrue(any("image" in x for x in bb.check(self.data, self.d, False)))
        it["image"] = ["a.jpg", "b.jpg"]
        self.assertEqual(bb.check(self.data, self.d, False), [])
        self.assertEqual(bb.build(self.data, self.d, bb.LABELS["en"]).count("base64,"), 2)

    def test_missing_text(self):
        self.data["chapters"][0].pop("title")
        self.data["open_questions"] = [{}]
        bad = bb.check(self.data, self.d, False)
        self.assertTrue(any("no title" in x for x in bad) and any("no text" in x for x in bad))

    def test_generations(self):
        def rows(*ps):
            return [sorted(p["id"] for p in r) for r in bb.generations(
                [{"id": i, "parents": a, "spouses": s} for i, a, s in ps])]
        # wife with a father in the tree; childless spouse of the grandson; in-laws
        self.assertEqual(rows(("gg", [], []), ("g", ["gg"], []), ("wf", [], []), ("w", ["wf"], []),
                              ("c", ["g", "w"], []), ("cs", [], ["c"])),
                         [["gg", "wf"], ["g", "w"], ["c", "cs"]])
        self.assertEqual(rows(("a", [], ["b"]), ("b", [], ["a"])), [["a", "b"]])

    def test_loop(self):
        self.data["people"][0].update(parents=["b"], source="x")
        self.assertTrue(any("loops" in x for x in bb.check(self.data, self.d, False)))

    def test_two_languages(self):
        other = json.loads(json.dumps(self.data))
        other.update(lang="en", title="Rozen")
        self.assertEqual(bb.compare(self.data, other), [])
        page = bb.build(self.data, self.d, bb.LABELS["he"], (other, self.d, bb.LABELS["en"]))
        self.assertEqual(page.count("base64,"), 1)  # shared image stored once
        self.assertEqual(page.count('class="switch"'), 2)
        ids = re.findall(r' id="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        other["chapters"][0]["items"][0]["level"] = "strong"
        self.assertTrue(any("level" in x for x in bb.compare(self.data, other)))

    def test_repeated_image(self):
        items = self.data["chapters"][0]["items"]
        items.append({**items[0], "claim": "again"})
        items.append({"claim": "book", "level": "hypothesis", "basis": "published", "source": "Encyclopedia"})
        self.assertEqual(bb.check(self.data, self.d, False), [])
        page = bb.build(self.data, self.d, bb.LABELS["he"])
        self.assertEqual(page.count("base64,"), 1)
        self.assertIn('href="#i1"', page)
        self.assertIn(bb.LABELS["he"]["published"], page)

    def test_compare_defaults(self):
        a, b = copy.deepcopy(self.data), copy.deepcopy(self.data)
        a["lang"], b["lang"] = "en", "he"
        a.pop("draft", None)
        a.pop("show_logo", None)
        b["draft"], b["show_logo"] = True, False
        for x in (a, b):
            x["chapters"][0]["items"][0]["frames"] = None
        self.assertEqual(bb.compare(a, b), [])
        b["people"][0]["source"] = "" if a["people"][0].get("source") else "record 1"
        self.assertTrue(any("source" in x for x in bb.compare(a, b)))

    def test_output_never_replaces_input(self):
        f = self.d / "second.json"
        f.write_text("{}", encoding="utf-8")
        (self.d / "b.json").write_text(json.dumps(self.data), encoding="utf-8")
        s = SK / "booklet/scripts/build_booklet.py"
        r = subprocess.run([sys.executable, s, self.d / "b.json", f], capture_output=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(f.read_text(encoding="utf-8"), "{}")

    def test_labels_match(self):
        self.assertEqual(set(bb.LABELS["en"]), set(bb.LABELS["he"]))

    def test_cli(self):
        (self.d / "b.json").write_text(json.dumps(self.data), encoding="utf-8")
        s = SK / "booklet/scripts/build_booklet.py"
        r = subprocess.run([sys.executable, s, self.d / "b.json", self.d / "o.html"], capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)


GED = """0 HEAD
1 GEDC
2 VERS 5.5.1
1 CHAR UTF-8
0 @I1@ INDI
1 NAME Hersz /Rozen/
2 NICK Herszel
1 NAME הרש /רוזן/
1 SEX M
1 BIRT
2 DATE ABT 1834
2 PLAC Lublin
1 DEAT Y
0 @I2@ INDI
1 NAME Rywka /Błumsztajn/
1 SEX F
1 BIRT
2 DATE 1837
1 DEAT
2 DATE 1870
0 @I3@ INDI
1 NAME Abram /Rozen/
1 BIRT
2 DATE 3 MAY 1878
2 SOUR @S1@
3 PAGE no. 55
1 DEAT
2 DATE 1950
1 NOTE Moved to Hai
2 CONC fa.
2 CONT Mail a@@b
0 @I4@ INDI
1 NAME Dana /Rozen/
1 BIRT
2 DATE 7 JUL 1988
2 PLAC Secretville
0 @I5@ INDI
1 NAME Mendel /Rozen/
0 @F1@ FAM
1 HUSB @I1@
1 WIFE @I2@
1 CHIL @I3@
1 MARR
2 DATE 1860
0 @F2@ FAM
1 HUSB @I3@
1 CHIL @I4@
0 @F3@ FAM
1 HUSB @I5@
1 CHIL @I1@
0 @S1@ SOUR
1 TITL Lublin births 1878
0 TRLR
"""


class Gedcom(unittest.TestCase):
    def setUp(self):
        records, bad = gedcom.parse(GED)
        self.assertEqual(bad, 0)
        self.t = gedcom.Tree(records, today=2026)

    def test_people(self):
        self.assertEqual(self.t.find("blumsztajn"), ["@I2@"])
        self.assertEqual(self.t.find("רוזן"), ["@I1@"])
        text = self.t.person("@I3@")
        for part in ("Lublin births 1878, no. 55", "Moved to Haifa.\nMail a@b", "Parent: I1", "Child: I4"):
            self.assertIn(part, text)
        up = self.t.ancestors("@I4@")
        self.assertIn("Generation 3\n  I5", up)

    def test_living(self):
        self.assertEqual([i for i in self.t.people if self.t.living(i)], ["@I4@"])  # I5: from his son's age
        for text in (self.t.person("@I4@"), self.t.person("@I3@"), self.t.ancestors("@I4@"), self.t.summary()):
            self.assertNotIn("1988", text)
            self.assertNotIn("Secretville", text)
        self.assertIn("1988", self.t.person("@I4@", True))

    def test_problems(self):
        out = "\n".join(self.t.problems())
        self.assertIn("after parent I2", out)  # born 1878, mother died 1870
        self.assertNotIn("I1", out.replace("parent I1", ""))

    def test_years(self):
        for text, want in (("BET 1830 AND 1835", (1830, 1835, True)), ("ABT 1834", (1834, 1834, False)),
                           ("@#DJULIAN@ 3 MAY 1890", (1890, 1890, True)), ("HEBREW 25 IYR 5650", (1890, 1890, False)),
                           ("12 MAR", None), ("", None)):
            self.assertEqual(gedcom.years(text), want, text)

    def test_loop(self):
        records, _ = gedcom.parse("0 @A@ INDI\n1 DEAT Y\n0 @B@ INDI\n1 DEAT Y\n0 @F@ FAM\n1 HUSB @A@\n1 CHIL @B@\n"
                                  "0 @G@ FAM\n1 HUSB @B@\n1 CHIL @A@\n")
        t = gedcom.Tree(records, today=2026)
        self.assertEqual(sum("own ancestor" in x for x in t.problems()), 2)
        t.ancestors("@A@")

    def test_no_leaks(self):
        """Nothing that is not a real sign of death may show the details of a person."""
        for death in ("1 DEAT", "1 DEAT\n2 DATE\n2 PLAC", "1 DEAT\n2 DATE Living", "1 BURI", "1 DEAT N"):
            t = gedcom.Tree(gedcom.parse("0 @A@ INDI\n1 BIRT\n2 DATE 1980\n" + death)[0], today=2026)
            self.assertTrue(t.living("@A@"), death)
        for date in ("AFT 1910", "FROM 1910", "(certificate no. 345)", "(no. 1845"):
            t = gedcom.Tree(gedcom.parse(f"0 @A@ INDI\n1 BIRT\n2 DATE {date}\n2 PLAC Haifa")[0], today=2026)
            self.assertNotIn("Haifa", t.person("@A@") + t.summary(), date)
        t = gedcom.Tree(gedcom.parse("0 @M@ INDI\n1 SEX F\n1 BIRT\n2 DATE 1960\n0 @C@ INDI\n1 BIRT\n2 DATE 1965\n"
                                     "1 DEAT Y\n0 @F@ FAM\n1 WIFE @M@\n1 CHIL @C@")[0], today=2026)
        self.assertEqual(t.problems(), [])

    def test_adopted(self):
        text = ("0 @M@ INDI\n1 SEX F\n1 BIRT\n2 DATE 1840\n0 @C@ INDI\n1 BIRT\n2 DATE 1900\n1 FAMC @F@\n{}"
                "0 @F@ FAM\n1 WIFE @M@\n1 CHIL @C@\n{}")
        for a, b, n in (("", "", 1), ("2 PEDI adopted\n", "", 0), ("", "2 _MREL Adopted\n", 0), ("", "2 _FREL Step", 1)):
            self.assertEqual(len(gedcom.Tree(gedcom.parse(text.format(a, b))[0], today=2026).problems()), n, (a, b))

    def test_speed(self):
        """Cousin marriages: every pair in a generation are parents of the next one."""
        text = "".join(f"0 @P{g}_{k}@ INDI\n1 NAME A /B/\n" for g in range(60) for k in range(4))
        text += "".join(f"0 @F{g}_{k}@ FAM\n1 HUSB @P{g}_{k}@\n1 WIFE @P{g}_{k + 1}@\n"
                        + "".join(f"1 CHIL @P{g + 1}_{c}@\n" for c in range(4)) for g in range(59) for k in (0, 2))
        start = dt.datetime.now()
        t = gedcom.Tree(gedcom.parse(text)[0], today=2026)
        t.summary(), t.problems(), t.ancestors("@P59_0@")
        self.assertLess((dt.datetime.now() - start).total_seconds(), 5)

    def test_encodings(self):
        for raw, enc, want in (
                (GED.encode("utf-16"), None, "utf-16"), (GED.encode("utf-8-sig"), None, "utf-8"),
                (b"0 HEAD\n1 CHAR ANSEL\n0 @I@ INDI\n1 NAME \xb1\xe2o\xf1a", None, "ansel"),
                ("0 HEAD\n1 NAME רוזן".encode("cp1255"), "cp1255", "cp1255"),
                ("0 HEAD\n1 CHAR WINDOWS-1255\n0 @I@ INDI\n1 NAME רוזן".encode("cp1255"), None, "cp1255")):
            text, got = gedcom.decode(raw, enc)
            self.assertEqual(got, want)
            self.assertIn({"ansel": "łóą", "cp1255": "רוזן"}.get(want, "Błumsztajn"), text)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            import zipfile
            with zipfile.ZipFile(f"{d}/t.zip", "w") as z:
                z.writestr("tree.ged", GED)
            (Path(d) / "bad.ged").write_text("hello")
            raw = bytearray(Path(f"{d}/t.zip").read_bytes())
            raw[60:90] = bytes(30)
            Path(f"{d}/broken.zip").write_bytes(raw)
            s = SK / "family-knowledge/scripts/gedcom.py"

            def run(*a):
                return subprocess.run([sys.executable, s, *a], capture_output=True, text=True, encoding="utf-8")
            r = run(f"{d}/t.zip")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("People: 5", r.stdout)
            self.assertIn("I3", run(f"{d}/t.zip", "--find", "abram").stdout)
            for a in ((f"{d}/bad.ged",), (f"{d}/none.ged",), (f"{d}/broken.zip",), (f"{d}/t.zip", "--person", "X9")):
                r = run(*a)
                self.assertNotEqual(r.returncode, 0)
                self.assertNotIn("Traceback", r.stderr)


class Worn(unittest.TestCase):
    def test_options(self):
        self.assertEqual(sorted(stone.options("day", "י?")), list(range(11, 20)))
        self.assertEqual(stone.options("day", "ט?"), [15, 16])
        self.assertEqual(stone.options("day", 'י"ז'), [17])
        self.assertEqual(stone.options("year", "תרנ?"), list(range(651, 660)))
        self.assertEqual(stone.options("year", 'התרנ"ד'), [654])
        self.assertIn(698, stone.options("year", "תרח?"))  # 5698 was often written with the last letters swapped
        self.assertRaises(ValueError, stone.options, "day", "abc")
        for n in range(1, 1000):
            self.assertEqual(sum(stone.VALUES[c] for c in stone.spell(n)), n)

    def test_every_date(self):
        got = dates.every([5654, 5655], ["sivan"], [16, 17])
        self.assertIn((5654, "sivan", 17, dt.date(1894, 6, 21)), got)
        self.assertEqual(len(got), 4)
        self.assertEqual([x[:3] for x in dates.every([5654, 5655], ["sivan"], [16, 17], "thu")], [(5654, "sivan", 17)])
        self.assertEqual(dates.every([5654], ["iyar"], [30]), [])
        self.assertRaises(ValueError, dates.every, [5654], ["may"], [1])


class Mark(unittest.TestCase):
    def test_mark(self):
        with tempfile.TemporaryDirectory() as t:
            a, b = f"{t}/a.png", f"{t}/b.png"
            Image.new("RGB", (1000, 800), "white").save(a)
            mark_document.mark(a, [{"n": 1, "box": [.2, .2, .5, .4]}], b)
            self.assertEqual(Image.open(b).getpixel((350, 160)), mark_document.RED)
            self.assertEqual(Image.open(b).getpixel((350, 240)), (255, 255, 255))
            self.assertRaises(ValueError, mark_document.mark, a, [{"n": 1, "box": [20, 20, 50, 40]}], b)


if __name__ == "__main__":
    unittest.main()
