# Shtetl Finder

<img src="images/how-it-works-en.jpg" alt="Shtetl Finder in six steps: 1. Ask: who was the family, where did they come from, and what is at home. 2. Search: archives in Poland, Israel and around the world. 3. Read: old documents and headstones. 4. Cross-reference: names, spellings, addresses and relatives. 5. Verify: what is proven and what is only a hypothesis. 6. Build: a family booklet with all documents." width="480">

Research the roots of a family from Poland with Claude. For families that came from Poland, mainly Jewish families, and moved to Israel or abroad. [עברית](README.he.md)

You add the plugin and it asks you about your family: names, places, what you already have at home. If someone in the family has already done research, you can bring in all of it, and it becomes your family's knowledge base: sorted, with its source, and with conflicts marked. It stays in your own project. Then Claude searches archives and databases, compares what it finds, tells you what is proven and what is only a hypothesis, and can build a family booklet in which every document is shown, translated and explained.

## What it does
| Skill | What for |
|---|---|
| `start` | Interview, research files, first plan |
| `family-knowledge` | Bringing in what the family already has: trees (GEDCOM), books, earlier research, letters, photos, stories |
| `research` | Finding the town, searching archives, cross-checking spellings, addresses, wives and fathers, and telling namesakes apart |
| `read-document` | Reading and translating old records, with red frames on the important parts |
| `gravestone` | Hebrew stones: worn letters, dates, and names hidden in acrostics |
| `archive-letter` | Letters to archives, in their language. You send them |
| `booklet` | A family booklet in one or two languages, as a private page you can open on your phone or as a file |
| `check-draft` | A test before you show anything to the family |

## Install
It is made for **Claude Projects**: one chat, several threads working side by side, shared files and memory.

1. Download [shtetl-finder.zip](https://github.com/Marku-a/SHTETL-FINDER/raw/main/shtetl-finder.zip).
2. Open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), choose **Add**, then **Upload plugin**, and pick the file.
3. Create a new project and write: "Start researching my family with Shtetl Finder". Threads that were already open before you added the plugin may not have it.

It also works in a regular Claude chat, where everything runs in one conversation and the two helper agents may be missing, and in Claude Code, where one line installs it:

```
/plugin install shtetl-finder --marketplace Marku-a/SHTETL-FINDER
```

## Good to know
- **Not every site opens for Claude.** Many archives block automated access, and a project's cloud threads reach only the sites that its environment allows. You can allow more sites in the environment's settings, or let Claude work through a browser on your computer. You sign in and pass human checks yourself.
- **It uses your Claude plan.** Reading hundreds of scanned pages is expensive, so the plugin gives an estimate and waits for you first.
- **Tested places**: Poland (Warsaw most of all), Israel and Canada. Advice for other destinations is general.
- **There are no guarantees.** Many records were destroyed. Claude can misread old handwriting, so check important findings in the document itself.
- **Privacy.** The plugin has no server of its own and collects nothing. Your files stay where you keep them with Claude, but a search sends the names you look for to the site being searched, and a letter goes to its archive. Think before you publish anything about living people.

From somewhere else? See [ADAPTING.md](ADAPTING.md).

This plugin is not connected to the 1980 book *Shtetl Finder* by Chester G. Cohen, to JewishGen, or to any archive or website it mentions.
