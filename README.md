# StarNest – AI Mission Studio

StarNest is a lightweight mission brief generator built for sci-fi game designers. Given a **theme** and a **difficulty level (1–5)**, it produces coherent, structured mission briefs and stores the last five successful briefs in memory.

> **Note:** StarNest uses **context-aware procedural content generation** — it does **not** call an external runtime LLM or paid API.

## Features

- **8 predefined sci-fi themes** (6 distinct base scenarios each = **48 scenarios total**):
  - Exploration
  - Rescue
  - Mystery & Investigation
  - Survival
  - Combat & Defense
  - Recovery
  - Diplomacy & First Contact
  - Scientific Discovery
- **Context-aware storyline consistency:** Every brief is constructed around a single shared scenario defining location, group/characters, incident, purpose, environment, resources, and obstacles — so titles, overviews, objectives, challenges, twists, and success criteria never contradict one another.
- **5 difficulty levels that scale real content:**
  - `1 – Beginner`: 1 secondary objective, 1 simple challenge, calm/predictable stakes
  - `2 – Easy`: 2 secondary objectives, 2 simple challenges, minor complications
  - `3 – Moderate`: 2 secondary objectives, 2 moderate challenges, limited resources & strategic stakes
  - `4 – Hard`: 3 secondary objectives, 3 complex challenges, active hazards & countdown pressure
  - `5 – Extreme`: 3 secondary objectives, 3 complex challenges, critical resource limits & severe consequences
- **Structured 10-field mission output** (approx. 130–210 words, avg ~171 words): title, theme, difficulty level, location, overview, primary objective, secondary objectives, challenges, plot twist, and success criteria.
- **Smart uniqueness & controlled reuse:** A separate in-memory `ScenarioTracker` remembers used scenarios and `(title, twist)` variations beyond the 5 visible history items. Unused scenarios are selected first; once exhausted, least-recently-used scenarios are reused with fresh title/twist combinations rather than crashing or appending artificial labels like `"Directive 1"`.
- **In-memory mission history:** Displays the latest 5 successfully generated missions (newest first) without capping total generations.
- **Clean Studio UI:** Preserves the `#0B1120` / `#151E30` / `#8B5CF6` design with `Mission Generator`, `Mission History`, and `About` views, loading state, `Copy Mission`, `Regenerate Mission`, and click-to-view history.

## How the Procedural Generation Engine Works

1. **Input validation (`app/schemas.py`):** Validates `theme` (accepts slug IDs like `"rescue"` or full names like `"Mystery & Investigation"`, case-insensitive and trimmed) and `difficulty` (whole integers `1–5`; explicitly rejects booleans, floats, strings, nulls, and missing fields).
2. **Scenario selection (`ScenarioTracker` in `app/generator.py`):**
   - Tracks used scenario IDs per `(theme, difficulty)` bucket independently of the 5-item display history.
   - Prioritizes unused scenarios first so the first 6 calls with identical inputs yield 6 completely distinct core situations, locations, groups, and incidents.
   - On reuse after exhaustion, selects the least-recently-used scenario and prioritizes pairs where **neither** the title nor the twist was used previously.
3. **Mission construction (`build_mission_from_scenario` in `app/generator.py`):**
   - Pulls title, location, overview core, primary objective, compatible secondary objectives, difficulty-matched challenges, difficulty-matched twist, and success criteria from **one** scenario dictionary.
   - Appends difficulty-appropriate stakes and pressure framing from `DIFFICULTIES` in `app/config.py`.
4. **Output validation & duplicate guard (`MissionGenerator` in `app/generator.py`):**
   - Validates every generated brief with Pydantic (`MissionContent`) before returning or storing.
   - Retries automatically when an injected/mocked engine returns an incomplete payload or exact duplicate.
