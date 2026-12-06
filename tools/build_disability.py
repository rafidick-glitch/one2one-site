# Builds the "people with disabilities" path (Hebrew): DPath.html + D1..D5.html.
# Steps 6–10 reuse the families screens (Step7, Step8, Step9, Step10, Step10b).
import html, re, os
E = html.escape
OUT = os.path.join(os.path.dirname(__file__), "..", "public")
base = open(os.path.join(OUT, "Step10c.html"), encoding="utf-8").read()
HEAD = base[:base.index("<body>")]
G, B, P = ("#E7F5E7", "#058B11"), ("#E3F3FE", "#00499A"), ("#F1EAFD", "#50009C")

def ul(items, size=30, gap=6):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<ul style="margin:6px 0 0;padding-inline-start:28px;font-size:{size}px;display:flex;flex-direction:column;gap:{gap}px">{li}</ul>'
def box(c, t, items, size=30, gap=6):
    return f'<div style="background:{c[0]};border-radius:20px;padding:22px 28px"><div style="font-size:24px;font-weight:700;color:{c[1]}">{E(t)}</div>{ul(items, size, gap)}</div>'
def link(url, text): return f'<a href="{E(url)}" style="color:#50009C">{E(text)}</a>'
def btn(href, text, primary=True):
    st = "background:#058B11;color:#fff" if primary else "background:#fff;color:#058B11;border:3px solid #058B11"
    return f'<a class="btn" href="{href}" style="display:inline-block;{st};text-decoration:none;font-weight:800;font-size:26px;padding:16px 36px;border-radius:16px">{E(text)}</a>'

def page(fname, title, label, h1, left, img, law, buttons):
    body = (f'<body>\n\n<div style="min-height:1090px;font-size:22px;line-height:1.6">\n'
      '<header style="display:flex;align-items:center;justify-content:space-between;padding:20px 64px;border-bottom:2px solid #D5DEE8">\n'
      '<a href="index.html" style="display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:800;font-size:28px"><img src="images/e8cc6ba02cc492b90515a26d2b77f12d.png" alt="" style="height:64px;width:auto;display:block">ONE2ONE CARE</a>\n'
      '<a href="DPath.html" style="font-size:20px">כל עשרת השלבים</a>\n</header>\n'
      f'<div style="padding:28px 64px 0;font-size:20px;font-weight:700;color:#50009C">{E(label)}</div>\n'
      '<section style="display:flex;flex-wrap:wrap;gap:40px;padding:12px 64px 32px;align-items:flex-start">\n<div style="flex:1 1 560px;display:flex;flex-direction:column;gap:16px">\n'
      f'<h1 style="margin:0 0 6px;font-size:54px;line-height:1.2;font-weight:800">{E(h1)}</h1>' + "".join(left) +
      '\n</div>\n<div class="colside" style="flex:0 1 460px;width:100%;max-width:460px;display:flex;flex-direction:column;gap:20px">'
      f'<img src="images/{img}" alt="" style="width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:24px">' + box(P, "החוק קובע", law, 28, 8) +
      '</div>\n</section>\n<div style="padding:0 64px 48px;display:flex;flex-wrap:wrap;gap:16px">' + "".join(buttons) + '</div>\n</div>\n\n</body>\n</html>\n')
    h = re.sub(r"<title>.*?</title>", f"<title>ONE2ONE CARE {E(title)}</title>", HEAD)
    open(os.path.join(OUT, fname), "w", encoding="utf-8").write(h + body)

