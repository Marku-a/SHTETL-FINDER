# Names, dates and ages

## Names
One person can appear under many names. Build the list before searching and keep it in `family.md`.

- **Scripts.** Write the name in every script the records may use: Latin, Cyrillic, Hebrew, Yiddish, German handwriting. A Yiddish or Hebrew spelling can find far more in the Jewish press than the Latin one.
- **Grammar endings.** In Polish and Russian records the ending changes with the case, so the same surname may end in -a, -y, -ę, -om, or have none.
- **Neighbour letters.** cz/ch/tsch, sz/sh/sch, w/v, k/c, s/z, i/y/j, ks/x, u/ó, rz/ż.
- **Older or shorter forms.** Before surnames settled, a family may appear under a patronymic or a shorter version of its name. Treat the link as a hypothesis until a record ties the two names together, for example by the same wife with the same maiden name at the same house.
- **When surnames began** differs: Austria and its lands 1787, France and the Netherlands about 1808–1812, the German states 1809–1834, the Russian Empire by laws of 1804 and 1835, Congress Poland 1821. Before that, expect a patronymic. Sephardic and Italian families often had stable surnames for centuries. Treat these years as a guide and confirm them for the place.
- **Naming after grandparents.** Ashkenazi families name after the dead. Many Sephardic and Italian families name after **living** grandparents, so a grandson with the same name says nothing about a death.
- **Changed on purpose.** Hungarian (Weisz to Vajda), Estonian, English and Hebrew name changes. Look for a note in the margin of the birth entry.
- **Endings by country.** Lithuanian -as, -ienė, -aitė; Latvian -s, -a; Czech and Slovak -ová; Hungarian -né for a wife, and the surname first. Take them off before searching elsewhere.
- **Emigrants** often changed the surname slightly and took a new first name. Look for the old religious name on the gravestone, with the father's name.
- **First names come in sets.** Jewish men often had a Hebrew name and a Yiddish partner, and records use either one or a pet form of either. Common sets: Aryeh, Yehuda = Leib, Lewek, Lejb; Dov = Ber, Berek; Tzvi, Naftali = Hirsh, Hersz; Ze'ev, Binyamin = Wolf; Menachem = Mendel; Ya'akov = Jankiel, Kopel; Yitzchak = Icek; Mordechai = Mordka, Motel; Asher = Anshel; Uri, Shraga = Fajwel. Women: Rivka = Rywka; Esther = Estera, Ester; Feigel, Fajga = Tzipora; Perl = Pnina, Perla. A set makes a match possible. It does not prove it.
- **Double names split.** "Tzvi Hirsh" may be Hersz in one record and Tzvi on the stone. A child was often named after a grandparent who had already died, which gives a hint about the family and about a death date, not proof.
- **Common surnames.** Keep only entries that match on other details. Do not list everyone.

Wildcards beat "fuzzy" search, which some sites quietly cap. Replace one letter at a time with `?` if the site supports it: for a surname of six letters, that is six searches. Then try the likely swaps, one at a time: the neighbour letters above, and also l/ł, e/a, c/ck and u/oo. Swap whole units, so the "sz" in a name becomes "sh" and not "zz". These are search ideas, not evidence.

## Dates
- **Two calendars.** In Russian Poland, records from the 1830s on usually show two dates, such as 3/15 May 1890: the first is Julian, the second Gregorian. Earlier civil records there normally use the Gregorian date alone. Imperial Russian papers may show the Julian date alone. Convert only a date that you know is Julian, and never convert the second date of a pair. The gap is 12 days in the 19th century and 13 from March 1900.
- **When the civil calendar changed** from Julian to Gregorian: Russia February 1918, Bulgaria 1916, Romania 1919, Serbia 1919, Greece 1923. Austria, Hungary, Germany and western Europe were Gregorian throughout the 19th century. Ottoman papers use Hijri or fiscal (Rumi) years.
- Hebrew dates begin at sunset. A death late in the evening carries the next Hebrew day.
- Registration may come days, months or years after the birth. Keep "born" and "registered" apart.
- Read month names in full. Similar-looking words, such as April and August in Cyrillic, get mixed up.


### Converting dates
- **Julian to Gregorian.** Add 12 days from 1 March 1800 (Julian), and 13 from 1 March 1900. Before March 1800 add 11. Example: 3 May 1890 becomes 15 May 1890.
- **Hebrew to Gregorian.** Calculate, do not recall. If you can run code, use a calendar that is built in: JavaScript's `Intl.DateTimeFormat` with the locale `en-u-ca-hebrew` gives the Hebrew date of any Gregorian day, so go through the days of the likely year until the wanted one appears. Work at noon UTC, so that no time zone moves the day. Otherwise use a calendar converter on the web. If neither is possible, give the month and year only, and say so.
- **Test the method first** on known dates: 25 Iyar 5650 is 15 May 1890, and 14 Adar II 5784 is 24 March 2024. If either comes out differently, the method is wrong.
- The Gregorian date is the daytime. The Hebrew day began at sunset the evening before.
- A leap year has two months of Adar. If a record from such a year says only "Adar", give both dates.
- A date that does not exist, such as 30 Iyar, means that something was read wrongly.

## Ages
Stated ages are often wrong by several years, more so for older people and on immigration papers. Work out the birth year from every record and compare. A conflict of a few years does not rule a match out, and an exact fit does not prove it. Write conflicts down.

## Addresses
Older records may give a house or mortgage number instead of a street address. City directories with house lists convert one to the other. Streets were renamed and renumbered, so check a directory from the right year.
