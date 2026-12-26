---
name: booklet
description: Builds or updates a family history booklet as a single web page, with a tree, chapters, every document shown with red frames and translations, and open questions. Use when the user wants to present the findings to the family as a booklet, book, page or PDF.
---
# Build the family booklet

## What makes it trustworthy
- Every document is **shown**, framed, translated and explained. A fact without a document is allowed only if it is labelled: index only, published source, or family testimony. What comes from an encyclopedia, a book or an online tree is a published source, not an index.
- Every claim carries its level.
- Conflicts and open questions have their own place. Nobody has to guess what is missing.
- Living people stay out, unless they agreed.

If something is missing and has to be searched for, load the `research` skill first.

## Steps
1. Read `family.md`, `decisions.md` and the documents. Agree with the user on the language or languages (ask whether relatives need a second one; a single button on the page can switch between two), the branch to focus on, and the title. Suggested order: cover, tree, about the name, one chapter per generation from the oldest, open questions.
2. Write `booklet.json`. The format is in [references/format.md](references/format.md). Mark the document images first with the `read-document` skill.
3. Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/booklet/scripts/build_booklet.py" booklet.json booklet-draft.html`. It refuses to build when a claim based on a document does not show it, a claim has no source, or a person marked as living is in the tree. It cannot recognize living people in the text, so read the text for them yourself. If the path is not filled in, the script is in this skill's `scripts/` folder. If scripts cannot run here, write the page by hand and keep to the same rules.
4. Open the result, look at every page, then test it with the `check-draft` skill.
5. **Give the user something that opens where they are.** The HTML file opens in a computer's browser, and may not open inside the Claude mobile app or in a phone's messaging app. So:
   - If you can publish an artifact, publish the draft as a **private** artifact and give the link. This is the best way on a phone. Check it at phone width first. Tell the user that they are the only one who can open it until they share it.
   - Otherwise make a PDF as well, if you have a tool for that, for example a headless browser printing the page.
   - Attach the HTML file too, as the copy to keep.
   Ask whether it opened. For relatives, a PDF is usually the easiest to send.

Write for the family: short sentences, no jargon, a little about the place and the time. Background facts need sources too. Do not add drama that the documents do not support.

## Changing and sharing
Keep drafts apart from the released version. Release only after a clear yes. Then set `"draft": false`, build again and save it under a new name. Before publishing on the web, ask about privacy and photo rights, and remind the user that a public page can be copied and indexed.

If the booklet exists in two languages, build it with `--second` and make every change in both, including text inside pictures. Translate the meaning and keep the level of certainty: "probably" must not become a fact. Names and quotes from documents stay in their original spelling beside the translation.
