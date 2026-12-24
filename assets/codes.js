/* Error code lookup: filters the tables of error-codes.html in the browser. Nothing is sent anywhere. The page works without it. */
(function () {
  var es = document.documentElement.lang === "es", form = document.getElementById("cform"), box = document.getElementById("cq"), stat = document.getElementById("cstat");
  if (!form || !box || !stat) return;
  var groups = [].slice.call(document.querySelectorAll(".c-group")), nav = document.querySelector(".c-nav");
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").trim(); }
  var rows = [].slice.call(document.querySelectorAll(".c-table tbody tr")).map(function (tr) {
    return { tr: tr, codes: tr.getAttribute("data-c").split(/\s+/), text: norm(tr.getAttribute("data-c") + " " + tr.textContent) };
  });
  /* -2147023293 and 2147944003 are 0x80070643 written in decimal */
  function forms(t) {
    var out = [t.replace(/^((event|evento|error|codigo|code|id)[\s:#]+(de |del )?)+/, "")], n = Number(out[0]);
    if (/^-?\d{9,10}$/.test(out[0]) && n >= -2147483648 && n <= 4294967295) out.push("0x" + (n >>> 0).toString(16).padStart(8, "0"));
    if (/^[0-9a-f]{8}$/.test(out[0]) && /[a-f]|^8/.test(out[0])) out.push("0x" + out[0]);
    return out;
  }
  function run() {
    var raw = norm(box.value), f = forms(raw), found = 0;
    var exact = rows.filter(function (r) { return f.some(function (x) { return r.codes.indexOf(x) > -1; }); });
    var words = raw.split(/\s+/).filter(Boolean);
    rows.forEach(function (r) {
      var on = !raw || (exact.length ? exact.indexOf(r) > -1 : words.every(function (w) { return r.text.indexOf(w) > -1; }));
      r.tr.hidden = !on; if (on) found++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector("tbody tr:not([hidden])"); });
    nav.hidden = !!raw; stat.hidden = !raw;
    stat.textContent = !raw ? "" : found === 0 ? (es ? "Ese código no está todavía en la lista." : "That code is not on the list yet.")
      : found === 1 ? (es ? "1 resultado" : "1 result") : found + (es ? " resultados" : " results");
  }
  form.hidden = false;
  form.addEventListener("submit", function (e) { e.preventDefault(); run(); });
  box.addEventListener("input", run);
  var q = new URLSearchParams(location.search).get("q");
  if (q) { box.value = q.slice(0, 60); run(); }
})();
