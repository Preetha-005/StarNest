"use strict";

const SVG_NS = "http://www.w3.org/2000/svg";

// Minimal stroke icon definitions keyed by theme icon name returned from /api/themes.
const ICON_PATHS = {
  compass: [
    ["circle", { cx: "12", cy: "12", r: "9" }],
    ["polygon", { points: "16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76" }],
  ],
  lifebuoy: [
    ["circle", { cx: "12", cy: "12", r: "9" }],
    ["circle", { cx: "12", cy: "12", r: "3.5" }],
    ["line", { x1: "4.9", y1: "4.9", x2: "9.5", y2: "9.5" }],
    ["line", { x1: "14.5", y1: "14.5", x2: "19.1", y2: "19.1" }],
    ["line", { x1: "19.1", y1: "4.9", x2: "14.5", y2: "9.5" }],
    ["line", { x1: "9.5", y1: "14.5", x2: "4.9", y2: "19.1" }],
  ],
  search: [
    ["circle", { cx: "11", cy: "11", r: "7" }],
    ["line", { x1: "20", y1: "20", x2: "16.2", y2: "16.2" }],
  ],
  "shield-alert": [
    ["path", { d: "M12 3l7 3v6c0 4.5-3 7.7-7 9-4-1.3-7-4.5-7-9V6l7-3z" }],
    ["line", { x1: "12", y1: "8", x2: "12", y2: "12.5" }],
    ["circle", { cx: "12", cy: "16", r: "0.8", fill: "currentColor", stroke: "none" }],
  ],
  crosshair: [
    ["circle", { cx: "12", cy: "12", r: "8" }],
    ["line", { x1: "12", y1: "2", x2: "12", y2: "6" }],
    ["line", { x1: "12", y1: "18", x2: "12", y2: "22" }],
    ["line", { x1: "2", y1: "12", x2: "6", y2: "12" }],
    ["line", { x1: "18", y1: "12", x2: "22", y2: "12" }],
  ],
  package: [
    ["path", { d: "M12 2.5L20 7v10l-8 4.5L4 17V7l8-4.5z" }],
    ["polyline", { points: "4 7 12 11.5 20 7" }],
    ["line", { x1: "12", y1: "11.5", x2: "12", y2: "21.5" }],
  ],
  radio: [
    ["circle", { cx: "12", cy: "12", r: "2" }],
    ["path", { d: "M16.2 7.8a6 6 0 0 1 0 8.4" }],
    ["path", { d: "M7.8 16.2a6 6 0 0 1 0-8.4" }],
    ["path", { d: "M19 5a10 10 0 0 1 0 14" }],
    ["path", { d: "M5 19a10 10 0 0 1 0-14" }],
  ],
  flask: [
    ["path", { d: "M9 3h6" }],
    ["path", { d: "M10 3v5.5L5.2 17a2 2 0 0 0 1.7 3h10.2a2 2 0 0 0 1.7-3L14 8.5V3" }],
    ["line", { x1: "7.5", y1: "14.5", x2: "16.5", y2: "14.5" }],
  ],
  sparkles: [
    ["path", { d: "M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3z" }],
  ],
};

function createIcon(name, size = 15) {
  const svg = document.createElementNS(SVG_NS, "svg");
  svg.setAttribute("width", String(size));
  svg.setAttribute("height", String(size));
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("fill", "none");
  svg.setAttribute("stroke", "currentColor");
  svg.setAttribute("stroke-width", "1.9");
  svg.setAttribute("stroke-linecap", "round");
  svg.setAttribute("stroke-linejoin", "round");
  svg.setAttribute("aria-hidden", "true");

  const shapes = ICON_PATHS[name] || ICON_PATHS.sparkles;
  shapes.forEach(([tag, attrs]) => {
    const el = document.createElementNS(SVG_NS, tag);
    Object.entries(attrs).forEach(([key, value]) => el.setAttribute(key, value));
    svg.appendChild(el);
  });
  return svg;
}

const state = {
  themes: [],
  difficulties: [],
  selectedDifficulty: null,
  activeMission: null,
  history: [],
  isGenerating: false,
  activeView: "generator",
};

