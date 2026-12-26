<div dir="rtl">

# התאמת הפלאגין למשפחות ממקום אחר

[English](ADAPTING.md)

שטעטל פיינדר נבנה למשפחות שמקורן בפולין. אם המשפחה שלכם הגיעה ממקום אחר, העתיקו אותו ותנו לקלוד להתאים אותו. השיטה נשארת כמו שהיא: רמות הוודאות, ההצלבות, קריאת המסמכים, המכתבים, הספרון והבדיקות. מה שמשתנה הוא רשימת הארכיונים ומנהגי השמות.

העתיקו את התיקייה, פתחו אותה עם קלוד וכתבו:

> תתאים את הפלאגין הזה למשפחות מ[המקום]. תשאיר את השיטה. תחליף את המדריך לפולין במדריך ל[המקום], באותו מבנה, לפי מידע עדכני מהאתרים של הארכיונים עצמם. תסמן כל מקור "not tested" עד שנמצא בו רשומה שאנחנו כבר מכירים.

הקבצים שצריך לשנות:

| קובץ | מה משנים |
|---|---|
| <code dir="ltr">.claude-plugin/plugin.json</code> | השם והתיאור, כדי שלא יתבלבלו עם הפלאגין הזה |
| <code dir="ltr">skills/research/references/regions/poland-jewish.md</code> | להחליף במדריך למקום החדש |
| <code dir="ltr">skills/research/references/finding-the-town.md</code> | מאגרים של מקומות ושמות של מקומות |
| <code dir="ltr">skills/research/references/names-and-dates.md</code> | אלפביתים, שמות ולוחות שנה |
| <code dir="ltr">skills/research/scripts/names.py</code> | הטבלה <code dir="ltr">GROUPS</code>, שבה חילופי האיות |
| <code dir="ltr">skills/gravestone/</code> | הכתב, ראשי התיבות והמנהגים |
| <code dir="ltr">skills/start/SKILL.md</code> ו-<code dir="ltr">skills/research/SKILL.md</code> | הקישורים למדריכים והתיאורים שבראש הקובץ |

אף פעם לא מכניסים לפלאגין פרטים של המשפחה שלכם. המקום שלהם הוא בפרויקט שלכם.

</div>