5. **History storage (`MissionStore` in `app/store.py`):**
   - Stores successful briefs only in a thread-safe Python `list`, returning defensive deep copies and serving the newest 5 items from `GET /api/missions/history`.
   - Both **visible mission history** and **scenario uniqueness tracking** live in memory and reset when the server restarts.

## Technology Stack

- **Backend:** Python 3.12+, FastAPI, Uvicorn, Pydantic v2, `python-dotenv`
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (ES6+) with inline minimal SVG icons (no build step)
- **Testing:** Pytest + FastAPI `TestClient` (`httpx`)

## Project Structure

```text
TASK2/
├── app/
│   ├── __init__.py
│   ├── config.py          # Env settings, 8 themes, 5 difficulty scaling rules
│   ├── data/
│   │   ├── __init__.py
│   │   └── templates.py   # 48 coherent scenario definitions (6 per theme)
│   ├── schemas.py         # Pydantic request, mission output & error models
│   ├── generator.py       # ScenarioTracker, ContextAwareMissionEngine, MissionGenerator
│   ├── store.py           # Thread-safe in-memory mission store (last 5 newest-first)
│   └── main.py            # FastAPI app factory, routes, security & error handlers
├── static/
│   ├── index.html         # Single-page studio UI (Generator, History, About)
│   ├── styles.css         # Minimal dark studio styling (#0B1120 / #151E30 / #8B5CF6)
│   └── app.js             # Client logic, loading/error states, XSS-safe rendering
├── tests/
│   ├── __init__.py
│   ├── test_generator.py  # Coherence, scaling, uniqueness, exhaustion & mocked errors
│   ├── test_store.py      # Ordering, capacity, defensive copy & thread safety
│   └── test_api.py        # All endpoints, validation matrix & failure isolation
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup & Run Locally

Requires **Python 3.10+**.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
- **Studio UI:** http://127.0.0.1:8000/
- **Interactive API Docs:** http://127.0.0.1:8000/docs

## Environment Configuration

Optional settings can be placed in `.env` (see `.env.example`):
- `APP_HOST` (default: `127.0.0.1`)
- `APP_PORT` (default: `8000`)
- `MAX_STORED_MISSIONS` (default: `200`)
- `HISTORY_DISPLAY_LIMIT` (default: `5`)
- `GENERATION_MAX_RETRIES` (default: `24`)

## API Endpoints

### `GET /health`
Check application availability and in-memory session counts.

### `GET /api/themes`
Return all 8 predefined themes (`id`, `name`, `icon`, `description`) and 5 difficulty tiers (`level`, `label`, `description`).

### `POST /api/missions/generate`
Generate a coherent mission brief, save it on success, and return `201 Created`.

**Sample Request:**
```json
{
  "theme": "rescue",
  "difficulty": 3
}
```

**Sample Response (`201 Created`):**
```json
{
  "id": "a1b2c3d4e5f6",
  "theme_id": "rescue",
  "scenario_id": "res-europa-icequake",
  "mission_title": "The City Beneath the Ice",
  "mission_theme": "Rescue",
  "difficulty_level": 3,
  "difficulty_label": "Moderate",
  "mission_location": "Europa, Subsurface Research Colony",
  "mission_overview": "A research colony beneath Europa's frozen surface has lost contact with its orbital support station. A sudden icequake damaged the main power system, trapping six research scientists inside a partially flooded laboratory while their emergency oxygen runs low. Supplies are limited and competing priorities force careful planning before each major step. Conditions are worsening gradually, leaving a narrow but manageable window to finish cleanly.",
  "primary_objective": "Locate the six research scientists inside the damaged Europa laboratory and safely evacuate them to the orbital support station.",
  "secondary_objectives": [
    "Restore emergency communication between the laboratory and the support station.",
    "Recover the scientists' sealed research records before leaving the dome."
  ],
  "challenges": [
    "Unstable ice tunnels shifting slightly after minor aftershocks.",
    "Limited emergency oxygen tanks shared between rescuers and evacuees."
  ],
  "plot_twist": "The colony's automated security system sealed the safest evacuation tunnel after falsely flagging biological contamination.",
  "success_criteria": "Evacuate all six research scientists from the flooded Europa laboratory and dock safely at the orbital support station before emergency oxygen runs out.",
  "word_count": 166,
  "created_at": "2026-12-19T18:50:00+00:00"
}
```

**Sample Validation Error (`422 Unprocessable Content`):**
```json
{
  "error": "Validation failed",
  "message": "Mission theme cannot be empty. Choose one of: Exploration, Rescue, Mystery & Investigation, Survival, Combat & Defense, Recovery, Diplomacy & First Contact, Scientific Discovery.",
  "details": [
    {
      "field": "theme",
      "message": "Mission theme cannot be empty. Choose one of: Exploration, Rescue, Mystery & Investigation, Survival, Combat & Defense, Recovery, Diplomacy & First Contact, Scientific Discovery."
    }
  ]
}
```

### `GET /api/missions/history`
Return the last 5 successfully generated missions, newest first. Returns `missions: []` when empty.

## Automated Testing

```bash
pytest
```

All **105 automated tests** pass (`0.92s`), covering:
- All 8 themes × all 5 difficulty levels (40 combinations)
- Scenario coherence assertions across title, location, overview, objectives, challenges, twist, and success criteria
- Word count bounds and difficulty scaling (counts, stakes, complexity tiers)
- 6 consecutive identical requests using 6 distinct core scenarios
- 15 consecutive identical requests exhausting cleanly with zero artificial `"Directive"` / bulletin numbering hacks
- Separate `ScenarioTracker` persistence beyond the 5-item visible history window
- Duplicate retry, incomplete candidate rejection, and mocked engine failure isolation
- Complete validation edge-case matrix and thread-safe in-memory storage

## Why Procedural Generation Instead of an External LLM?

- **Advantages:** Zero API keys or paid token costs, zero external network dependency, instant deterministic testing via random seeds, predictable structured output, and guaranteed cross-section consistency inside each authored scenario.
- **Limitations:** A finite scenario library cannot produce unlimited completely novel storylines. Each theme has 6 distinct base scenarios with difficulty-tiered twists, titles, objectives, and challenges; after exhausting all unused scenarios and variations, controlled least-recently-used reuse begins. Both mission history and scenario tracking reset on server restart.
- **Extensibility:** Generation runs behind the `MissionEngine` protocol in `app/generator.py`, so an LLM provider could be plugged in later without rewriting the API routes, validation models, or store.

## AI Usage

- **Tool used:** Antigravity (Google DeepMind coding assistant powered by Gemini).
- **Contributions:**
  - Reviewed the previous independent-pool generator and identified why unrelated locations, characters, and objectives could collide.
  - Designed and authored the 48 context-aware scenarios across all 8 themes (`app/data/templates.py`).
  - Refactored `app/generator.py` (`ScenarioTracker`, `ContextAwareMissionEngine`, `build_mission_from_scenario`) to enforce coherence, remove artificial `"Directive"` suffixes, and track scenario signatures separately from the 5-item history.
  - Updated `app/config.py`, `app/schemas.py`, minimal UI wording in `static/`, expanded tests in `tests/`, and updated this README.
- **Verified during development:**
  - Executed the full Pytest suite (**105 / 105 passed**).
  - Ran a 10-mission repeated generation check for `rescue` / Difficulty `3` confirming 6 unique core scenarios in the first 6 calls, 10 unique titles and 10 unique twists across all 10 calls, and visible history capped at 5 while total generated reached 10.
  - Caught and fixed variant selection on controlled reuse so reused scenarios pick an unused twist as well as an unused title.
  - Checked word counts across all 40 `(theme, difficulty)` combinations (`min: 130`, `max: 209`, `avg: 171.4` words).
  - *(Candidate note: review and update this section before submitting to accurately reflect your own testing, walkthrough, or edits.)*
