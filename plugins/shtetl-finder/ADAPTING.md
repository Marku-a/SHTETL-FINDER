# Adapting this plugin to another origin

[עברית](ADAPTING.he.md)

Shtetl Finder is built for families from Poland. If yours came from somewhere else, copy it and let Claude adapt it. The method (evidence levels, cross-checking, reading documents, letters, booklet, checks) stays as it is. What changes is the list of archives and the naming customs.

Copy the folder, open it with Claude, and say:

> Adapt this plugin to families from [place]. Keep the method. Replace the Poland guide with one for [place], in the same format, using current information from the archives' own websites. Mark every source as "not tested" until we have found a known record in it.

Files to change:

| File | What |
|---|---|
| `.claude-plugin/plugin.json` | Name and description, so that it is not confused with this one |
| `skills/research/references/regions/poland-jewish.md` | Replace with a guide for the new origin |
| `skills/research/references/finding-the-town.md` | Gazetteers and place names |
| `skills/research/references/names-and-dates.md` | Alphabets, name sets, calendars |
| `skills/research/scripts/names.py` | The `GROUPS` table of spelling swaps |
| `skills/gravestone/` | Script, abbreviations and customs |
| `skills/start/SKILL.md` and `skills/research/SKILL.md` | Links to the guides, and the descriptions at the top |

Never put your family's own details in the plugin. They belong in your project.
