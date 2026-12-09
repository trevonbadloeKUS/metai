// copy the short citation line on the Publications page
document.addEventListener("click", function (event) {
  var button = event.target.closest(".citation-copy");
  if (!button) return;
  var text = button.dataset.copy || "";
  var done = function () {
    button.classList.add("copied");
    var icon = button.querySelector("i");
    if (icon) icon.className = "fa-solid fa-check";
    setTimeout(function () {
      button.classList.remove("copied");
      if (icon) icon.className = "fa-regular fa-copy";
    }, 1400);
  };
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(text).then(done);
  } else {
    var area = document.createElement("textarea");
    area.value = text;
    document.body.appendChild(area);
    area.select();
    try { document.execCommand("copy"); done(); } catch (e) {}
    area.remove();
  }
});
