/* ONE2ONE – live values. Numbers marked <span data-v="key"> are replaced with the current value
   from the admin values table (app.one2onecaregiver.com/_api/public-values).
   data-v may add keys: "a+b". If the request fails, the number already written in the page stays. */
(function () {
  var L = (document.documentElement.lang || "he").slice(0, 2);
  var loc = { he: "he-IL", en: "en-US", ru: "ru-RU", ar: "en-US", ro: "ro-RO", hi: "en-IN" }[L] || "en-US";
  if (!document.querySelector("[data-v]")) return;
  fetch("https://app.one2onecaregiver.com/_api/public-values").then(function (r) { return r.json(); }).then(function (j) {
    var V = (j && j.values) || {};
    document.querySelectorAll("[data-v]").forEach(function (el) {
      var keys = el.getAttribute("data-v").split("+"), sum = 0, d = 0;
      for (var i = 0; i < keys.length; i++) { var x = V[keys[i]]; if (!x) return; sum += x.v; d = Math.max(d, x.d || 0); }
      el.textContent = sum.toLocaleString(loc, { minimumFractionDigits: d, maximumFractionDigits: d });
    });
  }).catch(function () {});
})();
