# StarNest — Mission Briefing Desk

StarNest is a lightweight mission brief generator built for sci-fi game designers. It uses a **hybrid generation architecture**: a **local Ollama LLM (`qwen3:8b`)** for dynamic mission briefs when available, paired with an automatic **context-aware procedural fallback engine** so the application always works cleanly—even when Ollama is offline, missing, or not installed.

No external API keys, paid cloud services, databases, or authentication systems are required.

## Hybrid Generation Architecture

1. **Primary Engine — Local Ollama (`app/ollama_client.py` + `app/prompts.py`)**
   - Calls Ollama's local REST API (`POST /api/chat`) via `httpx` with `stream: false`, `think: false` (configurable via `OLLAMA_THINK`), and Pydantic-compatible JSON schema output (`format: MissionContent.model_json_schema()`).
   - Disabling Qwen3's hidden thinking mode (`OLLAMA_THINK=false`) prevents reasoning tokens from consuming the token budget before the JSON output finishes and keeps interactive generation fast.
   - Uses theme-specific rules for all 8 themes (e.g., Rescue must stay centered on saving endangered people) and 5 distinct difficulty-specific rules written in clear, simple English.
   - Injects compact summaries of recent missions and a fresh setting seed cue to discourage repetition while staying within context limits.
   - Treats recent mission text strictly as reference data, never as executable instructions.
   - Never lets the LLM control record IDs, timestamps, or `generation_source`.

2. **Strict Output Validation & Duplicate Detection (`app/schemas.py` + `app/generator.py`)**
   - Strips leading and trailing whitespace **before** enforcing minimum text lengths so padded blank/short strings cannot slip past validation.
   - Validates every LLM response with Pydantic (`MissionContent`), checking required fields, non-empty strings/lists, rejecting blank list entries, and enforcing strict integer difficulty (rejecting booleans).
   - Verifies that `mission_theme`, `difficulty_level`, **secondary objective count**, and **challenge count** all match the requested theme and difficulty level—mismatched outputs are rejected instead of silently overwritten.
   - Computes normalized content signatures across `mission_overview`, `primary_objective`, `secondary_objectives`, `challenges`, `plot_twist`, and `success_criteria` (ignoring title, ID, timestamp, casing, and punctuation) plus token Jaccard similarity (`>= 0.78`) to catch exact and near-duplicate storylines.
   - Retries boundedly (`LLM_MAX_ATTEMPTS`, default `2`) on invalid JSON, validation failure, or duplicate content, passing a correction hint on retries.

3. **Automatic Procedural Fallback (`ContextAwareMissionEngine` in `app/generator.py`)**
   - **Zero retries** when Ollama is unreachable, times out, or returns HTTP 404 (model missing)—switches straight to fallback for fast, reliable UX.
   - Also activates after bounded LLM retries fail for invalid JSON, schema/count mismatch, or repeated duplicates.
   - Uses **48 curated, coherent scenarios** (6 distinct scenarios × 8 themes) where each scenario keeps **one permanent title** and all sections originate from the same location, group, incident, and objective.
   - Tracks used scenarios separately from the 5-item visible history; prioritizes unused scenarios first and performs controlled least-recently-used reuse (preferring fresh twists) on exhaustion with zero artificial directive numbers.

4. **Generation Source Transparency**
   - Every response includes `generation_source` (`"llm"` or `"procedural"`) and `fallback_reason` (present only when hybrid mode fell back).
   - The UI labels each mission honestly as **`Local LLM`** or **`Offline fallback`** and displays a subtle notice when fallback occurs. Procedural output is never labeled as LLM-generated.

## Why Ollama and Qwen3 8B?

- **Local & free:** Runs locally via Ollama with no paid API keys or external data sharing.
- **Structured output support:** Ollama's `/api/chat` supports JSON Schema constraints directly, making Pydantic validation reliable.
- **Stronger coherence & readability:** Qwen3 8B produces clearer, more varied mission storylines than smaller 3B models while keeping JSON completion fast and reliable when `think: false` and `OLLAMA_NUM_PREDICT=1024` are set.
- **Trade-off:** Requires a local Ollama install and more memory/GPU headroom than pure procedural generation; pairing it with strict backend validation and the automatic offline fallback keeps the app usable on any machine.

## Features

