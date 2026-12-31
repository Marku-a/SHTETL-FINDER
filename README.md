<p align="center"><img src="images/logo.png" alt="Shtetl Finder" width="160"></p>

<h1 align="center">Shtetl Finder · שטעטל פיינדר</h1>

<h3 align="center"><a href="#english">English</a> &nbsp;|&nbsp; <a href="#עברית">עברית</a></h3>

## English

<img src="images/how-it-works-en.jpg" alt="Shtetl Finder in six steps: 1. Ask: who was the family, where did they come from, and what is at home. 2. Search: archives in Poland, Israel and around the world. 3. Read: old documents and headstones. 4. Cross-reference: names, spellings, addresses and relatives. 5. Verify: what is proven and what is only a hypothesis. 6. Build: a family booklet with all documents." width="480">

Research the roots of a family from Europe with Claude. For families that came from Poland or any other country in Europe, mainly Jewish families, and moved to Israel or abroad.

You add the plugin and it asks you about your family: names, places, what you already have at home. If someone in the family has already done research, you can bring in all of it, and it becomes your family's knowledge base: sorted, with its source, and with conflicts marked. It stays in your own project. Then Claude searches archives and databases, compares what it finds, tells you what is proven and what is only a hypothesis, and can build a family booklet in which every document is shown, translated and explained.

### What it does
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

### Example
A page from a booklet about an invented family. The people and records are not real. For the whole booklet, download [example-booklet.html](example/example-booklet.html) and open it in a browser. One button switches between Hebrew and English.

<img src="images/example-en.jpg" alt="A birth record with numbered red frames, and a table with the original text, the translation and why each line matters" width="640">

### Try it
Three requests to start with:

1. "Start researching my family with Shtetl Finder. My grandfather was born in Radom around 1905 and moved to Haifa in 1934."
2. "Read this birth record, translate it, and mark the parents' names on it." Attach a scan or a photo.
3. "What does this gravestone say, and is a name hidden in the first letters of the lines?" Attach a photo.

More: "Here is my cousin's tree (GEDCOM). What is documented in it and what is not?" or "Write to the State Archive in Lublin and ask for this marriage record."

### Install
It is made for **Claude Projects**: one chat, several threads working side by side, shared files and memory.