KZ = "https://www.kolzchut.org.il/he/"
page("D1.html", "מבינים שצריך עזרה", "אנשים עם מוגבלות · שלב 1 מתוך 10", "מבינים שצריך עזרה צמודה",
 [box(G, "מה מרגישים", ["קשה יותר ויותר להסתדר לבד בפעולות היום־יום: לקום, להתלבש, להתרחץ, לאכול.", "בני המשפחה עייפים, ולפעמים גם מוותרים על העבודה כדי לעזור.", "ואם מדובר בילד/ה – ההורים כבר לא יכולים לבד, 24 שעות ביממה."]),
  box(B, "ONE2ONE מלווה אתכם", ["אתם המעסיקים – ולכן אתם מחליטים. אנחנו מסבירים כל שלב, בשפה פשוטה.", "עוזרים להבין איזה מסלול זכאות מתאים לכם, ומה צריך להכין.", "אחרי שמתחילים – כלי הניהול שומר על הזכויות של המטפל/ת, וגם עליכם."])],
 "disability_wheelchair_v2.jpg",
 ["היתר להעסקת עובד זר בסיעוד ניתן רק למי שזקוק לטיפול או להשגחה ברוב שעות היממה, בכל ימות השבוע.", "מי שזקוק לעזרה לכמה שעות בלבד – יכול להעסיק עובד ישראלי.<br>" + link(KZ+"זכאות_להעסקת_עובד_זר_בסיעוד", "זכאות להעסקת עובד זר בסיעוד (כל זכות)")],
 [btn("D2.html", "הבא: איזה מסלול מתאים לי"), btn("home.html", "חזרה", False)])

page("D2.html", "איזה מסלול מתאים לי", "אנשים עם מוגבלות · שלב 2 מתוך 10", "איזה מסלול מתאים לי?",
 [box(G, "מגיל 18 ועד גיל הפרישה – קצבת שירותים מיוחדים (שר\"מ)", ["מי שמקבל שר\"מ מביטוח לאומי זכאי להעסיק עובד/ת זר/ה – בלי קשר לגיל, ובלי מבחן תלות.", "שר\"מ מיועדת למי שיש לו נכות רפואית של 60% לפחות ומקבל קצבת נכות כללית, או נכות רפואית של 75% לפחות.", "מי שמקבל שר\"מ בשיעור נמוך מ־112% – הבקשה נבחנת בוועדה מקצועית, עם מסמכים שמראים צורך בטיפול ברוב שעות היממה."]),
  box(G, "ילדים – גמלת ילד נכה", ["משפחה שמקבלת גמלת ילד נכה בשיעור 100% לפחות יכולה לקבל היתר, אם מתקיים אחד מאלה:", "הילד/ה זקוק/ה למלווה שעוזר פיזית כדי ללכת לגן או לבית הספר;", "או זקוק/ה לליווי והשגחה רוב שעות היום ואינו/ה יכול/ה להשתתף במסגרת;", "או שיש צורך רפואי מיוחד בטיפול צמוד בבית, למשל בלילה.", "במקרה כזה ההורים הם המעסיקים."]),
  box(G, "מסלולים נוספים", ["נכי צה\"ל ונפגעי פעולות איבה – אם אושרו להם לפחות 17 שעות ליווי (משרד הביטחון או ביטוח לאומי).", "נכי עבודה – אם ביטוח לאומי הכיר בהם ברמת \"סיוע מרובה\" או \"תלוי בזולת\".", "מי שהגיע לגיל פרישה – עובר למסלול של גמלת סיעוד, כמו במסלול המשפחות."]),
  box(B, "ONE2ONE מלווה אתכם", ["עוזרים לזהות את המסלול שלכם, ומה מגישים בו.", "לא בטוחים? כתבו לנו ונעזור לבדוק."])],
 "4fc28386cb7dca4976272736f2ab5011.jpg",
 ["מקבלי שר\"מ זכאים להעסקת עובד זר ללא קשר לגילם ואינם צריכים לעבור בדיקה להערכת תלות.", "גמלת ילד נכה בשיעור 100% לפחות + אחת הנסיבות שנקבעו – ההחלטה בוועדה מקצועית מייעצת.<br>" + link(KZ+"העסקת_עובד_זר_לטיפול_בילד_נכה", "העסקת עובד זר לטיפול בילד נכה (כל זכות)"), "נכי צה\"ל: ניתן להמיר חלק משעות הליווי שאושרו לליווי של עובד/ת זר/ה.<br>" + link(KZ+"ליווי_סיעודי_לנכי_צה\"ל_וכוחות_הביטחון", "ליווי סיעודי לנכי צה\"ל (כל זכות)")],
 [btn("D3.html", "הבא: מסמכים רפואיים"), btn("D1.html", "חזרה", False)])

