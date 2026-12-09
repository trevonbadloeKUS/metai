/*
  Branded placeholder for images that fail to load (e.g. a journal's figure link).
  Publications get a card with the journal name and year; anything else gets
  the generic images/fallback.svg.
*/
{
  const esc = (s) =>
    String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  // split a journal name into lines of roughly `max` characters
  const wrap = (text, max) => {
    const lines = [];
    let line = "";
    for (const word of String(text).split(/\s+/)) {
      if (line && (line + " " + word).length > max) {
        lines.push(line);
        line = word;
      } else {
        line = line ? line + " " + word : word;
      }
    }
    if (line) lines.push(line);
    return lines;
  };

  // the five spectral strands of the MetAI logo, as a gentle wave
  const strands = () => {
    const colors = ["#D2444B", "#E2A447", "#56A897", "#45639E", "#7E5AA6"];
    return colors
      .map((c, i) => {
        const y = 640 + i * 11;
        return `<path d="M -20 ${y} C 150 ${y - 70}, 330 ${y - 70}, 500 ${y} S 850 ${y + 70}, 1020 ${y}" stroke="${c}" stroke-width="5" fill="none" opacity="0.8"/>`;
      })
      .join("");
  };

  const card = (label, year) => {
    const lines = wrap(label, 20).slice(0, 4);
    const size = lines.length <= 2 ? 76 : lines.length === 3 ? 64 : 54;
    const top = 330 - ((lines.length - 1) * size * 1.15) / 2;
    const text = lines
      .map((l, i) => `<text x="80" y="${top + i * size * 1.15}" font-size="${size}" font-weight="700" fill="#ffffff">${esc(l)}</text>`)
      .join("");
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 750" font-family="Inter, Helvetica Neue, Arial, sans-serif">
      <defs>
        <radialGradient id="g1" cx="0.15" cy="0" r="0.9"><stop offset="0" stop-color="#8c001a" stop-opacity="0.85"/><stop offset="1" stop-color="#8c001a" stop-opacity="0"/></radialGradient>
        <pattern id="p" width="26" height="26" patternUnits="userSpaceOnUse"><rect x="9" y="9" width="8" height="8" rx="2" fill="#ffffff" fill-opacity="0.12"/></pattern>
      </defs>
      <rect width="1000" height="750" fill="#12151c"/>
      <rect width="1000" height="750" fill="url(#g1)"/>
      <rect width="1000" height="750" fill="url(#p)"/>
      ${year ? `<text x="80" y="140" font-size="40" font-weight="500" fill="#ffffff" fill-opacity="0.75" letter-spacing="4">${esc(year)}</text>` : ""}
      ${text}
      ${strands()}
    </svg>`;
  };

  window.metaiFallback = (img) => {
    img.onerror = null;
    const label = (img.dataset.fallbackLabel || "").replace(/&amp;/g, "&").trim();
    if (label) {
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(card(label, img.dataset.fallbackYear || ""));
    } else if (img.dataset.fallback) {
      img.src = img.dataset.fallback;
    }
  };
}
