/* ONE2ONE – "save to your phone" (owner 2026-12-06).
   Phone: a small one-time band "📱 Want ONE2ONE on your home screen? Add" (Android: real install prompt; iPhone: short how-to).
   Computer: window.O2O_INSTALL.open() shows a QR code to scan and a WhatsApp "send to my phone" link.
   Include with <script src="/pwa/install.js" data-banner="1" defer></script> (data-banner="0": no band, button only). */
/* Microsoft Clarity on the public website (owner 8.12.2026) */
(function(){try{var s=document.createElement("script");s.src="/pwa/clarity.js";s.async=true;(document.head||document.documentElement).appendChild(s);}catch(e){}})();
(function () {
  if (window.O2O_INSTALL) return;
  var me = document.currentScript, BANNER = !me || me.getAttribute("data-banner") !== "0";
  var QR_BASE = (me && me.getAttribute("data-qr")) || "/_api/qr";
  var KEY = "o2o_install_band_closed";
  var ua = navigator.userAgent || "";
  var isIOS = /iPhone|iPad|iPod/i.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var isMobile = isIOS || /Android|Mobi/i.test(ua);
  var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true;
  var lang = (new URLSearchParams(location.search).get("lang") || document.documentElement.lang || "he").slice(0, 2);
  var T = {
    he: { band: "📱 רוצים את ONE2ONE במסך הבית של הטלפון?", add: "הוספה", close: "סגירה", title: "📱 ONE2ONE בטלפון",
      android: "לחצו \"הוספה למסך הבית\" – ו-ONE2ONE יופיע בטלפון כמו אפליקציה.", installBtn: "הוספה למסך הבית",
      androidManual: "בתפריט של הדפדפן (⋮ למעלה) בחרו \"הוספה למסך הבית\" או \"התקנת אפליקציה\".",
      ios: "באייפון זה עובד רק בדפדפן <b>Safari</b> (או בכרום) – לא מתוך אפליקציית גוגל, וואטסאפ או המייל. פתחו את <b>Safari</b> 🧭, הקלידו את הכתובת, ואז לחצו על <b>⬆️ שיתוף</b> (בגרסאות חדשות: <b>⋯</b> ← <b>שתף</b>) ← <b>\"הוספה למסך הבית\"</b> ← <b>\"הוסף\"</b>.",
      desk: "סרקו את הקוד במצלמה של הטלפון – והאתר ייפתח בטלפון. שם אפשר לשמור אותו במסך הבית.", wa: "שליחת הקישור אליי בוואטסאפ", done: "כבר מותקן בטלפון ✓" },
    en: { band: "📱 Want ONE2ONE on your phone's home screen?", add: "Add", close: "Close", title: "📱 ONE2ONE on your phone",
      android: "Tap \"Add to home screen\" – ONE2ONE will appear on your phone like an app.", installBtn: "Add to home screen",
      androidManual: "In the browser menu (⋮ at the top) choose \"Add to home screen\" or \"Install app\".",
      ios: "On iPhone this works only in <b>Safari</b> (or Chrome) – not inside the Google app, WhatsApp or e-mail. Open <b>Safari</b> 🧭, type the address, then tap <b>⬆️ Share</b> (on newer iPhones: <b>⋯</b> → <b>Share</b>) → <b>\"Add to Home Screen\"</b> → <b>\"Add\"</b>.",
      desk: "Scan the code with your phone camera – the site opens on your phone, where you can save it to the home screen.", wa: "Send me the link on WhatsApp", done: "Already installed ✓" },
    ru: { band: "📱 Добавить ONE2ONE на главный экран телефона?", add: "Добавить", close: "Закрыть", title: "📱 ONE2ONE в телефоне",
      android: "Нажмите «Добавить на главный экран» – ONE2ONE появится в телефоне как приложение.", installBtn: "Добавить на главный экран",
      androidManual: "В меню браузера (⋮ вверху) выберите «Добавить на главный экран» или «Установить приложение».",
      ios: "На iPhone это работает только в <b>Safari</b> (или Chrome) – не в приложении Google, WhatsApp или почте. Откройте <b>Safari</b> 🧭, введите адрес, нажмите <b>⬆️ Поделиться</b> (в новых версиях: <b>⋯</b> → <b>Поделиться</b>) → <b>«На экран „Домой“»</b> → <b>«Добавить»</b>.",
      desk: "Отсканируйте код камерой телефона – сайт откроется в телефоне, и там его можно сохранить на главный экран.", wa: "Отправить ссылку себе в WhatsApp", done: "Уже установлено ✓" },
    ar: { band: "📱 هل تريدون ONE2ONE على الشاشة الرئيسية للهاتف؟", add: "إضافة", close: "إغلاق", title: "📱 ONE2ONE في الهاتف",
      android: "اضغطوا \"إضافة إلى الشاشة الرئيسية\" – وسيظهر ONE2ONE في الهاتف كتطبيق.", installBtn: "إضافة إلى الشاشة الرئيسية",
      androidManual: "من قائمة المتصفح (⋮ في الأعلى) اختاروا \"إضافة إلى الشاشة الرئيسية\" أو \"تثبيت التطبيق\".",
      ios: "في الآيفون يعمل ذلك فقط في متصفح <b>Safari</b> (أو Chrome) – وليس من داخل تطبيق Google أو واتساب أو البريد. افتحوا <b>Safari</b> 🧭، اكتبوا العنوان، ثم اضغطوا <b>⬆️ مشاركة</b> (في الإصدارات الجديدة: <b>⋯</b> ← <b>مشاركة</b>) ← <b>\"إضافة إلى الشاشة الرئيسية\"</b> ← <b>\"إضافة\"</b>.",
      desk: "امسحوا الرمز بكاميرا الهاتف – سيفتح الموقع في الهاتف، وهناك يمكن حفظه على الشاشة الرئيسية.", wa: "أرسلوا لي الرابط عبر واتساب", done: "مثبّت بالفعل ✓" }
  };
  var t = T[lang] || T.en, rtl = lang === "he" || lang === "ar";
  var deferred = null;
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); deferred = e; });

  function css() {
    if (document.getElementById("o2o-inst-css")) return;
    var s = document.createElement("style"); s.id = "o2o-inst-css";
    s.textContent = ".o2o-band{position:fixed;left:8px;right:8px;bottom:8px;z-index:9998;background:#1e3a5f;color:#fff;border-radius:14px;padding:10px 12px;display:flex;gap:10px;align-items:center;box-shadow:0 6px 20px rgba(0,0,0,.25);font:16px/1.35 system-ui,sans-serif}" +
      ".o2o-band b{flex:1}.o2o-band button{font:inherit;border:0;border-radius:10px;padding:8px 14px;cursor:pointer}.o2o-band .a{background:#e85d4f;color:#fff;font-weight:700}.o2o-band .x{background:transparent;color:#fff;font-size:20px;padding:4px 8px}" +
      ".o2o-dlg{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center;padding:16px}" +
      ".o2o-box{background:#fff;color:#1d2939;border-radius:18px;max-width:420px;width:100%;padding:20px 22px;font:17px/1.5 system-ui,sans-serif;box-shadow:0 12px 40px rgba(0,0,0,.3);text-align:center}" +
      ".o2o-box h3{margin:0 0 10px;font-size:21px}.o2o-box img{width:220px;height:220px;margin:6px auto;display:block}.o2o-box .btn{display:inline-block;margin:8px 4px 0;border:0;border-radius:12px;padding:10px 16px;font:inherit;font-weight:700;cursor:pointer;text-decoration:none}" +
      ".o2o-box .p{background:#1e3a5f;color:#fff}.o2o-box .w{background:#25d366;color:#fff}.o2o-box .c{background:#eef1f5;color:#1d2939}";
    document.head.appendChild(s);
  }
  function link() { var u = new URL(location.href); u.hash = ""; ["token", "t", "code"].forEach(function (k) { u.searchParams.delete(k); }); return u.toString(); }
  function open() {
    css(); closeBand();
    var d = document.createElement("div"); d.className = "o2o-dlg"; d.dir = rtl ? "rtl" : "ltr";
    var body;
    if (standalone) body = "<p>" + t.done + "</p>";
    else if (isIOS) body = "<p>" + t.ios + "</p>";
    else if (isMobile) body = deferred ? "<p>" + t.android + "</p><button class='btn p' data-i>" + t.installBtn + "</button>" : "<p>" + t.androidManual + "</p>";
    else body = "<p>" + t.desk + "</p><img alt='QR' src='" + QR_BASE + "?u=" + encodeURIComponent(link()) + "'><a class='btn w' target='_blank' rel='noopener' href='https://wa.me/?text=" + encodeURIComponent("ONE2ONE CARE: " + link()) + "'>" + t.wa + "</a>";
    d.innerHTML = "<div class='o2o-box' role='dialog' aria-modal='true'><h3>" + t.title + "</h3>" + body + "<div><button class='btn c' data-c>" + t.close + "</button></div></div>";
    d.addEventListener("click", function (e) {
      if (e.target === d || e.target.hasAttribute("data-c")) d.remove();
      if (e.target.hasAttribute("data-i") && deferred) { deferred.prompt(); deferred.userChoice.finally(function () { deferred = null; d.remove(); }); }
    });
    document.body.appendChild(d);
  }
  function closeBand() { var b = document.querySelector(".o2o-band"); if (b) b.remove(); }
  function band() {
    if (!BANNER || !isMobile || standalone) return;
    if (/^\/(login|register|payslip-review)/.test(location.pathname)) return; // not before sign-in, not on the payslip signing page
    try { if (localStorage.getItem(KEY)) return; } catch (e) {}
    css();
    var b = document.createElement("div"); b.className = "o2o-band"; b.dir = rtl ? "rtl" : "ltr";
    b.innerHTML = "<b>" + t.band + "</b><button class='a'>" + t.add + "</button><button class='x' aria-label='" + t.close + "'>✕</button>";
    b.querySelector(".a").onclick = function () { try { localStorage.setItem(KEY, "1"); } catch (e) {} open(); };
    b.querySelector(".x").onclick = function () { try { localStorage.setItem(KEY, "1"); } catch (e) {} closeBand(); };
    document.body.appendChild(b);
  }
  window.O2O_INSTALL = { open: open, isMobile: isMobile, standalone: standalone };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { setTimeout(band, 1500); }); else setTimeout(band, 1500);
})();

/* Page visits for the owner's usage report (7.12.2026): one anonymous count per page view – no cookies, no IP, no personal data.
   "First visit today" is a date kept in this browser only, so the report can show how many different visitors came each day. */
(function () {
  try {
    if (window.__o2oHit) return; window.__o2oHit = 1;
    if (/bot|crawl|spider|preview/i.test(navigator.userAgent || "")) return;
    var day = new Date().toISOString().slice(0, 10), first = 0;
    try { if (localStorage.getItem("o2o_seen_day") !== day) { localStorage.setItem("o2o_seen_day", day); first = 1; } } catch (e) {}
    var body = JSON.stringify({ p: location.pathname.slice(0, 120), v: first });
    var url = "https://app.one2onecaregiver.com/_api/hit";
    if (navigator.sendBeacon) navigator.sendBeacon(url, new Blob([body], { type: "text/plain" }));
    else fetch(url, { method: "POST", body: body, mode: "no-cors", keepalive: true });
  } catch (e) {}
})();
