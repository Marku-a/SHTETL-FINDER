# booklet.json

```json
{
  "lang": "en",
  "title": "The Rozen family",
  "subtitle": "From Lublin to Haifa",
  "credit": "Research by ...",
  "updated": "2026-12-26",
  "draft": true,
  "people": [
    {"id": "p1", "name": "Hersz Rozen", "dates": "about 1850 – 1912", "parents": [], "spouses": ["p3"]},
    {"id": "p3", "name": "Rywka Rozen, née Blum", "dates": "about 1855 – ?", "parents": []},
    {"id": "p2", "name": "Abram Rozen", "dates": "1878 – 1941", "parents": ["p1", "p3"], "level": "proven", "source": "Birth record 55/1878"}
  ],
  "chapters": [
    {
      "title": "Hersz",
      "intro": ["One paragraph per item."],
      "items": [
        {
          "claim": "Hersz was a baker in Lublin.",
          "level": "proven",
          "basis": "document",
          "image": "documents/1878_birth_abram_marked.jpg",
          "alt": "Birth record of Abram Rozen, 1878",
          "frames": [
            {"n": 1, "original": "Герш Розенъ", "translation": "Hersz Rozen", "why": "The father's name"}
          ],
          "note": "What is uncertain or conflicting.",
          "source": "State Archive, record group, unit, record 55",
          "url": "https://..."
        }
      ]
    }
  ],
  "open_questions": [{"question": "Who were Hersz's parents?", "next": "Marriage record, about 1875"}],
  "labels": {}
}
```

- `level`: `proven`, `strong`, `hypothesis` or `family`. For a person in the tree, it is the level of the link to the parents, so it is needed only when there are parents. A proven link also needs `source`.
- `basis`: `document`, `index`, `published` or `testimony`. `index` is a database made from records, such as JRI-Poland. `published` is what somebody wrote: an encyclopedia, a book, an article, an online tree. `document` always needs an image, and `proven` always needs `document`. `testimony` goes with `family`.
- `image` is relative to the JSON file: JPG, PNG or WebP. For a claim that rests on several documents, give a list of images. When several claims use the same image, name it in each: the page shows it once, and later claims link back to it.
- `spouses` puts a couple in the same generation. Parents of the same child are placed together without it.
- A person may have `"living": true`. The build then stops, unless it is run with `--include-living` after the person agreed.
- `lang`: English and Hebrew labels are built in. For another language, give your own under `labels`, using the English keys printed by `--print-labels`.
- `"show_logo": true` adds a small "Made with Shtetl Finder" line at the end. It is off unless the user wants it.
- `labels.lang_name`: the language's own name, shown on the language button. English and Hebrew are built in.

## Two languages
Keep two files with the same structure, such as `booklet.en.json` and `booklet.he.json`, and build one page:

`build_booklet.py booklet.he.json booklet-draft.html --second booklet.en.json`

The page opens in the first language. One small button at the top switches everything to the other. The build stops if the two differ in people, levels, basis, links, frames or the original text of a document. If an image has words drawn in it, make one image per language. An image that both use is stored once.
