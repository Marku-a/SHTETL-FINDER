---
name: start
description: Starts or resumes research into a family that came from Poland or any other European country and moved to Israel or abroad. Use when someone wants to research their family history, ancestors, roots, shtetl or surname, or asks what this plugin does. Interviews them, brings in what the family already has, sets up the research files and picks the first searches.
---
# Start a family roots project

This plugin is built for families whose origin is in Europe, mainly Jewish families, who later moved to Israel or to another country. Speak the user's language throughout. They may know nothing about genealogy, so explain each term once, in a few words.

**Any search, even one small lookup, needs the `research` skill loaded first**, also when it is only part of a larger request. It has the check of which sites open, the guide to the archives and the log. 

## 1. Look before asking
Look for an existing `family-research/` folder (or the same files in the project's files). If it exists, read `research-log.md` and `open-questions.md`, say in a few lines where things stand, and continue from there. Do not repeat the interview.

## 2. Interview
Ask in small groups of 2 to 4 questions, not one long form. "I don't know" is a fine answer. Skip whatever the user already told you.

1. **The goal.** Which person or branch matters most? How far back? What should come out of it: an answer to one question, a family tree, a booklet?
2. **The earliest person they are sure about.** Name in every language and spelling they know, nicknames, approximate birth year, parents, spouse and maiden name, siblings, trade.
3. **Places.** Town, and country as it was called then and now. When did they leave, how, and where to? Religion or community, because records were often kept by community.
4. **What the family already has.** Ask this early, and always. Did anyone research before? A tree on a genealogy site, a family book, notes, answers from archives? Passports, certificates, letters, photos (also the backs), gravestones, recorded stories? One passport or one cousin's file can save days of searching. If there is anything, bring it in with the `family-knowledge` skill before planning searches. If there is nothing, that is fine too.
5. **Limits.** Free sources only, or is there a budget? Which sites can they sign in to? What must stay private?

Ask which relatives are still alive only so that you can keep them out of anything shared.

## 3. Create the research files
Make a `family-research/` folder. If this surface has no lasting folder, keep the same files in the project's files, or give them to the user at the end of the session and say that they should bring them back next time.

| File | Holds |
|---|---|
| `family.md` | People and facts. Every fact has a level (see below) and a source |
| `research-log.md` | Every search: date, site, exact words searched, filters, result, and what was not covered. Failures too |
| `open-questions.md` | Questions by priority, with the next step for each, and requests waiting for an answer |
| `decisions.md` | What the user decided: budget, topics that are closed, what stays private |
| `known-material.md` | What the family already had: each tree, book, letter or story, who made it and how they knew |
| `materials/` | Those files as they came, unchanged |
| `documents/` | Image of each document, named `year_type_person_place` |

Fact levels, used everywhere in this plugin:
- **Proven**: you read it by eye in a document that states it, or it follows from several documents that you read and nothing else explains them reasonably. Write down the reasoning.
- **Strong hypothesis**: several independent details fit, and one link is missing or rests on an index only.
- **Hypothesis**: it fits, and so could something else. A bare name in an index belongs here.
- **Family testimony**: what relatives remember. Valuable, and always labelled as such.

## In a Claude project (with a project chat and threads)
This plugin is designed for this setting. Do these once, at the start:
- **Shared files.** Put `family-research/` in the project's shared folder, so that every thread sees it.
- **What lasts.** Threads end, files stay. Keep the user's decisions, closed topics and requests awaiting an answer in `decisions.md` and `open-questions.md`, so that a new thread can continue from them.
- **Project instructions.** Offer the text in [references/project-instructions.md](references/project-instructions.md), filled in with the user's choices. Pasted into the project's settings, it gives every new thread the same rules.
- **Split the work by question, not by website.** Good threads: one per branch or question, one for letters to archives, one for the booklet. Only the booklet thread edits the booklet. Start with one or two threads, because each uses the plan's allowance.
- **Reaching the archives.** Cloud threads open only sites that their environment allows, and many archives also refuse automated access. Check early which of the first sites open, and tell the user at once exactly which to allow in the environment's network settings, and for which to connect a browser on their computer, where they sign in and pass human checks themselves. The `research` skill has the steps. A site that did not open was not searched: log it that way.
- **Say this before the first search.** From the cloud, most genealogy sites refuse Claude, so most of the work goes through the user's own browser. Ask once, in one list: is their computer on and its browser connected, and are they signed in to JewishGen and FamilySearch? Both accounts are free, and they open them themselves. If the family lived through the Holocaust, ask them also to open the Arolsen Archives search and accept its terms window, which hides the results until then. Add the main site of the country guide if it needs an account.

## 4. Choose the region guides
The guides are in the `research` skill, under `references/regions/`:
- `poland-jewish.md`: the origin, Poland. Warsaw in most detail.
- `europe.md`: every other country in Europe. It shows which of today's countries an old paper means, and leads to a guide for each.
- `israel.md` and `canada.md`: where they went.
- `other-destinations.md`: the United States, Britain, Argentina, France and everywhere else they went. General advice.

Usually you need the guide of the destination first, to find the exact town and the original name, and then the guide for the country of origin. Towns changed hands, so a family can need two.

If the family came from outside Europe, such as Morocco, Iraq or Yemen, say so plainly: the method still works, but the archive lists do not fit. Offer to go on with the method alone. First build a short guide for their region in `family-research/region-notes.md`, by the five questions at the end of `europe.md`, from the archives' own websites, and mark every source "not tested" until a known record was found in it.

## 5. Show the plan and begin
Show at most five first steps, cheapest and most promising first. Checking a key link from a relative's tree against its document often belongs here. Do not plan a search that the family has already done well. For each step say what it could reveal. Say what you need from the user (signing in somewhere, a photo of a document). Then start the first step that needs nothing from them, with the `research` skill.

Be honest about the odds. Many registers were destroyed, are closed for privacy, or are not online. A search that finds nothing is a normal result.