const els = {
  brandHomeBtn: document.getElementById("brand-home-btn"),
  navItems: document.querySelectorAll(".nav-item"),
  navHistoryCount: document.getElementById("nav-history-count"),
  views: {
    generator: document.getElementById("view-generator"),
    history: document.getElementById("view-history"),
    about: document.getElementById("view-about"),
  },
  form: document.getElementById("generator-form"),
  themeSelect: document.getElementById("theme-select"),
  themeIconBox: document.getElementById("theme-icon-box"),
  themeDescription: document.getElementById("theme-description"),
  difficultyButtons: document.getElementById("difficulty-buttons"),
  difficultyPill: document.getElementById("difficulty-pill"),
  difficultyDescription: document.getElementById("difficulty-description"),
  errorBanner: document.getElementById("error-banner"),
  errorTitle: document.getElementById("error-title"),
  errorMessage: document.getElementById("error-message"),
  generateBtn: document.getElementById("generate-btn"),
  generateIcon: document.getElementById("generate-icon"),
  generateSpinner: document.getElementById("generate-spinner"),
  generateLabel: document.getElementById("generate-label"),
  resetBtn: document.getElementById("reset-btn"),
  briefHeading: document.getElementById("brief-heading"),
  briefMetaLine: document.getElementById("brief-meta-line"),
  briefActions: document.getElementById("brief-actions"),
  copyBtn: document.getElementById("copy-btn"),
  copyLabel: document.getElementById("copy-label"),
  regenerateBtn: document.getElementById("regenerate-btn"),
  briefEmpty: document.getElementById("brief-empty"),
  briefLoading: document.getElementById("brief-loading"),
  briefContent: document.getElementById("brief-content"),
  briefThemeBadge: document.getElementById("brief-theme-badge"),
  briefDifficultyBadge: document.getElementById("brief-difficulty-badge"),
  briefLocationBadge: document.getElementById("brief-location-badge"),
  briefTitle: document.getElementById("brief-title"),
  briefOverview: document.getElementById("brief-overview"),
  briefPrimary: document.getElementById("brief-primary"),
  briefSecondary: document.getElementById("brief-secondary"),
  briefChallenges: document.getElementById("brief-challenges"),
  briefTwist: document.getElementById("brief-twist"),
  briefCriteria: document.getElementById("brief-criteria"),
  inlineHistoryEmpty: document.getElementById("inline-history-empty"),
  inlineHistoryList: document.getElementById("inline-history-list"),
  inlineRefreshBtn: document.getElementById("inline-refresh-btn"),
  pageHistoryEmpty: document.getElementById("page-history-empty"),
  pageHistoryList: document.getElementById("page-history-list"),
  pageRefreshBtn: document.getElementById("page-refresh-btn"),
  aboutThemesList: document.getElementById("about-themes-list"),
};

function switchView(viewName) {
  state.activeView = viewName;
  Object.entries(els.views).forEach(([key, section]) => {
    section.classList.toggle("hidden", key !== viewName);
  });
  els.navItems.forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === viewName);
  });
}

function showError(title, message) {
  els.errorTitle.textContent = title || "Request failed";
  els.errorMessage.textContent = message || "Please review your inputs and try again.";
  els.errorBanner.classList.remove("hidden");
}

function clearError() {
  els.errorBanner.classList.add("hidden");
  els.errorMessage.textContent = "";
}

function formatTimestamp(isoString) {
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) {
    return "Just now";
  }
  return date.toLocaleString([], {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function setLoading(loading) {
  state.isGenerating = loading;
  els.generateBtn.disabled = loading;
  els.regenerateBtn.disabled = loading;
  els.resetBtn.disabled = loading;
  els.generateIcon.classList.toggle("hidden", loading);
  els.generateSpinner.classList.toggle("hidden", !loading);
  els.generateLabel.textContent = loading ? "Generating..." : "Generate Mission";

  if (loading) {
    els.briefEmpty.classList.add("hidden");
    els.briefContent.classList.add("hidden");
    els.briefActions.classList.add("hidden");
    els.briefLoading.classList.remove("hidden");
  } else {
    els.briefLoading.classList.add("hidden");
  }
}

function updateThemeUI() {
  const selected = state.themes.find((t) => t.id === els.themeSelect.value);
  els.themeIconBox.textContent = "";
  if (selected) {
    els.themeIconBox.appendChild(createIcon(selected.icon, 15));
    els.themeDescription.textContent = selected.description;
  } else {
    els.themeIconBox.appendChild(createIcon("sparkles", 14));
    els.themeDescription.textContent =
      "Choose from eight sci-fi archetypes to guide the mission storyline.";
  }
}

function updateDifficultyUI() {
  els.difficultyButtons.querySelectorAll(".diff-btn").forEach((btn) => {
    const lvl = Number(btn.dataset.level);
    btn.classList.toggle("active", lvl === state.selectedDifficulty);
  });

  const selected = state.difficulties.find((d) => d.level === state.selectedDifficulty);
  if (selected) {
    els.difficultyPill.textContent = `Level ${selected.level} · ${selected.label}`;
    els.difficultyPill.classList.add("selected");
    els.difficultyDescription.textContent = selected.description;
  } else {
    els.difficultyPill.textContent = "Unselected";
    els.difficultyPill.classList.remove("selected");
    els.difficultyDescription.textContent = "Pick a level from 1 (Beginner) to 5 (Extreme).";
  }
}

function populateThemesAndDifficulties(data) {
  state.themes = data.themes || [];
  state.difficulties = data.difficulties || [];

  els.themeSelect.textContent = "";
  const placeholder = document.createElement("option");
  placeholder.value = "";
  placeholder.textContent = "Select a mission theme...";
  els.themeSelect.appendChild(placeholder);

  els.aboutThemesList.textContent = "";
  state.themes.forEach((theme) => {
    const option = document.createElement("option");
    option.value = theme.id;
    option.textContent = theme.name;
    els.themeSelect.appendChild(option);

    const li = document.createElement("li");
    li.appendChild(createIcon(theme.icon, 15));
    const text = document.createElement("span");
    const strong = document.createElement("strong");
    strong.textContent = `${theme.name}: `;
    text.appendChild(strong);
    text.appendChild(document.createTextNode(theme.description));
    li.appendChild(text);
    els.aboutThemesList.appendChild(li);
  });

  els.difficultyButtons.textContent = "";
  state.difficulties.forEach((diff) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "diff-btn";
    btn.dataset.level = String(diff.level);
    btn.textContent = String(diff.level);
    btn.title = `Level ${diff.level} – ${diff.label}: ${diff.description}`;
    btn.addEventListener("click", () => {
      state.selectedDifficulty = state.selectedDifficulty === diff.level ? null : diff.level;
      clearError();
      updateDifficultyUI();
    });
    els.difficultyButtons.appendChild(btn);
  });

  updateThemeUI();
  updateDifficultyUI();
}

function fillList(ul, items) {
  ul.textContent = "";
  (items || []).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    ul.appendChild(li);
  });
}

