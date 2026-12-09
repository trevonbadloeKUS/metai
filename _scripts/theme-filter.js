// publications: filter papers by research theme (?theme=id), alongside the search box
(function () {
  function init() {
    var group = document.querySelector(".theme-filter");
    if (!group) return;
    var buttons = group.querySelectorAll("[data-theme-filter]");

    // hide year headings and year-jump links whose papers are all hidden
    function tidyYears() {
      var total = 0;
      document.querySelectorAll("h3[id]").forEach(function (h) {
        var any = false;
        var count = 0;
        var el = h.nextElementSibling;
        while (el && el.tagName !== "H3") {
          var boxes = el.classList.contains("citation-container") ? [el] : el.querySelectorAll(".citation-container");
          [].forEach.call(boxes, function (c) {
            var inner = c.querySelector(".citation");
            if (!c.classList.contains("theme-hidden") && (!inner || inner.style.display !== "none")) {
              any = true;
              count++;
            }
          });
          el = el.nextElementSibling;
        }
        h.classList.toggle("theme-hidden", !any);
        var jump = document.querySelector('.year-jump a[href="#' + h.id + '"]');
        if (jump) {
          jump.classList.toggle("theme-hidden", !any);
          var n = jump.querySelector("span");
          if (n) n.textContent = count;
        }
        total += count;
      });
      var label = document.querySelector(".year-jump-label");
      if (label) label.textContent = total + (total === 1 ? " publication" : " publications") + " · jump to";
    }

    function apply(theme, push) {
      buttons.forEach(function (b) {
        b.setAttribute("aria-pressed", b.dataset.themeFilter === theme ? "true" : "false");
      });
      document.querySelectorAll(".citation-container[data-themes]").forEach(function (c) {
        var list = (c.dataset.themes || "").split(" ");
        c.classList.toggle("theme-hidden", !!theme && list.indexOf(theme) === -1);
      });
      tidyYears();
      if (push) {
        var url = new URL(window.location);
        if (theme) url.searchParams.set("theme", theme);
        else url.searchParams.delete("theme");
        window.history.replaceState(null, "", url);
      }
    }

    buttons.forEach(function (b) {
      b.addEventListener("click", function () {
        apply(b.dataset.themeFilter, true);
      });
    });

    // the search box hides papers too: re-check the year headings after it runs
    document.querySelectorAll(".search-box input").forEach(function (input) {
      input.addEventListener("input", function () {
        setTimeout(tidyYears, 0);
      });
    });

    var start = new URLSearchParams(window.location.search).get("theme") || "";
    var known = [].some.call(buttons, function (b) {
      return b.dataset.themeFilter === start;
    });
    apply(known ? start : "", false);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
