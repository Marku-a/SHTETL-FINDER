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
for d in ("research", "gravestone", "booklet", "read-document"):
    sys.path.insert(0, str(SK / d / "scripts"))
import build_booklet as bb  # noqa: E402
import dates  # noqa: E402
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
        it = self.data["chapters"][0]["items"][0]
        it.update(level="strong", image=None)
        self.assertTrue(any("image" in x for x in bb.check(self.data, self.d, False)))
        it["image"] = ["a.jpg", "a.jpg"]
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
