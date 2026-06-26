/* ── DOM refs ─────────────────────────────────────────────────────────────── */
const urlInput    = document.getElementById("urlInput");
const shortenBtn  = document.getElementById("shortenBtn");
const inputHint   = document.getElementById("inputHint");
const resultCard  = document.getElementById("resultCard");
const resultUrl   = document.getElementById("resultUrl");
const resultMeta  = document.getElementById("resultMeta");
const copyBtn     = document.getElementById("copyBtn");
const historyList = document.getElementById("historyList");
const historyCount = document.getElementById("historyCount");

/* ── Session history (in-memory) ─────────────────────────────────────────── */
const sessionHistory = [];

/* ── Helpers ──────────────────────────────────────────────────────────────── */
function setHint(msg, isError = true) {
  inputHint.textContent = msg;
  urlInput.classList.toggle("error", isError && !!msg);
}

function setLoading(loading) {
  shortenBtn.disabled = loading;
  shortenBtn.textContent = loading ? "Snipping…" : "Snip it";
}

function isValidUrl(str) {
  try {
    const u = new URL(str);
    return u.protocol === "http:" || u.protocol === "https:";
  } catch {
    return false;
  }
}

/* ── Shorten ──────────────────────────────────────────────────────────────── */
async function shorten() {
  const raw = urlInput.value.trim();

  setHint("");

  if (!raw) {
    setHint("Please enter a URL.");
    urlInput.focus();
    return;
  }

  if (!isValidUrl(raw)) {
    setHint("Invalid URL — make sure it starts with http:// or https://");
    urlInput.focus();
    return;
  }

  setLoading(true);

  try {
    const res = await fetch("/api/shorten", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: raw }),
    });

    const data = await res.json();

    if (!res.ok) {
      setHint(data.detail || "Something went wrong. Try again.");
      return;
    }

    showResult(data);
    addToHistory(data);
    urlInput.value = "";

  } catch (err) {
    setHint("Network error — is the server running?");
  } finally {
    setLoading(false);
  }
}

/* ── Result display ───────────────────────────────────────────────────────── */
function showResult({ short_url, original_url }) {
  resultUrl.href = short_url;
  resultUrl.textContent = short_url;
  resultMeta.textContent = `↳ ${original_url}`;
  resultCard.hidden = false;
  copyBtn.textContent = "Copy";
  copyBtn.classList.remove("copied");
  resultCard.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

/* ── Copy to clipboard ────────────────────────────────────────────────────── */
copyBtn.addEventListener("click", async () => {
  const url = resultUrl.href;
  try {
    await navigator.clipboard.writeText(url);
    copyBtn.textContent = "Copied!";
    copyBtn.classList.add("copied");
    setTimeout(() => {
      copyBtn.textContent = "Copy";
      copyBtn.classList.remove("copied");
    }, 2000);
  } catch {
    copyBtn.textContent = "Failed";
  }
});

/* ── History ──────────────────────────────────────────────────────────────── */
function addToHistory({ short_url, original_url }) {
  sessionHistory.unshift({ short_url, original_url, clicks: 0 });
  renderHistory();
}

function renderHistory() {
  const count = sessionHistory.length;
  historyCount.textContent = `${count} ${count === 1 ? "link" : "links"}`;

  if (count === 0) {
    historyList.innerHTML = '<p class="empty-state">No links shortened yet. Give it a try above.</p>';
    return;
  }

  historyList.innerHTML = sessionHistory.map(({ short_url, original_url }) => `
    <div class="history-item">
      <div class="history-item-left">
        <a class="history-short" href="${short_url}" target="_blank">${short_url}</a>
        <span class="history-original" title="${original_url}">${original_url}</span>
      </div>
    </div>
  `).join("");
}

/* ── Event listeners ──────────────────────────────────────────────────────── */
shortenBtn.addEventListener("click", shorten);

urlInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") shorten();
});

urlInput.addEventListener("input", () => {
  setHint("", false);
});

/* ── Init ─────────────────────────────────────────────────────────────────── */
renderHistory();
urlInput.focus();
