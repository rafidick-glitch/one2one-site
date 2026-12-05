/* ONE2ONE – live values. Numbers marked <span data-v="..."> are replaced with the current value
   from the admin values table (app.one2onecaregiver.com/_api/public-values).
   data-v is a key, or a small formula of keys and numbers: "a+b", "a/b*100", "6500*a/b".
   data-d = decimals to show (optional). If a value is missing or the request fails, the printed number stays. */
(function () {
  var L = (document.documentElement.lang || "he").slice(0, 2);
  var loc = { he: "he-IL", en: "en-US", ru: "ru-RU", ar: "en-US", ro: "ro-RO", hi: "en-IN" }[L] || "en-US";
  if (!document.querySelector("[data-v]")) return;
  fetch("https://app.one2onecaregiver.com/_api/public-values").then(function (r) { return r.json(); }).then(function (j) {
    var V = (j && j.values) || {};
    document.querySelectorAll("[data-v]").forEach(function (el) {
      var expr = el.getAttribute("data-v"), d = 0, ok = true;
      var num = expr.replace(/[a-z_][a-z0-9_]*/g, function (k) { var x = V[k]; if (!x) { ok = false; return "0"; } d = Math.max(d, x.d || 0); return "(" + x.v + ")"; });
      if (!ok || !/^[\d.+\-*/() ]+$/.test(num)) return;
      var v; try { v = Function("return (" + num + ")")(); } catch (e) { return; }
      if (typeof v !== "number" || !isFinite(v)) return;
      if (el.hasAttribute("data-d")) d = +el.getAttribute("data-d");
      el.textContent = v.toLocaleString(loc, { minimumFractionDigits: d, maximumFractionDigits: d });
    });
  }).catch(function () {});
})();
