// news posts: group runs of photos into a grid, and open photos large on click
(function () {
  function init() {
    if (!document.body.classList.contains("layout-post")) return;

    document.querySelectorAll("main > section").forEach(function (section, index) {
      if (index === 0) return; // the title banner
      var run = [];
      var flush = function () {
        if (run.length >= 2) {
          var gallery = document.createElement("div");
          gallery.className = "post-gallery";
          gallery.dataset.count = run.length;
          run[0].parentNode.insertBefore(gallery, run[0]);
          run.forEach(function (fig) { gallery.appendChild(fig); });
        }
        run = [];
      };
      Array.prototype.slice.call(section.children).forEach(function (el) {
        var hidden = getComputedStyle(el).display === "none";
        if (el.matches(".figure") && !el.querySelector(".figure-caption") && !el.querySelector("video")) {
          run.push(el);
        } else if (!hidden) {
          flush();
        }
      });
      flush();
    });

    document.addEventListener("click", function (event) {
      var img = event.target.closest(".layout-post .figure img");
      if (!img || img.closest("a[href]")) return;
      var box = document.createElement("div");
      box.className = "post-lightbox";
      var big = document.createElement("img");
      big.src = img.currentSrc || img.src;
      big.alt = img.alt || "";
      box.appendChild(big);
      box.addEventListener("click", function () { box.remove(); });
      document.addEventListener("keydown", function esc(e) {
        if (e.key === "Escape") { box.remove(); document.removeEventListener("keydown", esc); }
      });
      document.body.appendChild(box);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
