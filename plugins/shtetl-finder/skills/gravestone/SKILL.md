---
name: gravestone
description: Reads a gravestone photo, mainly Jewish stones in Hebrew, including worn letters, abbreviations, dates, symbols, and names hidden in acrostics or marked letters. Use when the user shares a gravestone photo, looks for a grave, or asks about an acrostic or code on a stone.
---
# Read a gravestone

**Any search, even one small lookup, needs the `research` skill loaded first**, also when it is only part of a larger request. It has the check of which sites open, the guide to the archives and the log. This skill only reads the stone.

A stone can add a whole generation, because it gives the father's name. It may also hide the name of the person in the poem itself.

## 1. Find the best photo
Look for the largest version on the site, and other photos of the same stone. Side light shows worn letters best, so ask a visitor for one if the stone matters. Never clean, dig or touch a stone, or ask a stranger to: that is for the cemetery's own conservators.

Photos belong to whoever took them. Ask before publishing, and give the credit they ask for.

## 2. Read line by line
Write each line exactly, right to left, in a text file, one stone line per text line. Use:
- `?` for one letter you cannot read (not a guess)
- `/` between the two halves of a line, if the poem is built in halves or columns

**Read the letters, not the verse you remember.** Stones often change a verse to fit the person or the rhyme, or by the carver's mistake. A familiar phrase is where misreadings happen. For each such word, look at the enlarged photo and check the number of letters and the shape of the last one (ם, ה, ך, ן and ת differ clearly). Write what is carved. Then note separately how the usual wording differs.

Read it twice, some time apart, before comparing it with the database's version. If the two differ, show both. Keep "read on the stone" apart from "according to the database".

Common parts: פ"נ or פ"ט (here lies), ב"ר or בר (son of), בת (daughter of), ז"ל (of blessed memory), הלוי (Levite), הכהן (Kohen), נפטר/ה or נפ' (died), תנצב"ה (closing blessing). Symbols: raised hands for a Kohen, a jug for a Levite, candles for a woman, books for a scholar, a broken tree or candle for a life cut short.

## 3. The date
Hebrew letters give the year, usually without the thousands: תר"ן is 650, which is 5650.
Add up the letters: א to ט are 1 to 9, י to צ are 10 to 90 (י 10, כ 20, ל 30, מ 40, נ 50, ס 60, ע 70, פ 80, צ 90), ק 100, ר 200, ש 300, ת 400. Final letters count like the regular ones. 15 and 16 are written ט"ו and ט"ז. A ה before the hundreds stands for 5000. Letters may be reordered to make or avoid a word. Write the sum out, letter by letter.
Convert the full date as described under "Converting dates" in the `research` skill's `references/names-and-dates.md`. The Hebrew day begins at the sunset before.

**A worn letter in the date is not the end.** Work through the possibilities:
1. Put `?` for every letter you are not sure of, also one that merely looks like another (ו ז י ן, ה ח ת, ד ר, ב כ). List every number it can be, by trying each letter in that place: a day "י?" can be 11 to 14 or 17 to 19, and a year "תרנ?" can be 5651 to 5659. Strike out only what the photo rules out. A whole letter may also be gone, most often a thin י before a clear letter: a day that looks like ז can be טז, יז or כז. Unless the photo shows smooth, undamaged stone there, keep 16, 17 and 27 in the list beside 7.
2. Convert every combination of day, month and year that remains, and put them in one table with the weekday of each. If the stone names the weekday, strike out the rest; it often leaves one date.
3. Compare with every other source: the cemetery database, a death record, a tree, an obituary. Say which reading each one supports.

A match with another source makes that reading a strong hypothesis, not proof, and the source must not itself come from this stone. The shape of one worn letter, by itself, makes a hypothesis and no more. Open your answer with the short list, all readings side by side with what speaks for each. You may say which looks likelier, but a worn letter cannot rule the others out, so never write "1892 and not 1894" and do not put one year in a headline, a tree or a booklet without the others. Only a clearly visible stroke, or an independent document, removes a reading.

## 4. Look for hidden names
Verses on Ashkenazi stones often carry the name of the person. Check, in this order:
1. **First letters of the lines** (acrostic). Skip opening lines such as פ"נ; the name may begin at line 2 or 3.
2. **First letters of the half lines**, when the poem is written in halves or columns.
3. **The first word** of each line, and larger, dotted or decorated letters.
4. **Last letters of the lines.**
5. **A year in marked letters** (chronogram): add the values of the marked letters only.
6. **A verse or phrase chosen for the name**, or the name worked into the sentence.

Write out the strings themselves: the first letter of every line, the first letter of every half line, and the last letter of every line, with `?` for each one you cannot read. Then list the names the family would expect: the person, both parts of a double name, the father, and Yiddish partners. Slide each name along each string and compare letter by letter. Treat final letters as regular ones, and count how many letters are clear and how many fell on a `?`. A name that fits only where most letters are `?` does not count.

Then open the photo again and check every letter that the name needs, one by one. Knowing the name makes you see it, so ask what each letter looks like without the name.

## 5. How sure is it?
| What you see | Level |
|---|---|
| Every letter clear, in consecutive line openings, spelling a full name of four letters or more | The acrostic is proven. Whose name it is still has to be shown |
| Some letters worn, but every readable one fits, and the name is known from another source | Strong hypothesis |
| Letters picked from half lines or skipped lines, or several unreadable | Hypothesis |
| Two or three letters, or a name found only after trying many patterns | Probably chance. Mention it only as such |

Small strokes or dots above letters may mark an acrostic, an abbreviation, a number, or be damage. If the same mark also appears on letters outside the name, it does not support the name. Say what you do not know.

An acrostic gives a first name and sometimes the father's. It does not prove the link to your family. Cross-check the date, father and place with the `research` skill.

## 6. Show it
Mark the photo with numbered frames using the `read-document` skill: one frame per letter of the name, and an enlarged strip of the worn ones, so that the family can judge for themselves. Ask a relative who reads Hebrew about one clear crop and one exact question, before telling them what you think it says.
