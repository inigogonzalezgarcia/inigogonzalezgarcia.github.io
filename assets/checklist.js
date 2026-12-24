/* Printable checklists: the print and clear buttons and the count of ticked boxes. Nothing is stored or sent; the page works without it. */
(function () {
  var bar = document.getElementById("kbar"), stat = document.getElementById("kstat");
  if (!bar || !stat) return;
  var es = document.documentElement.lang === "es", boxes = [].slice.call(document.querySelectorAll(".k-list input[type=checkbox]"));
  function count() {
    var n = boxes.filter(function (b) { return b.checked; }).length;
    stat.textContent = n + (es ? " de " : " of ") + boxes.length;
  }
  bar.hidden = false;
  document.addEventListener("change", count);
  document.getElementById("kprint").addEventListener("click", function () { window.print(); });
  document.getElementById("kclear").addEventListener("click", function () { boxes.forEach(function (b) { b.checked = false; }); count(); });
  count();
})();
