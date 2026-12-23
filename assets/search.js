/* Site search: loads the index of the page's language (assets/search-<lang>.json, built by src/extras.py) and filters it
   in the browser. Nothing is sent anywhere. Results are built with DOM nodes, never with HTML strings. */
(function () {
  var script = document.currentScript;
  var lang = document.documentElement.lang === "es" ? "es" : "en";
  var form = document.getElementById("sform"), box = document.getElementById("sq");
  var out = document.getElementById("sres"), stat = document.getElementById("sstat");
  if (!form || !box || !out || !stat) return;
  var T = {
    es: { hint: "Escribe al menos dos letras.", none: "Sin resultados para", one: "1 resultado", many: " resultados", g: "Guía", b: "Blog",
          err: "No se ha podido cargar el buscador. Recarga la página.", more: "Se muestran los 40 primeros." },
    en: { hint: "Type at least two letters.", none: "No results for", one: "1 result", many: " results", g: "Guide", b: "Blog",
          err: "The search could not be loaded. Reload the page.", more: "Showing the first 40." }
  }[lang];
  var index = null, timer = null;
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function run() {
    var raw = box.value.trim();
    var terms = norm(raw).split(/\s+/).filter(function (w) { return w.length > 1; });
    out.textContent = "";
    if (!index) return;
    if (!terms.length) { stat.textContent = T.hint; return; }
    var phrase = terms.join(" "), found = [];
    index.forEach(function (x) {
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var w = terms[i], p = 0;
        if (x.t.indexOf(w) >= 0) p += 10;
        if (x.s.indexOf(w) >= 0) p += 4;
        if (x.d.indexOf(w) >= 0) p += 3;
        if (x.h.indexOf(w) >= 0) p += 2;
        if (!p) return;
        score += p;
      }
      if (terms.length > 1 && x.t.indexOf(phrase) >= 0) score += 15;
      found.push([score, x.e]);
    });
    found.sort(function (a, b) { return b[0] - a[0]; });
    stat.textContent = !found.length ? T.none + " «" + raw + "»." :
      (found.length === 1 ? T.one : found.length + T.many) + (found.length > 40 ? ". " + T.more : ".");
    found.slice(0, 40).forEach(function (r) {
      var e = r[1], li = document.createElement("li"), a = document.createElement("a");
      var k = document.createElement("span"), d = document.createElement("p");
      k.className = "label s-kind"; k.textContent = T[e.k] + (e.k === "g" && e.s ? " · " + e.s : "");
      a.href = e.u; a.textContent = e.t;
      d.className = "small muted"; d.textContent = e.d;
      li.appendChild(k); li.appendChild(a); li.appendChild(d); out.appendChild(li);
    });
    try { history.replaceState(null, "", raw ? "?q=" + encodeURIComponent(raw) : location.pathname); } catch (err) {}
  }
  form.addEventListener("submit", function (ev) { ev.preventDefault(); run(); });
  box.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 120); });
  var q0 = new URLSearchParams(location.search).get("q");
  if (q0) box.value = q0.slice(0, 120);
  fetch(new URL("search-" + lang + ".json", script.src)).then(function (r) { return r.json(); }).then(function (rows) {
    index = rows.map(function (e) { return { e: e, t: norm(e.t + " " + e.a), s: norm(e.s), d: norm(e.d), h: norm(e.h) }; });
    stat.textContent = T.hint; run();
  }).catch(function () { stat.textContent = T.err; });
})();
