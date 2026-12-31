# Adapting this plugin to another origin

[עברית](ADAPTING.he.md)

Shtetl Finder has guides for Poland and the rest of Europe. If your family came from another part of the world, copy it and let Claude adapt it. The method (evidence levels, cross-checking, reading documents, letters, booklet, checks) stays as it is. What changes is the list of archives and the naming customs.

Copy the folder `plugins/shtetl-finder`, open it with Claude, and say:

> Adapt this plugin to families from [place]. Keep the method. Add a guide for [place] beside the ones in `europe/`, in the same format, using current information from the archives' own websites. Mark every source as "not tested" until we have found a known record in it.

Files to change:

| File | What |
|---|---|
| `.claude-plugin/plugin.json` | Name and description, so that it is not confused with this one |
| `skills/research/references/regions/` | Add a guide for the new origin, and link it from `europe.md` or beside it |
| `skills/research/references/finding-the-town.md` | Gazetteers and place names |
| `skills/research/references/names-and-dates.md` | Alphabets, spelling swaps, name sets, calendars |
| `skills/gravestone/` | Script, abbreviations and customs |
| `skills/start/SKILL.md` and `skills/research/SKILL.md` | Links to the guides, and the descriptions at the top |

Never put your family's own details in the plugin. They belong in your project.
