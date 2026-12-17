// blog landing page: section filter buttons on the timeline, and glossary search
(function () {
  function init() {
    // filter buttons (only on the blog timeline); ?section=... opens with one selected
    var chips = document.querySelectorAll(".blog-chip");
    var items = document.querySelectorAll(".blog-tl-item");
    var months = document.querySelectorAll(".blog-tl-month");
    var empty = document.querySelector(".blog-feed .blog-empty");
    function applyFilter(filter, push) {
      var shown = 0;
      chips.forEach(function (c) {
        var on = c.dataset.filter === filter;
        c.classList.toggle("active", on);
        c.setAttribute("aria-pressed", on ? "true" : "false");
      });
      items.forEach(function (item) {
        var match = filter === "all" || item.dataset.section === filter;
        item.hidden = !match;
        if (match) shown++;
      });
      months.forEach(function (m) {
        m.hidden = !m.querySelector(".blog-tl-item:not([hidden])");
      });
      if (empty) empty.hidden = shown > 0;
      if (push) {
        var url = new URL(window.location);
        if (filter === "all") url.searchParams.delete("section");
        else url.searchParams.set("section", filter);
        window.history.replaceState(null, "", url);
      }
    }
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () { applyFilter(chip.dataset.filter, true); });
    });
    var startSection = new URLSearchParams(window.location.search).get("section");
    if (startSection && document.querySelector('.blog-chip[data-filter="' + startSection + '"]')) applyFilter(startSection, false);

    // glossary search
    var input = document.getElementById("blog-glossary-search");
    var data = document.getElementById("blog-glossary-data");
    var list = document.querySelector(".blog-glossary-results");
    if (!input || !data || !list) return;
    var terms = [];
    try { terms = JSON.parse(data.textContent); } catch (e) {}
    var seen = {};
    terms = terms.filter(function (t) {
      var key = (t.en || "").toLowerCase();
      if (seen[key]) return false;
      seen[key] = true;
      return true;
    });
    var ko = function () { return document.documentElement.dataset.lang === "ko"; };
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      list.innerHTML = "";
      if (!q) return;
      var hits = terms.filter(function (t) {
        return [t.en, t.kr, t.plain].join(" ").toLowerCase().indexOf(q) !== -1;
      }).slice(0, 6);
      if (!hits.length) {
        var none = document.createElement("li");
        none.textContent = ko() ? "아직 이 용어는 없습니다." : "No term found yet.";
        list.appendChild(none);
        return;
      }
      hits.forEach(function (t) {
        var li = document.createElement("li");
        var head = document.createElement("strong");
        head.textContent = t.en + " · " + t.kr;
        var body = document.createElement("div");
        body.textContent = t.plain;
        var link = document.createElement("a");
        link.href = t.url;
        link.textContent = (ko() ? "글에서 보기: " : "From: ") + t.post;
        li.appendChild(head);
        li.appendChild(body);
        li.appendChild(link);
        list.appendChild(li);
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
