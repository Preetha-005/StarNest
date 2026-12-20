"use strict";

const SVG_NS = "http://www.w3.org/2000/svg";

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
  target: [
    ["circle", { cx: "12", cy: "12", r: "8" }],
    ["circle", { cx: "12", cy: "12", r: "3" }],
  ],
};

function createIcon(name, size = 16) {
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

  const shapes = ICON_PATHS[name] || ICON_PATHS.target;
  shapes.forEach(([tag, attrs]) => {
    const el = document.createElementNS(SVG_NS, tag);
    Object.entries(attrs).forEach(([key, value]) => el.setAttribute(key, value));
    svg.appendChild(el);
  });
  return svg;
}

function tierClass(level) {
  if (level <= 2) return "low";
  if (level === 3) return "mid";
  return "high";
}

function shortId(id) {
  return String(id || "").slice(0, 8).toUpperCase();
}

function formatTime(isoString) {
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) return "—";
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

function formatFullTime(isoString) {
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) return "Just now";
  return date.toLocaleString([], {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

const state = {
  themes: [],
  difficulties: [],
  selectedTheme: "",
  selectedDifficulty: null,
  activeMission: null,
  history: [],
  isGenerating: false,
  loadingTimer: null,
};

const els = {
  form: document.getElementById("generator-form"),
  themeSelect: document.getElementById("theme-select"),
  themeIconBox: document.getElementById("theme-icon-box"),
  themeDescription: document.getElementById("theme-description"),
  randomizeBtn: document.getElementById("randomize-btn"),
  difficultyButtons: document.getElementById("difficulty-buttons"),
  difficultyPill: document.getElementById("difficulty-pill"),
  difficultyDescription: document.getElementById("difficulty-description"),
  errorBanner: document.getElementById("error-banner"),
  errorTitle: document.getElementById("error-title"),
  errorMessage: document.getElementById("error-message"),
  generateBtn: document.getElementById("generate-btn"),
  generateSpinner: document.getElementById("generate-spinner"),
  generateLabel: document.getElementById("generate-label"),
  statusDot: document.getElementById("status-dot"),
  briefKicker: document.getElementById("brief-kicker"),
  briefHeading: document.getElementById("brief-heading"),
  briefActions: document.getElementById("brief-actions"),
  copyBtn: document.getElementById("copy-btn"),
  copyLabel: document.getElementById("copy-label"),
  downloadBtn: document.getElementById("download-btn"),
  regenerateBtn: document.getElementById("regenerate-btn"),
  briefEmpty: document.getElementById("brief-empty"),
  briefLoading: document.getElementById("brief-loading"),
  loadingTitle: document.getElementById("loading-title"),
  loadingSub: document.getElementById("loading-sub"),
  briefContent: document.getElementById("brief-content"),
  briefId: document.getElementById("brief-id"),
  briefLocation: document.getElementById("brief-location"),
  briefDifficultyText: document.getElementById("brief-difficulty-text"),
  briefThreatBars: document.getElementById("brief-threat-bars"),
  briefSourceBadge: document.getElementById("brief-source-badge"),
  briefFallbackNote: document.getElementById("brief-fallback-note"),
  briefBannerIcon: document.getElementById("brief-banner-icon"),
  briefThemeBadge: document.getElementById("brief-theme-badge"),
  briefMetaLine: document.getElementById("brief-meta-line"),
  briefTitle: document.getElementById("brief-title"),
  briefOverview: document.getElementById("brief-overview"),
  briefPrimary: document.getElementById("brief-primary"),
  objProgressText: document.getElementById("obj-progress-text"),
  objProgressFill: document.getElementById("obj-progress-fill"),
  briefSecondary: document.getElementById("brief-secondary"),
  briefChallenges: document.getElementById("brief-challenges"),
  briefTwist: document.getElementById("brief-twist"),
  briefCriteria: document.getElementById("brief-criteria"),
  inlineHistoryEmpty: document.getElementById("inline-history-empty"),
  inlineHistoryList: document.getElementById("inline-history-list"),
  inlineRefreshBtn: document.getElementById("inline-refresh-btn"),
};

function showError(title, message) {
  els.errorTitle.textContent = title || "Request error";
  els.errorMessage.textContent = message || "Please check your inputs and try again.";
  els.errorBanner.classList.remove("hidden");
}

function clearError() {
  els.errorBanner.classList.add("hidden");
  els.errorMessage.textContent = "";
}

function startLoadingMessages() {
  const steps = [
    ["Scanning Sector Data…", "Preparing mission location, crew, and incident."],
    ["Drafting Mission Brief…", "Building objectives, hazards, and plot twist."],
    ["Validating Packet…", "Checking structure and uniqueness rules."],
  ];
  let idx = 0;
  els.loadingTitle.textContent = steps[0][0];
  els.loadingSub.textContent = steps[0][1];
  state.loadingTimer = setInterval(() => {
    idx = (idx + 1) % steps.length;
    els.loadingTitle.textContent = steps[idx][0];
    els.loadingSub.textContent = steps[idx][1];
  }, 1800);
}

function stopLoadingMessages() {
  if (state.loadingTimer) {
    clearInterval(state.loadingTimer);
    state.loadingTimer = null;
  }
}

function setLoading(loading) {
  state.isGenerating = loading;
  els.generateBtn.disabled = loading;
  els.regenerateBtn.disabled = loading;
  els.randomizeBtn.disabled = loading;
  els.generateSpinner.classList.toggle("hidden", !loading);
  els.generateLabel.textContent = loading ? "Generating…" : "Generate Mission";

  if (loading) {
    els.briefKicker.textContent = "sketching brief…";
    els.statusDot.classList.remove("ready");
    els.briefEmpty.classList.add("hidden");
    els.briefContent.classList.add("hidden");
    els.briefActions.classList.add("hidden");
    els.briefLoading.classList.remove("hidden");
    startLoadingMessages();
  } else {
    stopLoadingMessages();
    els.briefLoading.classList.add("hidden");
  }
}

function selectTheme(themeId) {
  state.selectedTheme = themeId;
  els.themeSelect.value = themeId;

  const spec = state.themes.find((t) => t.id === themeId);
  els.themeIconBox.textContent = "";
  if (spec) {
    els.themeIconBox.appendChild(createIcon(spec.icon, 17));
    els.themeDescription.textContent = spec.description;
  } else {
    els.themeIconBox.appendChild(createIcon("target", 17));
    els.themeDescription.textContent = "Pick one of eight mission types to configure your brief.";
  }
}

function selectDifficulty(level) {
  state.selectedDifficulty = level;
  els.difficultyButtons.querySelectorAll(".diff-btn").forEach((btn) => {
    btn.classList.toggle("active", Number(btn.dataset.level) === level);
  });

  const spec = state.difficulties.find((d) => d.level === level);
  els.difficultyPill.className = "tier-tape";
  if (spec) {
    els.difficultyPill.textContent = `L${level} · ${spec.label}`;
    els.difficultyPill.classList.remove("hidden");
    els.difficultyDescription.textContent = spec.description;
  } else {
    els.difficultyPill.textContent = "—";
    els.difficultyPill.classList.add("hidden");
    els.difficultyDescription.textContent = "Choose a level from 1 (Beginner) to 5 (Extreme).";
  }
}

function populateOptions(data) {
  state.themes = data.themes || [];
  state.difficulties = data.difficulties || [];

  els.themeSelect.textContent = "";
  const placeholder = document.createElement("option");
  placeholder.value = "";
  placeholder.textContent = "Select mission theme…";
  els.themeSelect.appendChild(placeholder);

  state.themes.forEach((theme) => {
    const opt = document.createElement("option");
    opt.value = theme.id;
    opt.textContent = theme.name;
    els.themeSelect.appendChild(opt);
  });

  els.difficultyButtons.textContent = "";
  state.difficulties.forEach((diff) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `diff-btn ${tierClass(diff.level)}`;
    btn.dataset.level = String(diff.level);

    const num = document.createElement("span");
    num.textContent = String(diff.level);
    const sub = document.createElement("span");
    sub.className = "diff-sub";
    sub.textContent = diff.label;

    btn.appendChild(num);
    btn.appendChild(sub);
    btn.addEventListener("click", () => {
      clearError();
      selectDifficulty(state.selectedDifficulty === diff.level ? null : diff.level);
    });
    els.difficultyButtons.appendChild(btn);
  });

  selectTheme("");
}

function updateObjectiveProgress() {
  const boxes = els.briefSecondary.querySelectorAll('input[type="checkbox"]');
  const total = boxes.length;
  let checked = 0;
  boxes.forEach((box) => {
    if (box.checked) checked += 1;
  });
  els.objProgressText.textContent = `${checked} / ${total}`;
  els.objProgressFill.style.width = total > 0 ? `${Math.round((checked / total) * 100)}%` : "0%";
}

function renderChecklist(ul, items) {
  ul.textContent = "";
  (items || []).forEach((text) => {
    const li = document.createElement("li");
    const label = document.createElement("label");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.addEventListener("change", updateObjectiveProgress);
    const span = document.createElement("span");
    span.textContent = text;
    label.appendChild(checkbox);
    label.appendChild(span);
    li.appendChild(label);
    ul.appendChild(li);
  });
  updateObjectiveProgress();
}

function renderHazards(ul, items) {
  ul.textContent = "";
  (items || []).forEach((text) => {
    const li = document.createElement("li");
    li.textContent = text;
    ul.appendChild(li);
  });
}

function renderMission(mission) {
  state.activeMission = mission;
  if (!mission) {
    els.briefKicker.textContent = "board is empty";
    els.statusDot.classList.remove("ready");
    els.briefContent.classList.add("hidden");
    els.briefActions.classList.add("hidden");
    els.briefEmpty.classList.remove("hidden");
    return;
  }

  els.statusDot.classList.add("ready");
  els.briefEmpty.classList.add("hidden");
  els.briefContent.classList.remove("hidden");
  els.briefActions.classList.remove("hidden");

  els.briefContent.style.animation = "none";
  void els.briefContent.offsetWidth;
  els.briefContent.style.animation = "";

  els.briefKicker.textContent = `chalked up · ${shortId(mission.id)}`;
  els.briefId.textContent = shortId(mission.id);
  els.briefLocation.textContent = mission.mission_location;
  els.briefDifficultyText.textContent = `L${mission.difficulty_level} ${mission.difficulty_label}`;

  const tClass = tierClass(mission.difficulty_level);
  els.briefThreatBars.textContent = "";
  for (let i = 1; i <= 5; i += 1) {
    const bar = document.createElement("span");
    bar.className = i <= mission.difficulty_level ? `tbar on ${tClass}` : "tbar";
    els.briefThreatBars.appendChild(bar);
  }

  const isLlm = mission.generation_source === "llm";
  els.briefSourceBadge.textContent = isLlm ? "Local LLM" : "Offline fallback";
  els.briefSourceBadge.className = isLlm
    ? "cm-val origin-val is-llm"
    : "cm-val origin-val is-procedural";

  if (!isLlm && mission.fallback_reason) {
    els.briefFallbackNote.textContent = mission.fallback_reason;
    els.briefFallbackNote.classList.remove("hidden");
  } else {
    els.briefFallbackNote.textContent = "";
    els.briefFallbackNote.classList.add("hidden");
  }

  const themeSpec = state.themes.find((t) => t.id === mission.theme_id);
  els.briefBannerIcon.textContent = "";
  els.briefBannerIcon.appendChild(createIcon(themeSpec ? themeSpec.icon : "target", 24));
  els.briefThemeBadge.textContent = mission.mission_theme;
  els.briefMetaLine.textContent = `${formatFullTime(mission.created_at)} · ${mission.word_count} words`;
  els.briefTitle.textContent = mission.mission_title;
  els.briefOverview.textContent = mission.mission_overview;
  els.briefPrimary.textContent = mission.primary_objective;
  renderChecklist(els.briefSecondary, mission.secondary_objectives);
  renderHazards(els.briefChallenges, mission.challenges);
  els.briefTwist.textContent = mission.plot_twist;
  els.briefCriteria.textContent = mission.success_criteria;

  highlightActiveLog();
}

function highlightActiveLog() {
  const activeId = state.activeMission ? state.activeMission.id : null;
  document.querySelectorAll(".log-row").forEach((row) => {
    row.classList.toggle("active", row.dataset.id === activeId);
  });
}

function buildLogRow(mission) {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "log-row";
  btn.dataset.id = mission.id;

  const title = document.createElement("span");
  title.className = "log-title";
  title.textContent = mission.mission_title;

  const tier = document.createElement("span");
  tier.className = `log-tier ${tierClass(mission.difficulty_level)}`;
  tier.textContent = `LVL ${mission.difficulty_level}`;

  const theme = document.createElement("span");
  theme.className = "log-theme";
  theme.textContent = mission.mission_theme;

  const time = document.createElement("span");
  time.className = "log-time";
  time.textContent = formatTime(mission.created_at);

  const source = document.createElement("span");
  const isLlm = mission.generation_source === "llm";
  source.className = isLlm ? "log-source is-llm" : "log-source";
  source.textContent = isLlm ? "Local LLM" : "Offline fallback";

  const id = document.createElement("span");
  id.className = "log-id";
  id.textContent = shortId(mission.id);

  btn.appendChild(title);
  btn.appendChild(tier);
  btn.appendChild(theme);
  btn.appendChild(time);
  btn.appendChild(source);
  btn.appendChild(id);

  btn.addEventListener("click", () => {
    clearError();
    renderMission(mission);
    els.briefHeading?.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  return btn;
}

function renderHistory(payload) {
  state.history = payload.missions || [];
  els.inlineHistoryList.textContent = "";
  if (state.history.length === 0) {
    els.inlineHistoryEmpty.classList.remove("hidden");
    return;
  }
  els.inlineHistoryEmpty.classList.add("hidden");
  state.history.forEach((mission) => {
    els.inlineHistoryList.appendChild(buildLogRow(mission));
  });
  highlightActiveLog();
}

async function fetchThemes() {
  const res = await fetch("/api/themes");
  if (!res.ok) throw new Error("Failed to load mission themes.");
  populateOptions(await res.json());
}

async function fetchHistory() {
  const res = await fetch("/api/missions/history");
  if (!res.ok) throw new Error("Failed to load recent briefs.");
  renderHistory(await res.json());
}

async function generateMissionWith(theme, difficulty) {
  if (state.isGenerating) return;
  clearError();
  setLoading(true);

  let ok = false;
  try {
    const res = await fetch("/api/missions/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ theme, difficulty }),
    });
    const data = await res.json();
    if (!res.ok) {
      showError(data.error || "Invalid input", data.message || "Check your selections.");
      return;
    }
    ok = true;
    renderMission(data);
    await fetchHistory();
  } catch (err) {
    showError("Connection error", "Unable to reach the StarNest server.");
  } finally {
    setLoading(false);
    if (!ok) {
      renderMission(state.activeMission);
    }
  }
}

function formatMissionText(m) {
  const secondary = m.secondary_objectives.map((item) => `[ ] ${item}`).join("\n");
  const challenges = m.challenges.map((item) => `- ${item}`).join("\n");
  return [
    `STARNEST MISSION BRIEF // ${shortId(m.id)}`,
    `TITLE: ${m.mission_title}`,
    `THEME: ${m.mission_theme}`,
    `THREAT LEVEL: Level ${m.difficulty_level} – ${m.difficulty_label}`,
    `LOCATION: ${m.mission_location}`,
    `ORIGIN: ${m.generation_source === "llm" ? "Local LLM" : "Offline fallback"}`,
    "",
    "01. SITUATION",
    m.mission_overview,
    "",
    "02. PRIMARY OBJECTIVE",
    m.primary_objective,
    "",
    "03. SECONDARY OBJECTIVES",
    secondary,
    "",
    "04. HAZARDS & CHALLENGES",
    challenges,
    "",
    "05. COMPLICATION",
    m.plot_twist,
    "",
    "06. SUCCESS CRITERIA",
    m.success_criteria,
  ].join("\n");
}

async function handleCopy() {
  if (!state.activeMission) return;
  try {
    await navigator.clipboard.writeText(formatMissionText(state.activeMission));
    els.copyLabel.textContent = "Copied";
    setTimeout(() => {
      els.copyLabel.textContent = "Copy Brief";
    }, 1500);
  } catch (err) {
    showError("Copy failed", "Clipboard access was blocked by the browser.");
  }
}

function handleDownload() {
  if (!state.activeMission) return;
  const m = state.activeMission;
  const slug = m.mission_title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const blob = new Blob([formatMissionText(m)], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `starnest-${slug || shortId(m.id)}.txt`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function handleRandomize() {
  if (!state.themes.length || !state.difficulties.length) return;
  clearError();
  const randTheme = state.themes[Math.floor(Math.random() * state.themes.length)];
  const randDiff = state.difficulties[Math.floor(Math.random() * state.difficulties.length)];
  selectTheme(randTheme.id);
  selectDifficulty(randDiff.level);
}

function wireEvents() {
  els.randomizeBtn.addEventListener("click", handleRandomize);
  els.themeSelect.addEventListener("change", () => {
    clearError();
    selectTheme(els.themeSelect.value);
  });

  els.form.addEventListener("submit", (event) => {
    event.preventDefault();
    generateMissionWith(state.selectedTheme, state.selectedDifficulty);
  });

  els.regenerateBtn.addEventListener("click", () => {
    if (!state.activeMission) return;
    generateMissionWith(state.activeMission.theme_id, state.activeMission.difficulty_level);
  });

  els.copyBtn.addEventListener("click", handleCopy);
  els.downloadBtn.addEventListener("click", handleDownload);

  els.inlineRefreshBtn.addEventListener("click", async () => {
    try {
      clearError();
      await fetchHistory();
    } catch (err) {
      showError("Refresh failed", err.message);
    }
  });
}

async function init() {
  wireEvents();
  try {
    await fetchThemes();
    await fetchHistory();
  } catch (err) {
    showError("Startup error", err.message || "Failed to initialize StarNest.");
  }
}

init();