page("D3.html", "מסמכים רפואיים", "אנשים עם מוגבלות · שלב 3 מתוך 10", "מסמכים רפואיים והרופא המטפל",
 [box(G, "מה מכינים", ["סיכומי מחלה ומסמכים רפואיים עדכניים שמתארים את המצב והתפקוד היום־יומי.", "מכתב מהרופא/ה המטפל/ת שמסביר למה צריך טיפול או השגחה ברוב שעות היממה.", "לילדים: אישור ממנהל/ת המסגרת על שעות השהייה, וחוות דעת מהרווחה.", "אם יש הכנסה מעבודה – תלושי שכר."]),
  box(B, "ONE2ONE מלווה אתכם", ["רשימת מסמכים מסודרת לפי המסלול שלכם.", "מסבירים מה לבקש מהרופא – כך שהמכתב יענה בדיוק על מה שבודקים."])],
 "4f8db9e7446caa90b60e123dc3efb583.jpg",
 ["לבקשת היתר עבור ילד מצרפים: אישור מהמסגרת החינוכית, חוות דעת של גורמי הרווחה, חוות דעת עדכנית של הרופא המטפל, פרוטוקול הוועדה הרפואית ותצהיר חתום בפני עורך דין.<br>" + link(KZ+"העסקת_עובד_זר_לטיפול_בילד_נכה", "רשימת המסמכים (כל זכות)")],
 [btn("D4.html", "הבא: ביטוח לאומי"), btn("D2.html", "חזרה", False)])

page("D4.html", "ביטוח לאומי", "אנשים עם מוגבלות · שלב 4 מתוך 10", "ביטוח לאומי: תביעה, ועדה והחלטה",
 [box(G, "מה עושים", ["מגיל 18 ועד גיל הפרישה (למשל גם בני 30 או 40): מגישים תביעה לקצבת שירותים מיוחדים (שר\"מ). ילדים עד גיל 18: מגישים תביעה לגמלת ילד נכה.", "ביטוח לאומי קובע את שיעור הקצבה לפי בדיקה של הצורך בעזרה בפעולות היום־יום.", "לא אושר, או אושר בשיעור נמוך? אפשר לערער – שימו לב למועדים שבמכתב ההחלטה."]),
  box(G, "שיעורי שר\"מ ב־2026", ["50% – 1,943 ש\"ח בחודש", "112% – 4,501 ש\"ח בחודש", "188% – 7,181 ש\"ח בחודש", "235% – 9,126 ש\"ח בחודש"]),
  box(B, "ONE2ONE מלווה אתכם", ["מכינים אתכם לבדיקה ולוועדה.", "מזכירים לבדוק את התשובה ואת מועד הערעור."])],
 "4fd8f19d3ff60e294c77633f344eb3a6.jpg",
 ["הקצבה לשירותים מיוחדים היא כסף שמקבלים ישירות – והיא עוזרת לממן את העסקת המטפל/ת.", "בגיל פרישה אפשר להמיר את השר\"מ בגמלת סיעוד, אך אי אפשר לקבל את שתיהן.<br>" + link("https://www.btl.gov.il/benefits/Attendance_Allowance/pages/%D7%A9%D7%A2%D7%95%D7%A8%D7%99%20%D7%94%D7%A7%D7%A6%D7%91%D7%94.aspx", "סכומי הקצבה (ביטוח לאומי)")],
 [btn("D5.html", "הבא: היתר מרשות האוכלוסין"), btn("D3.html", "חזרה", False)])