function renderMission(mission) {
  state.activeMission = mission;
  if (!mission) {
    els.briefContent.classList.add("hidden");
    els.briefActions.classList.add("hidden");
    els.briefEmpty.classList.remove("hidden");
    els.briefMetaLine.textContent = "Structured mission brief (approx. 150–250 words)";
    return;
  }

  els.briefEmpty.classList.add("hidden");
  els.briefContent.classList.remove("hidden");
  els.briefActions.classList.remove("hidden");

  els.briefMetaLine.textContent = `${formatTimestamp(mission.created_at)} · ${mission.word_count} words`;

  const themeSpec = state.themes.find((t) => t.id === mission.theme_id);
  els.briefThemeBadge.textContent = "";
  if (themeSpec) {
    els.briefThemeBadge.appendChild(createIcon(themeSpec.icon, 13));
  }
  els.briefThemeBadge.appendChild(document.createTextNode(mission.mission_theme));

  els.briefDifficultyBadge.textContent = `Level ${mission.difficulty_level} – ${mission.difficulty_label}`;
  els.briefLocationBadge.textContent = mission.mission_location;

  els.briefTitle.textContent = mission.mission_title;
  els.briefOverview.textContent = mission.mission_overview;
  els.briefPrimary.textContent = mission.primary_objective;
  fillList(els.briefSecondary, mission.secondary_objectives);
  fillList(els.briefChallenges, mission.challenges);
  els.briefTwist.textContent = mission.plot_twist;
  els.briefCriteria.textContent = mission.success_criteria;

  highlightActiveHistory();
}

function highlightActiveHistory() {
  const activeId = state.activeMission ? state.activeMission.id : null;
  document.querySelectorAll(".history-row").forEach((row) => {
    row.classList.toggle("active", row.dataset.id === activeId);
  });
}