1. Open [Shtetl Finder in Claude's plugin directory](<https://claude.ai/customize/plugins/id/d8e8f646-80a8-4b8a-8153-84bb55ef5caf%40anthropic-plugin-directory?via=directory>) and add it.
2. Create a new project and write: "Start researching my family with Shtetl Finder". Threads that were already open before you added the plugin may not have it.

If the page does not open, download [shtetl-finder.zip](https://github.com/Marku-a/SHTETL-FINDER/raw/main/shtetl-finder.zip), and in [claude.ai/customize/plugins](https://claude.ai/customize/plugins) choose **Add**, then **Upload plugin**.

It also works in a regular Claude chat, where everything runs in one conversation and the two helper agents may be missing, and in Claude Code, where one line installs it:

```
/plugin install shtetl-finder --marketplace Marku-a/SHTETL-FINDER
```

### If something does not work
- **Claude does not use the plugin.** Start a new chat or thread, and name it: "with Shtetl Finder".
- **An archive does not open.** Ask Claude which sites are blocked and what to do about each one. Usually you allow the site in the environment's settings, or connect a browser on your computer.
- **Claude cannot draw on a document or build the page.** Turn on code execution in Claude's settings. Without it, Claude describes the places in words.
- **The booklet does not open on your phone.** Ask for a private page (an artifact) or a PDF.

Questions, mistakes and ideas: [open an issue on GitHub](https://github.com/Marku-a/SHTETL-FINDER/issues). Issues are public, so leave out family details. For a security problem, open an issue that only asks for a private contact, without the details.

### Good to know
- **Not every site opens for Claude.** Many archives block automated access, and a project's cloud threads reach only the sites that its environment allows. You can allow more sites in the environment's settings, or let Claude work through a browser on your computer. You sign in and pass human checks yourself.
- **It uses your Claude plan.** Reading hundreds of scanned pages is expensive, so the plugin gives an estimate and waits for you first.
- **Places covered**: every country in Europe that Jewish families left, with Poland (Warsaw most of all) in the most detail, and Israel and Canada as destinations. The country guides list the archives, looked up in December 2026, and mark what was read on an official page and what still needs confirming. Advice for other destinations is general.
- **Some archives open only from certain countries.** The plugin has no VPN. It tells you when one may help, and you decide.
- **There are no guarantees.** Many records were destroyed. Claude can misread old handwriting, so check important findings in the document itself.
- **Privacy.** The plugin has no server of its own and collects nothing. Your files stay where you keep them with Claude, but a search sends the names you look for to the site being searched, and a letter goes to its archive. Think before you publish anything about living people. The full text is in [PRIVACY.md](plugins/shtetl-finder/PRIVACY.md).

From outside Europe? See [ADAPTING.md](ADAPTING.md).

This plugin is not connected to the 1980 book *Shtetl Finder* by Chester G. Cohen, to JewishGen, or to any archive or website it mentions.

---

<div dir="rtl">

## עברית

<img src="images/how-it-works-he.jpg" alt="שטעטל פיינדר בשישה צעדים: 1. שואל מי המשפחה, מאיפה באה ומה יש בבית. 2. מחפש בארכיונים בפולין, בישראל ובעולם. 3. קורא מסמכים ישנים ומצבות. 4. מצליב שמות, איותים, כתובות וקרובים. 5. בודק מה מוכח ומה רק השערה. 6. בונה ספרון משפחתי עם כל המסמכים." width="480">

חקר שורשים עם קלוד, למשפחות שמקורן בפולין או בכל מדינה אחרת באירופה, בעיקר משפחות יהודיות, ושעברו לישראל או לחו"ל.

מוסיפים את הפלאגין, והוא שואל אתכם על המשפחה: שמות, מקומות, ומה כבר יש בבית. אם מישהו במשפחה כבר חקר, אפשר להכניס את כל החומר, והוא הופך למאגר הידע של המשפחה: מסודר, עם המקור של כל פרט ועם סימון של סתירות. המאגר נשאר בפרויקט שלכם. אחר כך קלוד מחפש בארכיונים ובמאגרים, משווה בין הממצאים, אומר מה מוכח ומה רק השערה, ויכול לבנות ספרון משפחתי שבו כל מסמך מוצג, מתורגם ומוסבר.

### מה יש בו
| יכולת | בשביל מה |
|---|---|
| `start` | שאלות על המשפחה, קובצי מחקר ותוכנית ראשונה |
| `family-knowledge` | קליטה של מה שכבר יש למשפחה: עצי משפחה (GEDCOM), ספרים, מחקרים קודמים, מכתבים, תמונות וסיפורים |
| `research` | מציאת העיירה, חיפוש בארכיונים, הצלבה בין איותים, כתובות, נשים ואבות, והבחנה בין אנשים עם אותו שם |
| `read-document` | קריאה ותרגום של מסמכים ישנים, עם מסגרות אדומות על החלקים החשובים |
| `gravestone` | מצבות בעברית: אותיות שחוקות, תאריכים ושמות שמוסתרים באקרוסטיכון |
| `archive-letter` | מכתבים לארכיונים בשפה שלהם. אתם שולחים |
| `booklet` | ספרון משפחתי בשפה אחת או בשתיים, כדף פרטי שנפתח בטלפון או כקובץ |
| `check-draft` | בדיקה לפני שמראים משהו למשפחה |

### דוגמה
עמוד מתוך ספרון על משפחה בדויה. האנשים והרשומות אינם אמיתיים. את הספרון המלא אפשר להוריד מכאן: [example-booklet.html](example/example-booklet.html), ולפתוח בדפדפן. כפתור אחד מחליף בין עברית לאנגלית.

<img src="images/example-he.jpg" alt="רשומת לידה עם מסגרות אדומות ממוספרות, וטבלה עם הטקסט המקורי, התרגום ולמה כל שורה חשובה" width="640">

### מה לכתוב
שלוש בקשות להתחלה:

1. "תתחיל לחקור את המשפחה שלי עם Shtetl Finder. סבא שלי נולד בראדום בערך ב-1905 ועבר לחיפה ב-1934."
2. "תקרא את רשומת הלידה הזאת, תתרגם אותה ותסמן עליה את שמות ההורים." מצרפים סריקה או תמונה.
3. "מה כתוב במצבה הזאת, והאם מסתתר שם באותיות הראשונות של השורות?" מצרפים תמונה.

ועוד: "הנה העץ של בת הדודה שלי (GEDCOM). מה מתועד בו ומה לא?" או "תכתוב לארכיון המדינה בלובלין ותבקש את רשומת הנישואים הזאת."

### התקנה
הפלאגין מותאם ל-**Claude Projects**: צ'אט אחד, כמה שרשורים שעובדים במקביל, קבצים משותפים וזיכרון.

1. פותחים את [Shtetl Finder בחנות הפלאגינים של Claude](<https://claude.ai/customize/plugins/id/d8e8f646-80a8-4b8a-8153-84bb55ef5caf%40anthropic-plugin-directory?via=directory>) ומוסיפים אותו.
2. פותחים פרויקט חדש וכותבים: "תתחיל לחקור את המשפחה שלי עם Shtetl Finder". ייתכן ששרשורים שכבר היו פתוחים לפני ההוספה לא יכירו את הפלאגין.

אם הדף לא נפתח, מורידים את [shtetl-finder.zip](https://github.com/Marku-a/SHTETL-FINDER/raw/main/shtetl-finder.zip), וב-[claude.ai/customize/plugins](https://claude.ai/customize/plugins) בוחרים **Add** ואז **Upload plugin**.

הוא עובד גם בצ'אט רגיל של קלוד, שם הכול קורה בשיחה אחת ואולי בלי שני סוכני העזר, וגם ב-Claude Code, שם מתקינים בשורה אחת:

<div dir="ltr">

```
/plugin install shtetl-finder --marketplace Marku-a/SHTETL-FINDER
```

</div>

### אם משהו לא עובד
- **קלוד לא משתמש בפלאגין.** פותחים צ'אט או שרשור חדש וכותבים במפורש "עם Shtetl Finder".
- **ארכיון לא נפתח.** שואלים את קלוד אילו אתרים חסומים ומה עושים עם כל אחד. בדרך כלל מתירים את האתר בהגדרות הסביבה, או מחברים דפדפן במחשב.
- **קלוד לא מצליח לסמן על מסמך או לבנות את הספרון.** מפעילים בהגדרות של קלוד את הרצת הקוד. בלעדיה קלוד מתאר את המקומות במילים.
- **הספרון לא נפתח בטלפון.** מבקשים דף פרטי (artifact) או PDF.

שאלות, טעויות ורעיונות: [פותחים פנייה ב-GitHub](https://github.com/Marku-a/SHTETL-FINDER/issues). הפניות גלויות לכולם, אז לא כותבים בהן פרטים על המשפחה. על בעיית אבטחה פותחים פנייה שרק מבקשת דרך פרטית ליצור קשר, בלי הפרטים.

### כדאי לדעת
- **לא כל אתר נפתח לקלוד.** הרבה ארכיונים חוסמים גישה אוטומטית, והשרשורים בענן מגיעים רק לאתרים שהסביבה של הפרויקט מתירה. אפשר להתיר עוד אתרים בהגדרות הסביבה, או לתת לקלוד לעבוד דרך דפדפן במחשב שלכם. אתם מתחברים לאתרים ומסמנים "אני לא רובוט" בעצמכם.
- **זה משתמש במכסה של המנוי שלכם.** קריאה של מאות דפים סרוקים יקרה, ולכן הפלאגין נותן קודם הערכה ומחכה להחלטה שלכם.
- **המקומות שיש להם מדריך:** כל המדינות באירופה שמהן יצאו משפחות יהודיות, ופולין (בעיקר ורשה) בפירוט הרב ביותר, וגם ישראל וקנדה כיעדים. המדריכים מפרטים את הארכיונים של כל מדינה לפי בדיקה מדצמבר 2026, ומסומן בהם מה נקרא בדף רשמי ומה עוד צריך לאמת. ליעדים אחרים יש עצות כלליות.
- **יש ארכיונים שנפתחים רק ממדינות מסוימות.** אין בפלאגין VPN. הוא אומר מתי VPN יכול לעזור, ואתם מחליטים.
- **אין הבטחות.** הרבה רשומות הושמדו. קלוד יכול לטעות בקריאת כתב יד ישן, ולכן כדאי לבדוק ממצאים חשובים במסמך עצמו.
- **פרטיות.** לפלאגין אין שרת משלו והוא לא אוסף כלום. הקבצים נשארים איפה שאתם שומרים אותם עם קלוד, אבל חיפוש שולח את השמות שמחפשים לאתר שבו מחפשים, ומכתב מגיע לארכיון. חשבו לפני שמפרסמים משהו על אנשים חיים. הנוסח המלא (באנגלית): [PRIVACY.md](plugins/shtetl-finder/PRIVACY.md).

המשפחה הגיעה ממקום שמחוץ לאירופה? ראו [איך מתאימים את הפלאגין](ADAPTING.he.md).

הפלאגין אינו קשור לספר *Shtetl Finder* של Chester G. Cohen משנת 1980, ל-JewishGen או לאף ארכיון או אתר שמוזכרים בו.

</div>