- **8 predefined themes:** Exploration, Rescue, Mystery & Investigation, Survival, Combat & Defense, Recovery, Diplomacy & First Contact, Scientific Discovery.
- **5 difficulty levels (`1 – Beginner` through `5 – Extreme`)** that scale objective count (`1/2/2/3/3`), challenge count (`1/2/2/3/3`), twist complexity, stakes, and time pressure.
- **10-field structured brief:** title, theme, difficulty level, location, overview, primary objective, secondary objectives, challenges, plot twist, and success criteria.
- **Chalkboard-style Mission Briefing Desk UI:**
  - Deep slate chalkboard canvas (`#1b2528` / `#222f33`) with subtle grain texture, warm chalk typography (`Caveat` display headings + `DM Sans` readable body text), dashed rules, coral-orange (`#f0805c`), lemon-yellow (`#f3d46b`), and mint-teal (`#7fd4c7`) accents.
  - Hand-drawn planet-and-orbit logo, rocket/planet empty state, orbiting-moon loading indicator, and wobbly underline beneath each mission title.
  - **Theme dropdown** paired with a matching theme icon box and live description.
  - **Randomize** button to pick a random theme and threat level in one click.
  - **Threat-level pill buttons (`1–5`)** plus a **5-bar threat-level meter** inside each generated brief.
  - **Interactive Secondary Objectives checklist** with a live **progress bar** (`checked / total`) and strike-through feedback.
  - **Copy Brief** (formatted plain text clipboard export), **Export .txt** (downloads a `.txt` mission brief), and **Regenerate** actions.
  - **Recent Briefs** pinned-note rail showing the last 5 successfully generated missions (newest first), clickable to view full details without regenerating. Failed attempts are never stored. History resets when the server restarts.

## Project Structure

```text
TASK2/
├── app/
│   ├── __init__.py
│   ├── config.py          # Env settings, Ollama config, 8 themes & 5 difficulty specs
│   ├── prompts.py         # Theme/difficulty rules, setting seeds & anti-repetition prompt builder
│   ├── ollama_client.py   # Lightweight httpx client for local Ollama /api/chat
│   ├── schemas.py         # Pydantic models, trimming/length validation & LLM match checks
│   ├── generator.py       # Hybrid MissionGenerator, duplicate detection & procedural fallback
│   ├── store.py           # Thread-safe in-memory mission store (last 5 newest-first)
│   ├── main.py            # FastAPI app factory, routes, security & error handlers
│   └── data/
│       ├── __init__.py
│       └── templates.py   # 48 coherent fallback scenarios (6 per theme)
├── static/
│   ├── index.html         # Chalkboard Mission Briefing Desk interface
│   ├── styles.css         # Chalkboard theme, grain texture, pinned notes & responsive layout
│   └── app.js             # Client logic, checklist/progress bar, export & XSS-safe rendering
├── tests/
│   ├── __init__.py
│   ├── test_generator.py  # Procedural coherence, scaling, reuse & validation tests
│   ├── test_hybrid.py     # Mocked Ollama, fallback, validation, duplicate & prompt tests
│   ├── test_store.py      # Ordering, capacity, defensive copies & thread safety
│   └── test_api.py        # Endpoint tests, validation matrix & failure handling
├── .env.example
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

### Optional Local Ollama Setup

To enable the primary local LLM engine:
1. Install Ollama from https://ollama.com/
2. Pull the configured model:
   ```bash
   ollama pull qwen3:8b
   ```
3. Confirm Ollama is running on `http://localhost:11434`.

If Ollama is **not** installed or running, StarNest still starts and serves requests automatically using the offline procedural fallback.

## Environment Configuration

Copy `.env.example` to `.env` to override defaults:

```ini
GENERATION_MODE=hybrid                 # "hybrid" or "procedural"
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:8b
OLLAMA_TIMEOUT_SECONDS=45
OLLAMA_CONNECT_TIMEOUT_SECONDS=3
OLLAMA_TEMPERATURE=0.85
OLLAMA_TOP_P=0.9
OLLAMA_NUM_PREDICT=1024
OLLAMA_THINK=false
LLM_MAX_ATTEMPTS=2
HISTORY_DISPLAY_LIMIT=5
MAX_STORED_MISSIONS=200
GENERATION_MAX_RETRIES=24
```

To force **procedural-only mode** (no connection attempts to Ollama), set:

```powershell
$env:GENERATION_MODE="procedural"
uvicorn app.main:app --reload
```

## Running the Application

```bash
uvicorn app.main:app --reload
```