function buildHistoryRow(mission, switchToGeneratorOnView) {
  const row = document.createElement("div");
  row.className = "history-row";
  row.dataset.id = mission.id;

  const main = document.createElement("div");
  main.className = "history-main";

  const title = document.createElement("p");
  title.className = "history-title";
  title.textContent = mission.mission_title;

  const meta = document.createElement("div");
  meta.className = "history-meta";

  const themeSpan = document.createElement("span");
  themeSpan.textContent = mission.mission_theme;

  const diffSpan = document.createElement("span");
  diffSpan.textContent = `Level ${mission.difficulty_level} – ${mission.difficulty_label}`;

  const timeSpan = document.createElement("span");
  timeSpan.textContent = formatTimestamp(mission.created_at);

  meta.appendChild(themeSpan);
  meta.appendChild(diffSpan);
  meta.appendChild(timeSpan);

  main.appendChild(title);
  main.appendChild(meta);

  const viewBtn = document.createElement("button");
  viewBtn.type = "button";
  viewBtn.className = "btn btn-secondary btn-sm";
  viewBtn.textContent = "View Mission";
  viewBtn.addEventListener("click", () => {
    clearError();
    renderMission(mission);
    if (switchToGeneratorOnView) {
      switchView("generator");
    }
    els.briefHeading?.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  row.appendChild(main);
  row.appendChild(viewBtn);
  return row;
}

function renderHistoryList(container, emptyEl, missions, switchOnView) {
  container.textContent = "";
  if (missions.length === 0) {
    emptyEl.classList.remove("hidden");
    return;
  }
  emptyEl.classList.add("hidden");
  missions.forEach((mission) => {
    container.appendChild(buildHistoryRow(mission, switchOnView));
  });
}

function renderHistory(payload) {
  state.history = payload.missions || [];
  els.navHistoryCount.textContent = String(state.history.length);

  renderHistoryList(els.inlineHistoryList, els.inlineHistoryEmpty, state.history, false);
  renderHistoryList(els.pageHistoryList, els.pageHistoryEmpty, state.history, true);
  highlightActiveHistory();
}

async function fetchThemes() {
  const res = await fetch("/api/themes");
  if (!res.ok) {
    throw new Error("Could not load mission themes.");
  }
  const data = await res.json();
  populateThemesAndDifficulties(data);
}

async function fetchHistory() {
  const res = await fetch("/api/missions/history");
  if (!res.ok) {
    throw new Error("Could not load mission history.");
  }
  const data = await res.json();
  renderHistory(data);
}

async function generateMissionWith(theme, difficulty) {
  if (state.isGenerating) return;
  clearError();
  setLoading(true);

  const minDelay = new Promise((resolve) => setTimeout(resolve, 260));
  let succeeded = false;

  try {
    const [res] = await Promise.all([
      fetch("/api/missions/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ theme, difficulty }),
      }),
      minDelay,
    ]);

    const data = await res.json();
    if (!res.ok) {
      showError(data.error || "Invalid input", data.message || "Please check your inputs.");
      return;
    }

    succeeded = true;
    renderMission(data);
    await fetchHistory();
  } catch (err) {
    showError("Connection error", "Unable to reach the StarNest server. Please confirm it is running.");
  } finally {
    setLoading(false);
    if (!succeeded) {
      // Restore previous view (empty state or previously generated mission).
      renderMission(state.activeMission);
    }
  }
}

function formatMissionAsText(m) {
  const secondary = m.secondary_objectives.map((item) => `- ${item}`).join("\n");
  const challenges = m.challenges.map((item) => `- ${item}`).join("\n");
  return [
    `Mission Title: ${m.mission_title}`,
    `Theme: ${m.mission_theme}`,
    `Difficulty: Level ${m.difficulty_level} – ${m.difficulty_label}`,
    `Location: ${m.mission_location}`,
    "",
    "Mission Overview:",
    m.mission_overview,
    "",
    "Primary Objective:",
    m.primary_objective,
    "",
    "Secondary Objectives:",
    secondary,
    "",
    "Challenges:",
    challenges,
    "",
    "Plot Twist:",
    m.plot_twist,
    "",
    "Success Criteria:",
    m.success_criteria,
  ].join("\n");
}

async function handleCopyMission() {
  if (!state.activeMission) return;
  try {
    await navigator.clipboard.writeText(formatMissionAsText(state.activeMission));
    els.copyLabel.textContent = "Copied!";
    setTimeout(() => {
      els.copyLabel.textContent = "Copy Mission";
    }, 1500);
  } catch (err) {
    showError("Copy failed", "Clipboard access was blocked. Select and copy the mission text manually.");
  }
}

function wireEvents() {
  els.brandHomeBtn.addEventListener("click", () => switchView("generator"));
  els.navItems.forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });

  els.themeSelect.addEventListener("change", () => {
    clearError();
    updateThemeUI();
  });

  els.form.addEventListener("submit", (event) => {
    event.preventDefault();
    generateMissionWith(els.themeSelect.value, state.selectedDifficulty);
  });

  els.regenerateBtn.addEventListener("click", () => {
    if (!state.activeMission) return;
    generateMissionWith(state.activeMission.theme_id, state.activeMission.difficulty_level);
  });

  els.resetBtn.addEventListener("click", () => {
    els.themeSelect.value = "";
    state.selectedDifficulty = null;
    clearError();
    updateThemeUI();
    updateDifficultyUI();
  });

  els.copyBtn.addEventListener("click", handleCopyMission);

  const handleRefresh = async () => {
    try {
      clearError();
      await fetchHistory();
    } catch (err) {
      showError("Refresh failed", err.message);
    }
  };
  els.inlineRefreshBtn.addEventListener("click", handleRefresh);
  els.pageRefreshBtn.addEventListener("click", handleRefresh);
}

async function init() {
  wireEvents();
  try {
    await fetchThemes();
    await fetchHistory();
  } catch (err) {
    showError("Startup error", err.message || "Failed to load StarNest data.");
  }
}

init();
