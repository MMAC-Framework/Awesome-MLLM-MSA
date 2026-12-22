(() => {
  "use strict";
  const input = document.querySelector("#paper-search");
  const category = document.querySelector("#category-filter");
  const year = document.querySelector("#year-filter");
  const results = document.querySelector("#results");
  const count = document.querySelector("#result-count");
  const empty = document.querySelector("#empty-state");
  if (!input || !results) return;

  const indexUrl = document.body.dataset.indexUrl;
  let records = [];
  let loaded = false;

  const escapeHtml = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[char]));

  const render = () => {
    if (!loaded) return;
    const query = input.value.trim().toLowerCase();
    const selectedCategory = category.value;
    const selectedYear = year.value;
    const terms = query.split(/\s+/).filter(Boolean);
    const filtered = records.filter((record) => {
      if (selectedCategory && record.category !== selectedCategory) return false;
      if (selectedYear && String(record.year) !== selectedYear) return false;
      const haystack = [record.title, record.authors, record.venue, record.summary, record.keywords].join(" ").toLowerCase();
      return terms.every((term) => haystack.includes(term));
    });
    count.textContent = `${filtered.length} result${filtered.length === 1 ? "" : "s"}`;
    empty.hidden = filtered.length !== 0;
    results.innerHTML = filtered.slice(0, 80).map((record) => `
      <article class="result-card">
        <p class="kicker">${escapeHtml(record.category)} · ${escapeHtml(record.year)} · ${escapeHtml(record.venue)}</p>
        <h2><a href="${escapeHtml(record.url)}">${escapeHtml(record.title)}</a></h2>
        <p>${escapeHtml(record.authors)}</p>
        <p>${escapeHtml(record.summary)}</p>
      </article>`).join("");
    if (filtered.length > 80) {
      results.insertAdjacentHTML("beforeend", `<p class="notice">Showing the first 80 results. Add a title, author, venue, or category term to narrow the search.</p>`);
    }
  };

  fetch(indexUrl, { credentials: "same-origin" })
    .then((response) => {
      if (!response.ok) throw new Error(`Search index returned ${response.status}`);
      return response.json();
    })
    .then((data) => {
      records = data;
      loaded = true;
      const requested = new URLSearchParams(location.search).get("q");
      if (requested) input.value = requested;
      render();
    })
    .catch(() => {
      count.textContent = "Search is temporarily unavailable";
      empty.hidden = false;
      empty.textContent = "The static search index could not be loaded. Browse the full paper index instead.";
    });

  input.addEventListener("input", render);
  category.addEventListener("change", render);
  year.addEventListener("change", render);
})();
