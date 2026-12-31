# Shtetl Finder

Research the roots of a family from Europe with Claude. For families that came from Poland or any other country in Europe, mainly Jewish families, and moved to Israel or abroad.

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

## Try it
Three requests to start with:

1. "Start researching my family with Shtetl Finder. My grandfather was born in Radom around 1905 and moved to Haifa in 1934."
2. "Read this birth record, translate it, and mark the parents' names on it." Attach a scan or a photo.
3. "What does this gravestone say, and is a name hidden in the first letters of the lines?" Attach a photo.

More: "Here is my cousin's tree (GEDCOM). What is documented in it and what is not?" or "Write to the State Archive in Lublin and ask for this marriage record."

## Where it works
It is made for **Claude Projects**: one chat, several threads working side by side, shared files and memory. Create a project and write: "Start researching my family with Shtetl Finder". Threads that were already open before you added the plugin may not have it.

It also works in a regular Claude chat, where everything runs in one conversation and the two helper agents may be missing, and in Claude Code.

## If something does not work
- **Claude does not use the plugin.** Start a new chat or thread, and name it: "with Shtetl Finder".
- **An archive does not open.** Ask Claude which sites are blocked and what to do about each one. Some can be opened through a browser on your computer, and some you search yourself.
- **Claude cannot draw on a document or build the page.** This needs code execution. Without it, Claude describes the places in words.
- **The booklet does not open on your phone.** Ask for a private page (an artifact) or a PDF.

Questions, mistakes and ideas: [open an issue on GitHub](https://github.com/Marku-a/SHTETL-FINDER/issues). Issues are public, so leave out family details. For a security problem, open an issue that only asks for a private contact, without the details.

## Good to know
- **Not every site opens for Claude.** Many archives block automated access, and a project's cloud threads reach only the sites that its environment allows. You decide which more to allow, or let Claude work through a browser on your computer. You sign in and pass human checks yourself.
- **It uses your Claude plan.** Reading hundreds of scanned pages is expensive, so the plugin gives an estimate and waits for you first.
- **Places covered**: every country in Europe that Jewish families left, with Poland (Warsaw most of all) in the most detail, and Israel and Canada as destinations. The country guides list the archives, looked up in December 2026, and mark what was read on an official page and what still needs confirming. Advice for other destinations is general.
- **Some archives open only from certain countries.** The plugin has no VPN. It tells you when one may help, and you decide.
- **There are no guarantees.** Many records were destroyed. Claude can misread old handwriting, so check important findings in the document itself.
- **Privacy.** The plugin has no server of its own and collects nothing. Your files stay where you keep them with Claude, but a search sends the names you look for to the site being searched, and a letter goes to its archive. Think before you publish anything about living people. Full text: [Privacy](PRIVACY.md).

Hebrew instructions, an example booklet and a guide for families from other places are on the [GitHub page](https://github.com/Marku-a/SHTETL-FINDER).

This plugin is not connected to the 1980 book *Shtetl Finder* by Chester G. Cohen, to JewishGen, or to any archive or website it mentions.
