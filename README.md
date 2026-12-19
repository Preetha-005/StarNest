# StarNest – AI Mission Studio

StarNest is a lightweight mission brief generator built for sci-fi game designers. Given a **theme** and a **difficulty level (1–5)**, it generates structured, unique, readable mission briefs and tracks the last five successful briefs in memory.

It is a content-generation studio tool (not a playable game), designed with clean modular architecture, strict input and output validation, automated testing, and a minimal modern UI.

## Features

- **8 predefined sci-fi themes**, each with a minimal icon and description:
  - Exploration
  - Rescue
  - Mystery & Investigation
  - Survival
  - Combat & Defense
  - Recovery
  - Diplomacy & First Contact
  - Scientific Discovery
- **5 difficulty levels** that genuinely change storyline complexity, objective count, challenge count, twist stakes, and success criteria:
  - `1 – Beginner`
  - `2 – Easy`
  - `3 – Moderate`
  - `4 – Hard`
  - `5 – Extreme`
- **Structured 10-field mission output:** title, theme, difficulty level, location, overview, primary objective, secondary objectives, challenges, plot twist, and success criteria.
- **Anti-repetition & validation:** recent mission context guides generation, exact duplicates are caught and retried, and every generated payload is validated with Pydantic before storage.
- **In-memory mission history:** stores the last 5 successfully generated missions (newest first) with click-to-view support.
- **Modern responsive UI:** `#0B1120` / `#151E30` / `#8B5CF6` studio interface with `Mission Generator`, `Mission History`, and `About` views, loading state, disabled buttons during generation, `Copy Mission`, and `Regenerate Mission`.

## Technology Stack

- **Backend:** Python 3.12+, FastAPI, Uvicorn, Pydantic v2, `python-dotenv`
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (ES6+) with inline minimal SVG icons (no build step)
- **Testing:** Pytest + FastAPI `TestClient` (`httpx`) with mocked generation engines

## Project Structure

