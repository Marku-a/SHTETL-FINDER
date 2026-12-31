<div dir="rtl">

# התאמת הפלאגין למשפחות ממקום אחר

[English](ADAPTING.md)

בשטעטל פיינדר יש מדריכים לפולין ולשאר אירופה. אם המשפחה שלכם הגיעה מחלק אחר של העולם, העתיקו אותו ותנו לקלוד להתאים אותו. השיטה נשארת כמו שהיא: רמות הוודאות, ההצלבות, קריאת המסמכים, המכתבים, הספרון והבדיקות. מה שמשתנה הוא רשימת הארכיונים ומנהגי השמות.

העתיקו את התיקייה <code dir="ltr">plugins/shtetl-finder</code>, פתחו אותה עם קלוד וכתבו:

> תתאים את הפלאגין הזה למשפחות מ[המקום]. תשאיר את השיטה. תוסיף מדריך ל[המקום] ליד המדריכים שבתיקייה europe, באותו מבנה, לפי מידע עדכני מהאתרים של הארכיונים עצמם. תסמן כל מקור "not tested" עד שנמצא בו רשומה שאנחנו כבר מכירים.

הקבצים שצריך לשנות:

| קובץ | מה משנים |
|---|---|
| <code dir="ltr">.claude-plugin/plugin.json</code> | השם והתיאור, כדי שלא יתבלבלו עם הפלאגין הזה |
| <code dir="ltr">skills/research/references/regions/</code> | להוסיף מדריך למקום החדש, ולקשר אליו מ-<code dir="ltr">europe.md</code> |
| <code dir="ltr">skills/research/references/finding-the-town.md</code> | מאגרים של מקומות ושמות של מקומות |
| <code dir="ltr">skills/research/references/names-and-dates.md</code> | אלפביתים, חילופי איות, שמות ולוחות שנה |
| <code dir="ltr">skills/gravestone/</code> | הכתב, ראשי התיבות והמנהגים |
| <code dir="ltr">skills/start/SKILL.md</code> ו-<code dir="ltr">skills/research/SKILL.md</code> | הקישורים למדריכים והתיאורים שבראש הקובץ |

אף פעם לא מכניסים לפלאגין פרטים של המשפחה שלכם. המקום שלהם הוא בפרויקט שלכם.

</div>
