#!/usr/bin/env python3
"""Build a single-file family booklet from booklet.json, refusing claims without evidence."""
import argparse
import base64
import html
import json
import sys
from pathlib import Path

LEVELS = ("proven", "strong", "hypothesis", "family")
BASES = ("document", "index", "published", "testimony")
TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
LOGO = Path(__file__).resolve().parent.parent / "assets" / "logo.png"
RTL = ("he", "ar", "yi", "fa", "ur")
LABELS = {
    "en": {"lang_name": "English", "proven": "Proven", "strong": "Strong hypothesis", "hypothesis": "Hypothesis",
           "family": "Family testimony", "index": "index only", "published": "published source, not a document",
           "shown": "The document is shown above", "draft": "DRAFT, not approved",
           "updated": "Last updated", "contents": "Contents", "tree": "Family tree",
           "generation": "Generation", "child_of": "Child of", "spouse": "Married to", "source": "Source",
           "original": "In the document", "translation": "Translation", "why": "Why it matters",
           "open": "Open questions", "made_with": "Made with Shtetl Finder", "next": "Next step", "levels": "How sure are we?",
           "proven_x": "We read it in the documents themselves.",
           "strong_x": "Several independent details fit, but one link is missing or rests on an index only.",
           "hypothesis_x": "It fits, and so could something else.",
           "family_x": "Told by relatives, not found in a document."},
    "he": {"lang_name": "עברית", "proven": "מוכח", "strong": "השערה חזקה", "hypothesis": "השערה",
           "family": "עדות משפחתית", "index": "אינדקס בלבד", "published": "מתוך פרסום, לא ממסמך",
           "shown": "המסמך מוצג למעלה", "draft": "טיוטה, עוד לא אושרה",
           "updated": "עודכן לאחרונה", "contents": "תוכן העניינים", "tree": "עץ המשפחה",
           "generation": "דור", "child_of": "ההורים:", "spouse": "בן/בת זוג:", "source": "מקור",
           "original": "במסמך", "translation": "תרגום", "why": "למה זה חשוב",
           "open": "שאלות פתוחות", "made_with": "נבנה עם שטעטל פיינדר", "next": "הצעד הבא", "levels": "עד כמה זה בטוח?",
           "proven_x": "קראנו את זה במסמכים עצמם.",
           "strong_x": "כמה פרטים בלתי תלויים מתאימים, אבל חסרה חוליה או שהיא נשענת רק על אינדקס.",
           "hypothesis_x": "זה מתאים, אבל יש גם הסברים אחרים.",
           "family_x": "סופר במשפחה, לא נמצא במסמך."},
}
CSS = """
:root{color-scheme:light;--ink:#2b2622;--muted:#6b6058;--paper:#fbf8f2;--card:#fff;--line:#ddd3c4;--red:#a51c1c}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.65 Georgia,"Times New Roman",serif}
main{max-width:820px;margin:auto;padding:0 20px 60px}
.draft{background:var(--red);color:#fff;text-align:center;padding:8px;position:sticky;top:0;z-index:1}
header{text-align:center;padding:90px 0 60px;border-bottom:1px solid var(--line)}
h1{font-size:2.6rem;line-height:1.2;margin:0 0 10px}h2{font-size:1.8rem;line-height:1.3;margin:0 0 16px}
section{padding:50px 0 10px}.muted{color:var(--muted);font-size:.9rem}
a{color:#7a2a12}nav li{margin:4px 0}
.gen{display:flex;flex-wrap:wrap;gap:12px;margin:0 0 22px}
.person,.item{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:14px 16px}
.person{flex:1 1 210px}.item{margin:0 0 28px}.item>p:first-child{margin-top:0}
.tag{display:inline-block;font:600 .75rem/1.6 system-ui,sans-serif;border-radius:3px;padding:1px 8px;color:#fff}
.proven{background:#28603a}.strong{background:#7d5200}.hypothesis{background:#6a5d8a}.family{background:#2f5f7d}
img{max-width:100%;height:auto;display:block;margin:12px auto;border:1px solid var(--line)}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.92rem}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:start;vertical-align:top}
.src{overflow-wrap:anywhere}
@media screen and (max-width:600px){header{padding:50px 0 36px}h1{font-size:2.1rem}.item{padding:12px}
tr{display:block;border:1px solid var(--line);margin:0 0 10px;padding:6px 10px}tr:first-child{display:none}
td{display:block;border:0;padding:3px 0}td:first-child{font-weight:700;color:var(--red)}
td[data-l]:not(:empty)::before{content:attr(data-l);display:block;color:var(--muted);font-size:.8rem}}
[hidden]{display:none!important}
.switch{font:600 .95rem/1 system-ui,sans-serif;color:var(--ink);background:var(--card);border:1px solid var(--line);
border-radius:22px;min-height:44px;padding:0 20px;cursor:pointer;margin-bottom:28px}.switch:focus-visible{outline:3px solid #7a2a12}
@media print{.switch{display:none}}
footer{border-top:1px solid var(--line);padding:24px 0;text-align:center}
.logo{width:56px;border:0;border-radius:10px;margin:0 auto 6px}
@media print{body{background:#fff;font-size:12pt}.draft{position:static}section{break-before:page}
img,tr{break-inside:avoid}}
"""


