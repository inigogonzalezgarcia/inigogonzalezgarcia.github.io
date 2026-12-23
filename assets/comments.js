/* Comments (giscus on GitHub Discussions). Nothing is requested from giscus.app or GitHub until the visitor presses the
   button, so reading a page sets no third-party connection. One thread per post or guide, shared by both languages. */
(function () {
  var box = document.getElementById("comments");
  if (!box) return;
  var btn = box.querySelector("[data-load-comments]");
  if (!btn) return;
  btn.addEventListener("click", function () {
    var s = document.createElement("script"), d = box.dataset;
    s.src = "https://giscus.app/client.js";
    s.async = true; s.crossOrigin = "anonymous";
    var a = { repo: d.repo, "repo-id": d.repoId, category: d.category, "category-id": d.categoryId, mapping: "specific", term: d.term,
              strict: "1", "reactions-enabled": "1", "emit-metadata": "0", "input-position": "top", theme: "light",
              lang: document.documentElement.lang === "es" ? "es" : "en", loading: "lazy" };
    Object.keys(a).forEach(function (k) { s.setAttribute("data-" + k, a[k]); });
    btn.remove();
    box.appendChild(s);
  });
})();
