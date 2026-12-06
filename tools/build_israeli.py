"""Israeli (hourly) caregiver vs live-in foreign caregiver: new page Step5il.html in 4 languages,
the fork on Step5.html, and a comparison table on Step4c.html. Idempotent. Numbers are live (data-v)."""
import os, re
ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
SRC = "https://www.btl.gov.il/benefits/Long_Term_Care/Pages/money.aspx"
def v(key, txt): return f'<span data-v="{key}">{txt}</span>'
F = [1708, 2484, 3478, 4471, 5465, 6458]; I = [1708, 2484, 4223, 5217, 6458, 7452]
HF = {2: 10, 3: 14, 4: 18, 5: 22, 6: 26}; HI = {2: 10, 3: 17, 4: 21, 5: 26, 6: 30}
fmt = lambda n: f"{n:,}"

L = {
 "he": dict(dir="rtl", pre="", step="שלב 4 · מי יטפל?", title="מטפלת ישראלית או עובדת זרה?",
   feel="רוצים לבחור את מה שהכי נכון ליקירכם, ולהבין מה ההבדל.",
   diff_h="מה ההבדל", diff=["<b>מטפלת ישראלית</b> מגיעה לשעות קבועות ביום, בדרך כלל עד 8 שעות, וחוזרת לביתה. לא צריך היתר ממשרד הפנים ולא רישום בלשכה פרטית.",
                         "<b>עובדת זרה</b> גרה בבית ונמצאת עם יקירכם לאורך היממה. צריך היתר ממשרד הפנים ורישום בלשכה פרטית (תאגיד)."],
   tbl_h="הגמלה לפי סוג המטפל/ת (מ־1.8.2026)", cols=["רמה", "שעות בשבוע – ישראלית", "שעות בשבוע – עובדת זרה", "בכסף – ישראלית", "בכסף – עובדת זרה"],
   cash_h="מתי מקבלים את כל הגמלה בכסף", cash="רק כשהמטפל/ת עובד/ת לפחות 12 שעות ביממה, 6 ימים בשבוע, אינו/ה בן משפחה, ויש חוזה כתוב. מטפלת ישראלית לכמה שעות ביום מקבלים בדרך כלל כשעות טיפול דרך חברת סיעוד, ואפשר להמיר חלק מהשעות לכסף.",
   law_h="החוק קובע", law_link="אפשרות לקבל קצבה בכסף (הביטוח הלאומי)",
   o2o="ONE2ONE: מערכת הניהול שלנו מותאמת כרגע להעסקת עובדת זרה שגרה בבית. ההסברים באתר מתאימים לשתי הדרכים.",
   b_il="מטפלת ישראלית: לראיון ולהיכרות", b_f="עובדת זרה: לשלב 5, משרד הפנים", back="חזרה", all="כל עשרת השלבים",
   s5_li="<li><b>אושר:</b> בוחרים מטפלת ישראלית או עובדת זרה, וממשיכים.</li>", s5_btn="אושר: מטפלת ישראלית או עובדת זרה?",
   s4c_h="מטפלת ישראלית או עובדת זרה – כמה שעות וכמה כסף"),
 "en": dict(dir="ltr", pre="", step="Step 4 · Who will care?", title="An Israeli caregiver or a live-in foreign caregiver?",
   feel="You want what is best for your loved one, and to understand the difference.",
   diff_h="The difference", diff=["<b>An Israeli caregiver</b> comes for set hours each day, usually up to 8 hours, and goes home. No Interior Ministry permit and no registration with a private agency are needed.",
                                "<b>A foreign caregiver</b> lives in the home and is with your loved one around the clock. An Interior Ministry permit and registration with a private agency are needed."],
   tbl_h="The benefit by type of caregiver (from 1.8.2026)", cols=["Level", "Hours a week – Israeli", "Hours a week – foreign", "In cash – Israeli", "In cash – foreign"],
   cash_h="When the whole benefit is paid in cash", cash="Only when the caregiver works at least 12 hours a day, 6 days a week, is not a family member, and there is a written contract. An Israeli caregiver for a few hours a day is usually provided as care hours through a care company, and some of the hours can be swapped for cash.",
   law_h="The law says", law_link="Option to receive the benefit in cash (National Insurance)",
   o2o="ONE2ONE: our management system currently fits employing a live-in foreign caregiver. The explanations on the site fit both ways.",
   b_il="Israeli caregiver: to the interview", b_f="Foreign caregiver: to step 5, the Interior Ministry", back="Back", all="All ten steps",
   s5_li="<li><b>Approved:</b> choose an Israeli caregiver or a foreign caregiver, and continue.</li>", s5_btn="Approved: Israeli or foreign caregiver?",
   s4c_h="Israeli or foreign caregiver – how many hours and how much money"),
 "ru": dict(dir="ltr", pre="", step="Шаг 4 · Кто будет ухаживать?", title="Израильская сиделка или иностранная работница, живущая в доме?",
   feel="Хочется выбрать лучшее для близкого человека и понять разницу.",
   diff_h="В чём разница", diff=["<b>Израильская сиделка</b> приходит на определённые часы в день, обычно до 8 часов, и уходит домой. Разрешение МВД и регистрация в частном бюро не нужны.",
                               "<b>Иностранная работница</b> живёт в доме и находится с близким круглосуточно. Нужны разрешение МВД и регистрация в частном бюро."],
   tbl_h="Пособие по типу сиделки (с 1.8.2026)", cols=["Уровень", "Часов в неделю – израильская", "Часов в неделю – иностранная", "Деньгами – израильская", "Деньгами – иностранная"],
   cash_h="Когда всё пособие выплачивается деньгами", cash="Только если сиделка работает не менее 12 часов в сутки, 6 дней в неделю, не член семьи и есть письменный договор. Израильскую сиделку на несколько часов в день обычно получают как часы ухода через компанию по уходу; часть часов можно заменить деньгами.",
   law_h="Закон гласит", law_link="Возможность получать пособие деньгами (Битуах Леуми)",
   o2o="ONE2ONE: наша система управления сейчас рассчитана на найм иностранной работницы, живущей в доме. Объяснения на сайте подходят для обоих вариантов.",
   b_il="Израильская сиделка: к собеседованию", b_f="Иностранная работница: к шагу 5, МВД", back="Назад", all="Все десять шагов",
   s5_li="<li><b>Одобрено:</b> выбираете израильскую сиделку или иностранную работницу и продолжаете.</li>", s5_btn="Одобрено: израильская сиделка или иностранная работница?",
   s4c_h="Израильская или иностранная сиделка – сколько часов и сколько денег"),
 "ar": dict(dir="rtl", pre="", step="الخطوة 4 · من سيعتني؟", title="مرافقة إسرائيلية أم عاملة أجنبية تسكن في البيت؟",
   feel="تريدون الأفضل لعزيزكم، وأن تفهموا الفرق.",
   diff_h="ما الفرق", diff=["<b>المرافقة الإسرائيلية</b> تأتي لساعات محددة يومياً، عادة حتى 8 ساعات، ثم تعود إلى بيتها. لا حاجة لتصريح من وزارة الداخلية ولا لتسجيل في مكتب خاص.",
                        "<b>العاملة الأجنبية</b> تسكن في البيت وتكون مع عزيزكم طوال اليوم. يلزم تصريح من وزارة الداخلية وتسجيل في مكتب خاص."],
   tbl_h="المخصّص حسب نوع المرافقة (منذ 1.8.2026)", cols=["المستوى", "ساعات أسبوعياً – إسرائيلية", "ساعات أسبوعياً – أجنبية", "نقداً – إسرائيلية", "نقداً – أجنبية"],
   cash_h="متى يُدفع كامل المخصّص نقداً", cash="فقط عندما تعمل المرافقة 12 ساعة يومياً على الأقل، 6 أيام في الأسبوع، ولا تكون من العائلة، ويوجد عقد مكتوب. المرافقة الإسرائيلية لبضع ساعات يومياً تُعطى عادة كساعات رعاية عبر شركة تمريض، ويمكن استبدال جزء من الساعات بالمال.",
   law_h="القانون ينصّ", law_link="إمكانية الحصول على المخصّص نقداً (التأمين الوطني)",
   o2o="ONE2ONE: نظام الإدارة لدينا ملائم حالياً لتشغيل عاملة أجنبية تسكن في البيت. الشروحات في الموقع ملائمة للطريقتين.",
   b_il="مرافقة إسرائيلية: إلى المقابلة", b_f="عاملة أجنبية: إلى الخطوة 5، وزارة الداخلية", back="رجوع", all="جميع الخطوات العشر",
   s5_li="<li><b>تمت الموافقة:</b> تختارون مرافقة إسرائيلية أو عاملة أجنبية وتتابعون.</li>", s5_btn="تمت الموافقة: مرافقة إسرائيلية أم أجنبية؟",
   s4c_h="مرافقة إسرائيلية أم أجنبية – كم ساعة وكم مالاً"),
}
CARD = 'background:#FFFFFF;border:2px solid #D5DEE8;border-radius:20px;padding:22px 28px'
H = 'font-size:24px;font-weight:700;color:#15294B'
BTN = 'display:inline-block;background:#058B11;color:#fff;text-decoration:none;font-weight:800;font-size:26px;padding:16px 36px;border-radius:16px'
BTN2 = 'display:inline-block;background:#fff;color:#058B11;border:3px solid #058B11;text-decoration:none;font-weight:800;font-size:26px;padding:16px 36px;border-radius:16px'