```text
TASK2/
├── app/
│   ├── __init__.py
│   ├── config.py          # Env settings, 8 themes, 5 difficulty scaling specs
│   ├── data/
│   │   ├── __init__.py
│   │   └── templates.py   # Difficulty-tiered narrative pools for all 8 themes
│   ├── schemas.py         # Pydantic request, mission output, and error models
│   ├── generator.py       # MissionEngine protocol, procedural engine, retries & validation
│   ├── store.py           # Thread-safe in-memory list store (last 5 newest-first)
│   └── main.py            # FastAPI app factory, REST endpoints, security & error handlers
├── static/
│   ├── index.html         # Single-page studio UI (Generator, History, About)
│   ├── styles.css         # Minimal dark studio styling matching the palette
│   └── app.js             # Client logic, state handling, XSS-safe DOM updates
├── tests/
│   ├── __init__.py
│   ├── test_generator.py  # Engine, scaling, validation, retry & mocked failure tests
│   ├── test_store.py      # Ordering, capacity, defensive copy & thread-safety tests
│   └── test_api.py        # Endpoint tests, invalid input matrix & error handling
├── .env.example           # Example environment configuration
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup & Installation

Requires **Python 3.10+**.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Environment Configuration

Copy `.env.example` to `.env` if you want to customize runtime limits (defaults work out of the box):

```bash
cp .env.example .env
```

Available settings:
- `APP_HOST` (default: `127.0.0.1`)
- `APP_PORT` (default: `8000`)
- `MAX_STORED_MISSIONS` (default: `200`) — soft upper cap on retained in-memory entries
- `HISTORY_DISPLAY_LIMIT` (default: `5`) — number of recent missions returned by `/api/missions/history`
- `GENERATION_MAX_RETRIES` (default: `24`) — maximum retry attempts on duplicate or invalid engine output

No external API keys are required.

## Running the Application

```bash
uvicorn app.main:app --reload
```

Open in your browser:
- **Studio UI:** http://127.0.0.1:8000/
- **Interactive API Docs (Swagger):** http://127.0.0.1:8000/docs

## API Endpoints

### `GET /health`
Returns service health and current session mission counts.

### `GET /api/themes`
Returns all 8 predefined mission themes (`id`, `name`, `icon`, `description`) and all 5 difficulty specifications (`level`, `label`, `description`).

### `POST /api/missions/generate`
Validates input, generates a unique structured mission brief, stores it in memory only on success, and returns `201 Created`.

Accepts either theme slug (`"mystery-investigation"`) or full display name (`"Mystery & Investigation"`), case-insensitive and whitespace-trimmed.

**Sample Request:**
```json
{
  "theme": "mystery-investigation",
  "difficulty": 5
}
```

**Sample Response (`201 Created`):**
```json
{
  "id": "a1b2c3d4e5f6",
  "theme_id": "mystery-investigation",
  "mission_title": "The Crew That Never Boarded",
  "mission_theme": "Mystery & Investigation",
  "difficulty_level": 5,
  "difficulty_label": "Extreme",
  "mission_location": "Orion Sector, Waypoint Six",
  "mission_overview": "Your ship receives an encrypted warning recorded in your own captain's voice, insisting you avoid a station where vital coolant is waiting. Every clue inside contradicts the official flight manifest, and altering the station's logs rewrites incoming transmissions.",
  "primary_objective": "Trace the impossible voice warning, break its repeating loop, and save your vessel.",
  "secondary_objectives": [
    "Secure fragile handwritten journals before recycling crews arrive.",
    "Preserve raw audio recordings without automatic noise cleanup.",
    "Verify whether the backup clock drifted before the incident."
  ],
  "challenges": [
    "Conflicting transmissions that shift details every time you open a sealed door.",
    "Time-sensitive evidence deletion running silently inside the station's core.",
    "Deteriorating life support combined with deliberately misleading security traps."
  ],
  "plot_twist": "Every decision you log alters the very next warning signal arriving from your ship's future course.",
  "success_criteria": "Break the misleading signal cycle and return safely before conflicting orders lock your ship inside.",
  "word_count": 151,
  "created_at": "2026-12-19T18:10:00+00:00"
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
Returns the last five successfully generated missions, newest first (`count`, `limit`, `total_generated`, `missions`). Returns an empty list cleanly when no missions exist yet.

## Running Automated Tests

```bash
pytest
```

The test suite includes **102 passing tests** covering:
- All 8 themes and all 5 difficulty tiers (including objective/challenge count scaling)
- Structured 10-field output validation
- Theme normalization (slug ID and full name)
- Empty, missing, wrong-type, boolean, float, and out-of-range inputs
- Malformed JSON (`400`) and empty request body (`422`)
- Newest-first chronological ordering and 5-item history cap
- Mocked engine exceptions, incomplete outputs, and duplicate retry handling (confirming failed generations are never saved to history)
- Thread safety and defensive copies in `MissionStore`

No internet access or paid API calls are needed to run tests.

## Key Technical Decisions & Trade-offs

1. **Offline procedural engine behind a `MissionEngine` protocol**
   - Per project choice, StarNest uses a local procedural generator instead of calling an external paid LLM API.
   - *Pros:* Zero API keys, zero network failure risk, instant deterministic testing via `seed`, and guaranteed structured JSON output.
   - *Trade-off:* Storylines draw from curated difficulty-tiered pools rather than open-ended LLM prose. Keeping generation behind the `MissionEngine` interface in `app/generator.py` lets an LLM adapter be added later without changing the API or store.

2. **True difficulty scaling (not just changing labels)**
   - Narrative pools are split across `simple` (levels 1–2), `moderate` (level 3), and `complex` (levels 4–5). Objective counts, challenge counts, twist stakes, and consequences all escalate with difficulty.

3. **Strict validation at both API and service layers**
   - Pydantic validates both incoming HTTP requests and generated mission payloads before storage.
   - Booleans are explicitly rejected for `difficulty` (since `bool` subclasses `int` in Python), along with floats, strings, nulls, and out-of-range numbers.

4. **Consistent JSON error contract**
   - Custom exception handlers normalize validation errors (`422`), malformed JSON (`400`), HTTP errors (`404`), generation failures (`502`), and unexpected crashes (`500`) into a single `ErrorResponse` schema (`error`, `message`, `details`).

5. **Thread-safe in-memory storage**
   - A Python `list` protected by a `threading.Lock` returns deep copies to prevent caller mutation and caps retention at `MAX_STORED_MISSIONS`.
   - Failed generations are never added to history.

6. **Lightweight, XSS-safe frontend**
   - Built with plain HTML/CSS/JS served by FastAPI (no bundler or external runtime needed). All dynamic strings render via `textContent`, and inline SVGs come strictly from a hardcoded map.

## Known Limitations

- **In-memory history resets on server restart** (intentional — no database is used).
- **Procedural variety is bounded** compared to a live LLM; after exhausting unique title/overview pairings in the same theme and difficulty, the engine appends a directive revision label to preserve uniqueness.
- **No user authentication or multi-user session isolation** (all callers share the current server process history).
- **No external LLM integration is active** in this build (by choice); `.env.example` configures runtime parameters only.

## AI Usage

- **Tool used:** Antigravity (Google DeepMind coding assistant powered by Gemini).
- **Parts it assisted with:**
  - Designing the modular FastAPI architecture (`config.py`, `schemas.py`, `generator.py`, `store.py`, `main.py`, `data/templates.py`).
  - Authoring the difficulty-tiered mission pools across all 8 themes.
  - Building the responsive `StarNest – AI Mission Studio` frontend (`static/index.html`, `styles.css`, `app.js`).
  - Writing the Pytest test suite, `.env.example`, and this README.
- **What was verified and changed:**
  - Confirmed the offline procedural engine approach (no external LLM provider) and manual Git commit workflow before refactoring.
  - Inspected generated mission word counts across all 40 `(theme, difficulty)` combinations (`min: 83`, `max: 157`, `avg: 121.3` words) and updated the UI subtitle to accurately say `"Structured mission brief"` rather than hardcoding `"150–250 words"`.
  - Fixed a missing `briefHeading` element reference in `static/app.js` for smooth scrolling when viewing a mission from the History tab.
  - Verified all **102 / 102** automated tests pass and ran a live Uvicorn smoke test against `/`, `/health`, `/api/themes`, `/api/missions/generate`, and `/api/missions/history`.
  - *(Before submitting, update this section with any additional personal review, edits, or testing you perform.)*
