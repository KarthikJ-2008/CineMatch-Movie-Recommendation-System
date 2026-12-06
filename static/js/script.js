const form = document.getElementById("search-form");
const input = document.getElementById("movie-input");
const statusBox = document.getElementById("status");
const results = document.getElementById("results");
const suggestionsBox = document.getElementById("suggestions");
const button = document.getElementById("search-button");

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#039;"
  })[c]);
}
function posterMarkup(movie, cls="poster") {
  if (movie.poster) return `<div class="${cls}"><img src="${escapeHtml(movie.poster)}" alt="${escapeHtml(movie.title)} poster" loading="lazy"></div>`;
  return `<div class="${cls}"><div class="poster-placeholder">C</div></div>`;
}
function cardMarkup(movie) {
  const genre = (movie.genres || []).slice(0,2).join(" · ");
  return `<article class="movie-card">
    ${posterMarkup(movie)}
    <h3>${escapeHtml(movie.title)}</h3>
    <p>${escapeHtml(movie.overview || "No description available.")}</p>
    ${genre ? `<span class="genre">${escapeHtml(genre)}</span>` : ""}
  </article>`;
}
function showSuggestions(items) {
  if (!items || !items.length) { suggestionsBox.classList.add("hidden"); return; }
  suggestionsBox.innerHTML = `<h3>Did you mean one of these?</h3>` + items.map(item =>
    `<button class="suggestion" data-title="${escapeHtml(item.title)}"><span>${escapeHtml(item.title)}</span><span>${item.score}% match</span></button>`
  ).join("");
  suggestionsBox.classList.remove("hidden");
  suggestionsBox.querySelectorAll("button").forEach(btn => btn.addEventListener("click", () => {
    input.value = btn.dataset.title;
    form.requestSubmit();
  }));
}
form.addEventListener("submit", async event => {
  event.preventDefault();
  const movie = input.value.trim();
  if (!movie) { statusBox.textContent = "Please enter a movie title."; return; }
  statusBox.textContent = "Finding movies you'll love…";
  button.disabled = true;
  button.textContent = "Searching…";
  results.classList.add("hidden");
  suggestionsBox.classList.add("hidden");
  try {
    const response = await fetch("/api/recommend", {
      method: "POST", headers: {"Content-Type":"application/json"},
      body: JSON.stringify({movie})
    });
    const data = await response.json();
    if (!response.ok) {
      statusBox.textContent = data.error || "No matching movie found.";
      showSuggestions(data.suggestions);
      return;
    }
    statusBox.textContent = data.match_score < 100
      ? `We matched your search to “${data.searched}”.`
      : `Showing recommendations for “${data.searched}”.`;
    const m = data.movie;
    document.getElementById("searched-panel").innerHTML = `
      ${posterMarkup(m, "searched-poster")}
      <div class="searched-info"><small>YOUR SELECTED MOVIE</small>
      <h3>${escapeHtml(m.title)}</h3><p>${escapeHtml(m.overview)}</p></div>`;
    document.getElementById("recommendations").innerHTML = data.recommendations.map(cardMarkup).join("");
    results.classList.remove("hidden");
    results.scrollIntoView({behavior:"smooth", block:"start"});
  } catch (error) {
    statusBox.textContent = "Something went wrong. Please try again.";
  } finally {
    button.disabled = false;
    button.innerHTML = 'Discover <span>→</span>';
  }
});