def esc(x):
    return html.escape(str(x), quote=True)


def images_of(it):
    im = it.get("image") or []
    return [im] if isinstance(im, str) else list(im)


def check(data, base, include_living):
    """Return a list of problems; an empty list means the booklet may be built."""
    bad = []
    if not data.get("title"):
        bad.append("title is missing")
    people = data.get("people", [])
    ids = [p.get("id") for p in people]
    if len(set(ids)) != len(ids) or None in ids:
        bad.append("every person needs a unique id")
    for p in people:
        who = p.get("name") or p.get("id")
        if p.get("living") and not include_living:
            bad.append(f"{who}: living person; leave out, or use --include-living if they agreed")
        if p.get("parents"):
            if p.get("level") not in LEVELS:
                bad.append(f"{who}: level of the link to the parents must be one of {', '.join(LEVELS)}")
            if p.get("level") == "proven" and not p.get("source"):
                bad.append(f"{who}: a proven link to the parents needs a source")
        for q in p.get("parents", []) + p.get("spouses", []):
            if q not in ids:
                bad.append(f"{who}: unknown person {q}")
    if not bad:
        try:
            generations(people)
        except ValueError as e:
            bad.append(str(e))
    for n, c in enumerate(data.get("chapters", []), 1):
        if not c.get("title"):
            bad.append(f"chapter {n} has no title")
        for it in c.get("items", []):
            name = f"'{str(it.get('claim', ''))[:50]}'"
            level, basis = it.get("level"), it.get("basis")
            if not it.get("claim"):
                bad.append(f"an item in chapter {n} has no claim")
            if level not in LEVELS:
                bad.append(f"{name}: level must be one of {', '.join(LEVELS)}")
            if basis not in BASES:
                bad.append(f"{name}: basis must be one of {', '.join(BASES)}")
            if not it.get("source"):
                bad.append(f"{name}: source is missing")
            if level == "proven" and basis != "document":
                bad.append(f"{name}: 'proven' needs basis 'document'")
            if basis == "document" and not images_of(it):
                bad.append(f"{name}: basis 'document' needs an image of it")
            if (level == "family") != (basis == "testimony"):
                bad.append(f"{name}: 'family' level and 'testimony' basis go together")
            for im in images_of(it):
                f = base / im
                if f.suffix.lower() not in TYPES:
                    bad.append(f"{name}: use a JPG, PNG or WebP image: {im}")
                elif not f.is_file():
                    bad.append(f"{name}: image not found: {im}")
            if it.get("url") and not str(it["url"]).startswith(("https://", "http://")):
                bad.append(f"{name}: url must start with http:// or https://")
    if any(not q.get("question") for q in data.get("open_questions", [])):
        bad.append("an open question has no text")
    return bad


def _depths(nodes, parents, message):
    depth = {}

    def walk(i, path):
        if i in path:
            raise ValueError(message(i))
        if i not in depth:
            depth[i] = 1 + max((walk(q, path | {i}) for q in parents[i]), default=0)
        return depth[i]

    for n in nodes:
        walk(n, frozenset())
    return depth


