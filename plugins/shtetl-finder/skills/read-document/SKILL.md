---
name: read-document
description: Reads and translates an old document image, such as a civil record, passport, certificate, passenger list, directory page or newspaper notice, and marks the important parts on it. Use when the user shares a scan or photo of a family document, or a record needs transcribing.
---
# Read an old document

For a gravestone, use the `gravestone` skill. Before searching any site for a related record, load the `research` skill.

## 1. See it properly
Look at the whole page first, then crop and enlarge the part that matters. Work from the sharpest version there is. Straighten and raise contrast on a copy, and keep the original untouched. If it is still unreadable, say so and ask for a better scan or for help from someone who reads that script.

## 2. Transcribe before translating
Write what is there, line by line, in the original script and spelling. Mark doubtful letters with `[?]` and missing text with `[...]`. Do not fold in what you expect: if you are looking for a name, first read the letters without it, then compare with how the same clerk writes those letters elsewhere on the page.

Common traps: similar letters in Cyrillic and German handwriting; month names; numbers written as words (trust the words over a digit); grammar endings on names; the page's neighbouring record; a heading that began on the page before; set phrases and quotations that you know by heart, which the document may word differently.

**The language follows the ruler, not the family.** Expect Russian with Hebrew in the Russian Empire, German or Polish in Galicia, Hungarian in the lands of Hungary, German in old handwriting (Kurrent) in Germany, Austria and Bohemia, French, Dutch or Italian in the civil records of France, Belgium, the Netherlands and Italy, and Ladino in Hebrew cursive (Solitreo) in Sephardic communities. If you cannot read a script reliably, as may happen with Kurrent, Solitreo or Ottoman Turkish, say so, give only what is certain, and suggest a reader of that script.

## 3. Extract the facts
Type of record, number, place, date of event and date of registration, every person with role, age, trade, residence, parents and maiden names, witnesses, signatures, margin notes, stamps. Check arithmetic: age against birth year, Julian against Gregorian date.

## 4. Mark it
Every document shown to the family gets red frames on the important parts, with a number for each and, below the image, the original text, the translation, and a short explanation of why it matters.

Write down each box as fractions of the width and height (left, top, right, bottom), and keep the list in a file, so that a frame can be moved later:
```json
[{"n": 1, "box": [0.12, 0.30, 0.55, 0.36]}, {"n": 2, "box": [0.10, 0.62, 0.40, 0.70]}]
```
Then draw them on a **copy**, with whatever image tool you have here:
- Turn the photo upright first, by its own orientation data, or the frames will land in the wrong place.
- Red outline, about 1/400 of the longer side thick. No fill.
- The number in white on a red circle, outside the frame, to its left when there is room, so that it hides no text.
- Save under a new name, in high quality. Never over the original.

If you cannot draw on images here, describe the place of each part in words. **Open the result and check that each frame sits on the right words.** Fix and repeat until it does.

## 5. Record it
Save the original and the marked copy in `family-research/documents/`, and write the source in full: archive, record group and unit, record number, page or scan number, link, and date seen. Update `family.md` with the level of each fact. A fact is "proven" only for what the document states: a passenger list proves what was declared, not that it was true.

Then say what the document changes, and what to look for next because of it.