page("D5.html", "היתר מרשות האוכלוסין", "אנשים עם מוגבלות · שלב 5 מתוך 10", "היתר להעסקת עובד/ת זר/ה",
 [box(G, "מה עושים", ["מגישים בקשה להיתר בשירות המקוון של רשות האוכלוסין וההגירה.", "מקבלי שר\"מ – בלי מבחן תלות. ילדים ומקבלי שר\"מ נמוך מ־112% – הבקשה עוברת לוועדה מקצועית.", "אחרי שההיתר מאושר – נרשמים בלשכה פרטית מורשית (תאגיד).", "לילדים: ההיתר ניתן ל־3 שנים. לבוגרים (מגיל 18): היתר ראשון ניתן לתקופה של עד 4 שנים; את בקשת ההארכה מגישים לפני שתוקפו פג.", "שימו לב: העובד/ת יכול/ה לעבוד בישראל בדרך כלל עד 63 חודשים מהכניסה הראשונה. אם הוא/היא עובד/ת אצלכם לפחות שנה ואתם צריכים להמשיך – אפשר לבקש הארכה מטעמים הומניטריים."]),
  box(B, "ONE2ONE מלווה אתכם", ["מסבירים את הטופס ומה מצרפים.", "מזכירים להאריך את ההיתר בזמן – 60 יום לפני שהוא פג."])],
 "3cbcc7ce651b28ebf9cd09ebab2a7ae5.jpg",
 ["אסור להעסיק עובד זר בלי היתר למעסיק ובלי אשרת עבודה (ב/1) לעובד.", "משך הטיפול בבקשה – כ־14 ימי עבודה.<br>" + link("https://www.gov.il/he/service/nursing_foreign_worker", "הגשת בקשה להיתר (gov.il)")],
 [btn("Step7.html", "הבא: חיפוש מטפל/ת (שלב 6)"), btn("D4.html", "חזרה", False)])

# DPath.html from Path.html
s = open(os.path.join(OUT, "Path.html"), encoding="utf-8").read()
lis = re.findall(r"<li style.*?</li>", s, re.S)
tmpl = lis[3]
def li(n, href, title, sub=""):
    x = re.sub(r'(justify-content:center">)\d+(</span>)', lambda m: m.group(1) + str(n) + m.group(2), tmpl, count=1)
    x = re.sub(r'href="Step4.html"', f'href="{href}"', x)
    subhtml = f'<span style="display:block;font-size:20px;font-weight:400;color:#4A5A6E">{E(sub)}</span>' if sub else ""
    return re.sub(r'(<a href="[^"]*"[^>]*>).*?(</a>)', lambda m: m.group(1) + E(title) + subhtml + m.group(2), x, count=1, flags=re.S)
items = [li(1,"D1.html","מבינים שצריך עזרה צמודה","לי, לילד/ה שלי או למישהו ממשפחתי"), li(2,"D2.html","איזה מסלול מתאים לי","שר\"מ, ילד נכה, צה\"ל, נכה עבודה"),
 li(3,"D3.html","מסמכים רפואיים והרופא המטפל"), li(4,"D4.html","ביטוח לאומי: תביעה, ועדה והחלטה"), li(5,"D5.html","היתר מרשות האוכלוסין"),
 li(6,"Step7.html","חיפוש מטפל/ת"), li(7,"Step8.html","ראיונות ותיאום ציפיות"), li(8,"Step9.html","בחירה ורישום בתאגיד"),
 li(9,"Step10.html","ניהול ההעסקה ב-ONE2ONE"), li(10,"Step10b.html","סיום ההעסקה ופרידה מהעובדת")]
a = s.index(lis[0]); b = s.index(lis[-1]) + len(lis[-1])
s = s[:a] + "\n".join(items) + s[b:]
s = re.sub(r"<title>.*?</title>", "<title>ONE2ONE CARE המסלול לאנשים עם מוגבלות</title>", s)
s = s.replace("משפחה של מבוגר/ת", "אנשים עם מוגבלות ובני משפחותיהם").replace("המסע: עשרה שלבים, מההבנה ועד הפרידה", "המסע: עשרה שלבים, מההבנה ועד הפרידה")
s = re.sub(r'(<img src="images/)[0-9a-f]+(\.jpg")', r"\1disability_wheelchair_v2\2", s, count=1)
open(os.path.join(OUT, "DPath.html"), "w", encoding="utf-8").write(s)
print("built DPath + D1..D5")
