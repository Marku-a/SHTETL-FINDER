# Reading a GEDCOM file

A tree exported from a genealogy site or program. Some sites wrap it in a zip.

## The format
Each line has a level, an optional ID, a tag and a value. A line belongs to the nearest line above it with a lower level.

```
0 @I23@ INDI
1 NAME Abram /Rozen/
1 BIRT
2 DATE 14 MAR 1878
2 PLAC Lublin
2 SOUR @S4@
1 FAMC @F7@
```

- `INDI` is a person, `FAM` a family, `SOUR` a source. The surname stands between slashes.
- `FAMC` points to the family where the person is a child, `FAMS` to a family where they are a spouse. In a family, `HUSB`, `WIFE` and `CHIL` point to the people.
- `PEDI`, `_FREL` and `_MREL` can say that a parent is adoptive, foster or a step-parent. Say so, and do not show it as birth.
- `CONC` continues a long text on the same line, `CONT` on a new line.
- `ABT`, `EST` and `CAL` are estimates, `BEF` and `AFT` limits. `@#DJULIAN@` and `@#DHEBREW@` mark another calendar.

**Letters that come out wrong.** The `CHAR` line near the top names the encoding, but it is not always true. If it fails, try cp1255 for Hebrew and cp1250 for Polish.

## What to take out
1. **Summary.** How many people and families, the years covered, the most common surnames and places, and how many people have no source at all.
2. **The person** the research is about. Search all spellings, and nicknames too (`NICK`, `_AKA`, `_MARNM`).
3. **The direct line** upwards from that person, one generation at a time, through `FAMC`. Watch for loops: a person who is their own ancestor is a mistake in the file.
4. **Everything about each person on that line**, with the source given for every fact, or "no source".

Count the `INDI` lines, and check that your summary has the same number, so that nobody was dropped.

## What cannot be right
Compare only dates that are given as exact. Report, do not correct:
- death before birth, or a life of more than 110 years
- a mother under 13 or over 55 at a birth, a father under 13 or over 80
- a child born after the mother's death, or more than about nine months after the father's
- a marriage before the age of 13, or after a death
- the same name and birth year twice: perhaps one person entered two times

## The living
A person may be alive if the file shows no death or burial and they were born less than 110 years ago. If there is no birth date, judge by their parents and children. If you cannot tell, treat them as living. Do not copy their details into the research files, and do not show them in a summary.