def generations(people):
    """Rows of people, oldest first, with couples in the same row."""
    by = {p["id"]: p for p in people}
    par = {i: list(p.get("parents", [])) for i, p in by.items()}
    solo = _depths(by, par, lambda i: f"family tree loops back to {by[i].get('name', i)}")
    # join spouses and parents of the same child into one group
    group = {i: i for i in by}

    def root(i):
        while group[i] != i:
            i = group[i]
        return i

    for i, p in by.items():
        for q in p.get("spouses", []):
            group[root(i)] = root(q)
        for q in par[i][1:]:
            group[root(par[i][0])] = root(q)
    up = {root(i): set() for i in by}
    for i in by:
        up[root(i)] |= {root(q) for q in par[i]}
    try:
        g = _depths(up, up, str)
        # a couple whose own parents are unknown goes right above its first child
        for r in sorted(up, key=lambda r: -g[r]):
            below = [g[root(i)] for i in by if r in {root(q) for q in par[i]}]
            if not up[r] and below:
                g[r] = min(below) - 1
        depth = {i: g[root(i)] for i in by}
    except ValueError:  # unusual marriages between generations
        depth = solo
    rows = {}
    for p in people:
        rows.setdefault(depth[p["id"]], []).append(p)
    return [rows[k] for k in sorted(rows)]


def rtl(lang):
    return "rtl" if lang[:2] in RTL else "ltr"


def compare(a, b):
    """Differences between two language versions that would make them tell different stories."""
    bad = []

    def same(where, x, y):
        if x != y:
            bad.append(f"the two languages differ in {where}: {x!r} / {y!r}")

    if a.get("lang", "en") == b.get("lang", "en"):
        bad.append("both files have the same lang")
    same("updated", a.get("updated"), b.get("updated"))
    same("draft", bool(a.get("draft", True)), bool(b.get("draft", True)))
    same("show_logo", bool(a.get("show_logo")), bool(b.get("show_logo")))
    for key in ("people", "chapters", "open_questions"):
        same(f"the number of {key}", len(a.get(key, [])), len(b.get(key, [])))
    for p, q in zip(a.get("people", []), b.get("people", [])):
        for key in ("id", "parents", "spouses", "level"):
            same(f"{key} of {p.get('name')}", p.get(key) or None, q.get(key) or None)
        same(f"having a source for {p.get('name')}", bool(p.get("source")), bool(q.get("source")))
    for n, (c, d) in enumerate(zip(a.get("chapters", []), b.get("chapters", [])), 1):
        same(f"the number of items in chapter {n}", len(c.get("items", [])), len(d.get("items", [])))
        for m, (i, j) in enumerate(zip(c.get("items", []), d.get("items", [])), 1):
            where = f"chapter {n}, item {m}"
            for key in ("level", "basis", "url"):
                same(f"{where}, {key}", i.get(key), j.get(key))
            same(f"{where}, number of images", len(images_of(i)), len(images_of(j)))
            for key, name in (("n", "frame numbers"), ("original", "original text")):
                same(f"{where}, {name}", [x.get(key) for x in i.get("frames") or []],
                     [x.get(key) for x in j.get("frames") or []])
    return bad


SWITCH = """<script>
{
  const views = [...document.querySelectorAll('.view')];
  const marks = v => [...v.querySelectorAll('section,.item,.person,tr')];
  // images used by both languages are stored once
  for (const i of document.querySelectorAll('img[data-same]')) i.src = document.getElementById(i.dataset.same).src;
  const show = n => {
    const old = views.find(v => !v.hidden), next = views[n];
    if (old === next) return;
    const list = marks(old), at = list.findLastIndex(e => e.getClientRects().length && e.getBoundingClientRect().top < 90);
    const gap = at < 0 ? 0 : list[at].getBoundingClientRect().top;
    old.hidden = true; next.hidden = false;
    document.documentElement.lang = next.lang; document.documentElement.dir = next.dir;
    document.title = next.dataset.title;
    if (at < 0) scrollTo(0, 0); else scrollBy(0, marks(next)[at].getBoundingClientRect().top - gap);
    next.querySelector('.switch').focus({preventScroll: true});
  };
  views.forEach((v, n) => v.querySelector('.switch').addEventListener('click', () => show(1 - n)));
}
</script>"""


