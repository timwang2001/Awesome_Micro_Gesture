"use strict";

const controls = document.querySelector(".library-controls");
const search = document.querySelector("#resource-search");
const year = document.querySelector("#resource-year");
const filters = [...document.querySelectorAll("[data-filter]")];
const count = document.querySelector("#result-count");
const empty = document.querySelector("#resource-empty");
const more = document.querySelector("#more-resources");
const resources = [...document.querySelectorAll(".resource-card")].map((card) => ({
  card,
  category: card.dataset.category,
  year: card.dataset.year,
  keywords: card.textContent.toLowerCase().replace(/\s+/g, " "),
}));
const batchSize = 8;
let category = "all";
let limit = batchSize;

function renderResources() {
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const matches = [];
  for (const resource of resources) {
    const matchesCategory = category === "all" || resource.category === category;
    const matchesYear = !year.value || resource.year === year.value;
    const matchesSearch = terms.every((term) => resource.keywords.includes(term));
    if (matchesCategory && matchesYear && matchesSearch) {
      matches.push(resource.card);
      resource.card.hidden = matches.length > limit;
    } else {
      resource.card.hidden = true;
    }
  }
  count.textContent = matches.length === 1 ? "1 resource" : matches.length + " resources";
  empty.hidden = matches.length !== 0;
  more.hidden = matches.length <= limit;
  return matches;
}

function applyFilters() {
  limit = batchSize;
  renderResources();
}

function chooseCategory(value) {
  category = value;
  for (const button of filters) {
    button.setAttribute("aria-pressed", String(button.dataset.filter === value));
  }
  applyFilters();
}

controls.hidden = false;
for (const button of filters) {
  button.addEventListener("click", () => chooseCategory(button.dataset.filter));
}
for (const shortcut of document.querySelectorAll("[data-category-link]")) {
  shortcut.addEventListener("click", () => chooseCategory(shortcut.dataset.categoryLink));
}
search.addEventListener("input", applyFilters);
year.addEventListener("change", applyFilters);
document.querySelector("#clear-filters").addEventListener("click", () => {
  search.value = "";
  year.value = "";
  chooseCategory("all");
  search.focus();
});
more.addEventListener("click", () => {
  const firstNew = limit;
  limit += batchSize;
  const matches = renderResources();
  matches[firstNew]?.querySelector(".resource-title")?.focus();
});
renderResources();

const copy = document.querySelector("#copy-citation");
const bibtex = document.querySelector("#bibtex");
const feedback = document.querySelector("#citation-state");
copy.hidden = false;
copy.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(bibtex.textContent);
    copy.textContent = "Copied";
    feedback.textContent = "BibTeX copied.";
  } catch {
    const range = document.createRange();
    range.selectNodeContents(bibtex);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    copy.textContent = "BibTeX selected";
    feedback.textContent = "Use your device's copy command to copy the selected citation.";
  }
});