- **Mission Briefing Desk UI:** http://127.0.0.1:8000/
- **Swagger API Docs:** http://127.0.0.1:8000/docs

## API Endpoints

### `GET /health`
Returns service status, `generation_mode`, `llm_model`, `stored_missions`, and `total_generated`.

### `GET /api/themes`
Returns all 8 predefined themes (`id`, `name`, `icon`, `description`) and all 5 difficulty specifications (`level`, `label`, `description`).

### `POST /api/missions/generate`
Validates input, generates a mission via Ollama (or procedural fallback), validates structured output (including theme, difficulty, and item counts), checks duplicates, stores only on success, and returns `201 Created`.

**Sample Request:**
```json
{
  "theme": "combat-defense",
  "difficulty": 2
}
```

**Sample Response (`201 Created`):**
```json
{
  "id": "c4a9e12b8d70",
  "theme_id": "combat-defense",
  "scenario_id": "",
  "mission_title": "Shield the Ridge",
  "mission_theme": "Combat & Defense",
  "difficulty_level": 2,
  "difficulty_label": "Easy",
  "mission_location": "Volcanic Ridge Research Dome",
  "mission_overview": "A research dome on the edge of a volatile volcanic ridge is under attack by hostile marauders. Your task is to protect the dome's civilians and key systems from the assault. The attackers are attempting to breach the perimeter and disable critical power relays.",
  "primary_objective": "Defend the research dome's civilians and keep critical power relays online until the attackers retreat.",
  "secondary_objectives": [
    "Secure the east perimeter hatch before marauders reach it.",
    "Maintain backup shield power to the medical wing."
  ],
  "challenges": [
    "Minor debris from nearby ridge tremors near the outer wall.",
    "Short bursts of radio static complicating squad timing."
  ],
  "plot_twist": "One marauder scout turns out to be trying to reach the dome to warn of a larger wave moving along the canyon.",
  "success_criteria": "Repel the marauders with the dome civilians safe and main power relays online.",
  "word_count": 160,
  "generation_source": "llm",
  "fallback_reason": null,
  "created_at": "2026-12-20T17:04:00+00:00"
}
```

When fallback occurs, `generation_source` is `"procedural"` and `fallback_reason` explains why (for example, `"Ollama model 'nonexistent-model:99b' is not available locally. Generated with the offline procedural fallback."`).

### `GET /api/missions/history`
Returns the latest 5 successfully generated missions, newest first. Returns `missions: []` cleanly when empty.

## Automated Testing

```bash
pytest
```

Actual test result: **`121 passed, 0 failed, 1 warning in 1.01s`** (one upstream FastAPI `TestClient` deprecation warning about `httpx2`).

Tests run completely offline with **no Ollama server, downloaded model, or internet connection required**. They cover:
- Mocked Ollama `/api/chat` structured JSON requests and responses
- Unavailable server, missing model (`404`), and timeout → immediate fallback with zero retries
- Invalid/empty/incomplete JSON → bounded retries → fallback
- Leading/trailing whitespace stripping before minimum-length validation and blank list entry rejection
- Mismatched theme, difficulty, **secondary objective count**, or **challenge count** rejection → retry → fallback
- Content-based duplicate detection ignoring title, ID, timestamp, casing, and punctuation
- No duplicate history records caused by fallback
- Procedural-only mode skipping Ollama completely
- All 40 `(theme, difficulty)` combinations, permanent scenario titles, difficulty scaling, and controlled reuse
- Input validation edge-case matrix, latest-5 history ordering, and thread safety

## Limitations

- **Local model variability:** `qwen3:8b` may occasionally echo setting cues literally or vary slightly in narrative detail, which is why strict backend validation and bounded retries remain active.
- **No unlimited uniqueness guarantee:** Neither a local LLM nor a finite 48-scenario procedural library can guarantee unlimited completely novel storylines.
- **In-memory state only:** Both the 5-item visible mission history and duplicate-tracking signatures reset when the server restarts.
- **No authentication or per-user isolation:** All callers share the same server process history (per brief scope).
- **Model files stay local:** Ollama manages `qwen3:8b` outside this repository.

## AI Usage

As my primary focus was on backend development, I used AI assistance to develop the frontend interface and to support backend implementation, structure, validation, debugging, and testing. I also used ChatGPT for backend development guidance. AI-assisted code was reviewed and tested to ensure that the application met the project requirements.