def build(data, base, lab, second=None):
    """One page. `second` is (data, base, lab) of the same booklet in another language."""
    lang = data.get("lang", "en")
    head = (f'<!DOCTYPE html>\n<html lang="{esc(lang)}" dir="{rtl(lang)}"><head>'
            '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex">'
            f'<title>{esc(data["title"])}</title><style>{CSS}</style></head><body>')
    if not second:
        return head + view(data, base, lab) + "</body></html>\n"
    seen = {}
    out = [head]
    for d, b, l, other, pre in ((data, base, lab, second, ""), (*second, (data, base, lab), "b-")):
        code = d.get("lang", "en")
        out.append(f'<div class="view" lang="{esc(code)}" dir="{rtl(code)}" data-title="{esc(d["title"])}"'
                   f'{" hidden" if pre else ""}>')
        o_lang = other[0].get("lang", "en")
        button = (f'<button type="button" class="switch" lang="{esc(o_lang)}">'
                  f'{esc(other[2].get("lang_name", o_lang))}</button>')
        out.append(view(d, b, l, pre, button, seen) + "</div>")
    return "\n".join(out) + SWITCH + "</body></html>\n"


def view(data, base, lab, pre="", button="", seen=None):
    def tag(level):
        return f'<span class="tag {level}">{esc(lab[level])}</span>'
    o = []
    if data.get("draft", True):
        o.append(f'<div class="draft">{esc(lab["draft"])}</div>')
    o.append(f'<main><header>{button}<h1>{esc(data["title"])}</h1>')
    if data.get("subtitle"):
        o.append(f'<p>{esc(data["subtitle"])}</p>')
    if data.get("credit"):
        o.append(f'<p class="muted">{esc(data["credit"])}</p>')
    if data.get("updated"):
        o.append(f'<p class="muted">{esc(lab["updated"])}: {esc(data["updated"])}</p>')
    o.append("</header>")
    people, chapters = data.get("people", []), data.get("chapters", [])
    shown, count = {}, 0  # each image appears once; later claims link to it
    if people:
        o.append(f'<section id="{pre}tree"><h2>{esc(lab["tree"])}</h2>')
        names = {p["id"]: p.get("name", p["id"]) for p in people}
        for n, row in enumerate(generations(people), 1):
            o.append(f'<p class="muted">{esc(lab["generation"])} {n}</p><div class="gen">')
            for p in row:
                par = " · ".join(esc(names[q]) for q in p.get("parents", []))
                mates = [q for q in names if q in p.get("spouses", [])
                         or p["id"] in next(x for x in people if x["id"] == q).get("spouses", [])]
                mate = " · ".join(esc(names[q]) for q in mates)
                o.append(f'<div class="person"><b>{esc(names[p["id"]])}</b><br>'
                         f'<span class="muted">{esc(p.get("dates", ""))}</span><br>'
                         + (f'<span class="muted">{esc(lab["child_of"])} {par}</span><br>' if par else "")
                         + (f'<span class="muted">{esc(lab["spouse"])} {mate}</span><br>' if mate else "")
                         + (tag(p["level"]) if par else "")
                         + (f'<br><span class="muted">{esc(p["source"])}</span>' if p.get("source") else "")
                         + "</div>")
            o.append("</div>")
        o.append("</section>")
    o.append(f'<section><h2>{esc(lab["contents"])}</h2><nav><ol>')
    o += [f'<li><a href="#{pre}c{i}">{esc(c["title"])}</a></li>' for i, c in enumerate(chapters, 1)]
    if data.get("open_questions"):
        o.append(f'<li><a href="#{pre}open">{esc(lab["open"])}</a></li>')
    o.append(f'</ol></nav><h2>{esc(lab["levels"])}</h2>')
    o += [f'<p>{tag(v)} {esc(lab[v + "_x"])}</p>' for v in LEVELS]
    o.append("</section>")
    for i, c in enumerate(chapters, 1):
        o.append(f'<section id="{pre}c{i}"><h2>{esc(c["title"])}</h2>')
        intro = c.get("intro") or []
        o += [f"<p>{esc(t)}</p>" for t in ([intro] if isinstance(intro, str) else intro)]
        for it in c.get("items", []):
            extra = f' <span class="muted">({esc(lab[it["basis"]])})</span>' if it["basis"] in ("index", "published") else ""
            count += 1
            o.append(f'<div class="item" id="{pre}i{count}"><p>{esc(it["claim"])} {tag(it["level"])}{extra}</p>')
            for im in images_of(it):
                f = base / im
                key = str(f.resolve())
                if key in shown:
                    if shown[key] != count:
                        o.append(f'<p class="muted"><a href="#{pre}i{shown[key]}">{esc(lab["shown"])}</a></p>')
                    continue
                shown[key] = count
                alt = esc(it.get("alt", it["claim"]))
                if seen is not None and key in seen:
                    o.append(f'<img alt="{alt}" data-same="{seen[key]}">')
                    continue
                name = ""
                if seen is not None:
                    seen[key] = f"img{len(seen) + 1}"
                    name = f' id="{seen[key]}"'
                b64 = base64.b64encode(f.read_bytes()).decode()
                o.append(f'<img{name} alt="{alt}" '
                         f'src="data:{TYPES[f.suffix.lower()]};base64,{b64}">')
            if it.get("frames"):
                o.append(f'<div class="scroll"><table><tr><th>#</th><th>{esc(lab["original"])}</th>'
                         f'<th>{esc(lab["translation"])}</th><th>{esc(lab["why"])}</th></tr>')
                for r in it["frames"]:
                    o.append(f'<tr><td>{esc(r.get("n", ""))}</td><td data-l="{esc(lab["original"])}"><span dir="auto">{esc(r.get("original", ""))}</span></td>'
                             f'<td data-l="{esc(lab["translation"])}">{esc(r.get("translation", ""))}</td>'
                             f'<td data-l="{esc(lab["why"])}">{esc(r.get("why", ""))}</td></tr>')
                o.append("</table></div>")
            if it.get("note"):
                o.append(f'<p>{esc(it["note"])}</p>')
            src = esc(it["source"])
            if it.get("url"):
                src = f'<a href="{esc(it["url"])}">{src}</a>'
            o.append(f'<p class="muted src">{esc(lab["source"])}: {src}</p></div>')
        o.append("</section>")
    if data.get("open_questions"):
        o.append(f'<section id="{pre}open"><h2>{esc(lab["open"])}</h2>')
        for q in data["open_questions"]:
            nxt = f'<br><span class="muted">{esc(lab["next"])}: {esc(q["next"])}</span>' if q.get("next") else ""
            o.append(f'<p><b>{esc(q["question"])}</b>{nxt}</p>')
        o.append("</section>")
    if data.get("show_logo") and LOGO.is_file():
        o.append('<footer><img class="logo" alt="" src="data:image/png;base64,'
                 f'{base64.b64encode(LOGO.read_bytes()).decode()}"> '
                 f'<span class="muted">{esc(lab["made_with"])}</span></footer>')
    o.append("</main>")
    return "\n".join(o)


