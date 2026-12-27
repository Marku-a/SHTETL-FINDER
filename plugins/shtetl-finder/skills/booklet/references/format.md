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
          "image": "documents/[file name of the marked copy]",
          "alt": "Birth record of Abram Rozen, 1878",
          "frames": [
            {"n": 1, "original": "Герш Розенъ", "translation": "Hersz Rozen", "why": "The father's name"}
          ],
          "note": "What is uncertain or conflicting.",
          "source": "State Archive, record group, unit, record 55",
          "url": "[web address of the record]"
        }
      ]
    }
  ],
  "open_questions": [{"question": "Who were Hersz's parents?", "next": "Marriage record, about 1875"}]
}
```

- `level`: `proven`, `strong`, `hypothesis` or `family`. For a person in the tree, it is the level of the link to the parents, so it is needed only when there are parents. A proven link also needs `source`.
- `basis`: `document`, `index`, `published` or `testimony`. `index` is a database made from records, such as JRI-Poland. `published` is what somebody wrote: an encyclopedia, a book, an article, an online tree. `document` always needs an image, and `proven` always needs `document`. `testimony` goes with `family`.
- `image` is the path from the JSON file to the picture, in a format that every browser shows. For a claim that rests on several documents, give a list of images. When several claims use the same image, name it in each: the page shows it once, and later claims link back to it.
- `spouses` puts a couple in the same generation. Parents of the same child are placed together without it.
- A person may have `"living": true`. They stay out of the page, unless they agreed.
- `lang`: the language of the page. Hebrew and Yiddish pages run right to left.
- `"show_credit": true` adds a small "Made with Shtetl Finder" line at the end. It is off unless the user wants it.

## Before building
Go through every person and every claim. Any "no" stops the build:
- Does every claim have a level, a basis and a source?
- Does every claim with the basis `document` show its image, and does the file exist?
- Is every `proven` claim based on a `document`?
- Do `family` and `testimony` appear only together?
- Does every link to parents have a level, and every proven link a source?
- Does every `parents` and `spouses` ID exist, and is nobody their own ancestor?
- Are all living people out? Read the free text too, not only the tree.

## The page
One HTML file that works offline: styles inside it, images embedded, nothing loaded from the internet. If you can run code, write a small program that turns `booklet.json` into the page, so that a change means building again and not editing by hand. Put text into the page as text, with `<`, `>`, `&` and quotes escaped, and link only to `https://` or `http://` addresses.

Order: a red "DRAFT, not approved" bar while `draft` is true, the cover with title, subtitle, credit and "Last updated", contents, how sure are we (one line for each level), the tree, the chapters, open questions.

- **The tree** goes by generation, oldest first, with couples side by side. Each person shows name, dates, parents, spouse, and the level of the link to the parents.
- **Each claim** shows, in this order: the claim, its level as a coloured label with the word in it, the marked document, a table (number, in the document, translation, why it matters), the note, and the source with its link. A claim that rests on an index or a publication says so beside the level.
- **Look:** calm and readable. Serif text of about 18 px on a warm light background, one column up to about 820 px wide, alt text on every image.
- **On a phone** (390 px wide) nothing scrolls sideways: each table row becomes a small card with its headings. Buttons are at least 44 px high.

## Two languages
Keep two files with the same structure, such as `booklet.en.json` and `booklet.he.json`, and build one page from both.

The page opens in the first language. One small button at the top switches everything to the other. Before building, compare the two files. They must not differ in people, levels, basis, links, frames or the original text of a document. If an image has words drawn in it, make one image per language. An image that both use is stored once.