def table(t):
    th = "".join(f'<th style="border:1px solid #D5DEE8;padding:6px 6px;background:#F2F6FA">{c}</th>' for c in t["cols"])
    rows = ""
    for lv in range(1, 7):
        hi = v(f"care_hours_israeli_level_{lv}", HI[lv]) if lv > 1 else "–"
        hf = v(f"care_hours_level_{lv}", HF[lv]) if lv > 1 else "–"
        rows += (f'<tr><td style="border:1px solid #D5DEE8;padding:6px 6px;text-align:center"><b>{lv}</b></td>'
                 f'<td style="border:1px solid #D5DEE8;padding:6px 6px;text-align:center">{hi}</td>'
                 f'<td style="border:1px solid #D5DEE8;padding:6px 6px;text-align:center">{hf}</td>'
                 f'<td style="border:1px solid #D5DEE8;padding:6px 6px;text-align:center">{v(f"care_cash_israeli_level_{lv}", fmt(I[lv-1]))} ₪</td>'
                 f'<td style="border:1px solid #D5DEE8;padding:6px 6px;text-align:center">{v(f"care_cash_level_{lv}", fmt(F[lv-1]))} ₪</td></tr>')
    return f'<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:clamp(14px,3.4vw,22px)"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'

for lang, t in L.items():
    d = ROOT if lang == "he" else os.path.join(ROOT, lang)
    s5p = os.path.join(d, "Step5.html"); s5 = open(s5p, encoding="utf-8").read()
    # --- new page from the Step5 template ---
    head, rest = s5.split("<body>", 1)
    head = re.sub(r"<title>[^<]*</title>", f"<title>ONE2ONE CARE {t['title']}</title>", head)
    hdr = rest[:rest.index("</header>") + len("</header>")]
    img = re.search(r'<img src="[^"]*images/d36d0c2e[^"]*"[^>]*>', rest).group()
    tail = rest[rest.index("<script>try{"):]
    body = (f'{hdr}\n<div style="padding:28px 64px 0;font-size:20px;font-weight:700;color:#058B11">{t["step"]}</div>\n'
            f'<section style="display:flex;flex-wrap:wrap;gap:40px;padding:12px 64px 32px;align-items:flex-start">\n<div style="flex:1 1 560px;display:flex;flex-direction:column;gap:16px">\n'
            f'<h1 style="margin:0 0 6px;font-size:54px;line-height:1.2;font-weight:800">{t["title"]}</h1>\n'
            f'<div style="background:#E7F5E7;border-radius:20px;padding:22px 28px"><p style="margin:0;font-size:30px">{t["feel"]}</p></div>\n'
            f'<div style="{CARD}"><div style="{H}">{t["diff_h"]}</div><ul style="margin:6px 0 0;padding-inline-start:28px;font-size:28px;display:flex;flex-direction:column;gap:8px">' + "".join(f"<li>{x}</li>" for x in t["diff"]) + '</ul></div>\n'
            f'<div style="{CARD}"><div style="{H}">{t["tbl_h"]}</div>{table(t)}</div>\n'
            f'<div style="{CARD}"><div style="{H}">{t["cash_h"]}</div><p style="margin:6px 0 0;font-size:28px">{t["cash"]}</p></div>\n'
            f'<div style="background:#EEF3FA;border-radius:20px;padding:22px 28px"><div style="{H}">{t["law_h"]}</div><p style="margin:6px 0 0;font-size:24px"><a href="{SRC}" style="color:#15294B">{t["law_link"]}</a></p></div>\n'
            f'<div style="background:#FFF7E0;border-radius:20px;padding:18px 24px;font-size:24px">{t["o2o"]}</div>\n'
            f'</div>\n{img}\n</section>\n'
            f'<div style="padding:0 64px 48px;display:flex;flex-wrap:wrap;gap:16px"><a class="btn" href="Step8.html" style="{BTN}">{t["b_il"]}</a><a class="btn" href="Step6c.html" style="{BTN}">{t["b_f"]}</a><a class="btn" href="Step5.html" style="{BTN2}">{t["back"]}</a></div>\n</div>\n')
    page = head + "<body>\n" + body + tail
    if '/values.js' not in page: page = page.replace("</body>", '<script src="/values.js" defer></script>\n</body>', 1)
    open(os.path.join(d, "Step5il.html"), "w", encoding="utf-8").write(page)
    # --- Step5: fork ---
    if "Step5il.html" not in s5:
        s5 = re.sub(r"<li><b>[^<]*</b>[^<]*</li>", t["s5_li"], s5, count=1)
        s5 = re.sub(r'<a class="btn" href="Step6c.html"([^>]*)>[^<]*</a>', lambda m: f'<a class="btn" href="Step5il.html"{m.group(1)}>{t["s5_btn"]}</a>', s5, count=1)
        open(s5p, "w", encoding="utf-8").write(s5)
    # --- Step4c: comparison table ---
    p4 = os.path.join(d, "Step4c.html"); s4 = open(p4, encoding="utf-8").read()
    if "care_cash_israeli_level_3" not in s4:
        block = f'<div style="{CARD}"><div style="{H}">{t["s4c_h"]}</div>{table(t)}</div>\n'
        i = s4.index("</section>"); j = s4.rfind("</div>", 0, i)  # end of the text column
        s4 = s4[:j] + block + s4[j:]
        open(p4, "w", encoding="utf-8").write(s4)
    print(lang, "ok")