def main():
    if "--print-labels" in sys.argv:
        print(json.dumps(LABELS["en"], indent=2))
        return
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json")
    p.add_argument("output")
    p.add_argument("--second", metavar="JSON", help="the same booklet in another language")
    p.add_argument("--include-living", action="store_true", help="only after they agreed")
    p.add_argument("--print-labels", action="store_true")
    a = p.parse_args()
    out = Path(a.output).resolve()
    if out.suffix.lower() == ".json" or out in [Path(x).resolve() for x in (a.json, a.second) if x]:
        sys.exit("The output must be an .html file, not one of the JSON files. For a second language use --second.")
    versions, problems = [], []
    for name in [a.json] + ([a.second] if a.second else []):
        src = Path(name)
        data = json.loads(src.read_text(encoding="utf-8"))
        lab = {**LABELS["en"], **LABELS.get(data.get("lang", "en")[:2], {}), **data.get("labels", {})}
        problems += [f"{src.name}: {x}" for x in check(data, src.parent, a.include_living)]
        versions.append((data, src.parent, lab))
    if a.second:
        problems += compare(versions[0][0], versions[1][0])
    if problems:
        sys.exit("Not built. Fix these first:\n- " + "\n- ".join(problems))
    page = build(*versions[0], second=versions[1] if a.second else None)
    Path(a.output).write_text(page, encoding="utf-8")
    print("Built", a.output)


if __name__ == "__main__":
    main()
