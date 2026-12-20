# StarNest – AI Mission Studio

StarNest is a lightweight mission brief generator built for sci-fi game designers. It uses a **hybrid generation architecture**: a **local Ollama LLM (`qwen3:8b`)** for dynamic mission briefs when available, paired with an automatic **context-aware procedural fallback engine** so the application always works cleanly—even when Ollama is offline, missing, or not installed.

No external API keys, paid cloud services, databases, or authentication systems are required.

## Hybrid Generation Architecture

1. **Primary Engine — Local Ollama (`app/ollama_client.py` + `app/prompts.py`)**
   - Calls Ollama's local REST API (`POST /api/chat`) via `httpx` with `stream: false` and Pydantic-compatible JSON schema output (`format: MissionContent.model_json_schema()`).
   - Uses theme-specific rules for all 8 themes (e.g., Rescue must stay centered on saving endangered people) and 5 distinct difficulty-specific rules.
   - Injects compact summaries of recent missions and a fresh setting seed cue to discourage repetition with small 3B models while staying within context limits.
   - Treats recent mission text strictly as reference data, never as executable instructions.
   - Never lets the LLM control record IDs, timestamps, or `generation_source`.

2. **Strict Output Validation & Duplicate Detection (`app/schemas.py` + `app/generator.py`)**
   - Validates every LLM response with Pydantic (`MissionContent`), checking required fields, non-empty strings/lists, and strict integer difficulty (rejecting booleans).
   - Verifies that `mission_theme` and `difficulty_level` **actually match** the user's request—mismatched outputs are rejected instead of silently overwritten.
   - Computes normalized content signatures across `mission_overview`, `primary_objective`, `secondary_objectives`, `challenges`, `plot_twist`, and `success_criteria` (ignoring title, ID, timestamp, casing, and punctuation) plus token Jaccard similarity (`>= 0.78`) to catch exact and near-duplicate storylines.
   - Retries boundedly (`LLM_MAX_ATTEMPTS`, default `2`) on invalid JSON, validation failure, or duplicate content.

3. **Automatic Procedural Fallback (`ContextAwareMissionEngine` in `app/generator.py`)**
   - **Zero retries** when Ollama is unreachable, times out, or returns HTTP 404 (model missing)—switches straight to fallback for fast, reliable UX.
   - Also activates after bounded LLM retries fail for invalid JSON, schema mismatch, or repeated duplicates.
   - Uses **48 curated, coherent scenarios** (6 distinct scenarios × 8 themes) where each scenario keeps **one permanent title** and all sections originate from the same location, group, incident, and objective.
   - Tracks used scenarios separately from the 5-item visible history; prioritizes unused scenarios first and performs controlled least-recently-used reuse (preferring fresh twists) on exhaustion with zero artificial `"Directive 1"` labels.

4. **Source Transparency**
   - Every response includes `generation_source` (`"llm"` or `"procedural"`) and `fallback_reason` (present only when hybrid mode fell back).
   - The UI labels each mission honestly as **AI-generated** or **Offline fallback** and displays a subtle notice when fallback occurs. Procedural output is never labeled as LLM-generated.

## Why Ollama and Qwen 2.5 3B?

- **Local & free:** Runs on a developer laptop (16 GB RAM, optional GPU acceleration) with no paid API keys or external data sharing.
- **Structured output support:** Ollama's `/api/chat` supports JSON Schema constraints directly, making Pydantic validation reliable.
- **Fast enough for interactive use:** On GPU, Qwen 2.5 3B generated coherent 178–280 word structured briefs in ~5–6 seconds during local testing.
- **Trade-off:** A 3B model produces slightly less nuanced prose than large cloud models, can occasionally echo setting cue phrasing verbatim or drift slightly past 250 words, and still needs strict backend validation plus fallback reliability.

## Features

- **8 predefined themes:** Exploration, Rescue, Mystery & Investigation, Survival, Combat & Defense, Recovery, Diplomacy & First Contact, Scientific Discovery.
- **5 difficulty levels (`1 – Beginner` through `5 – Extreme`)** that scale objective count (`1/2/2/3/3`), challenge count (`1/2/2/3/3`), twist complexity, stakes, and time pressure.
- **10-field structured brief:** title, theme, difficulty level, location, overview, primary objective, secondary objectives, challenges, plot twist, and success criteria.
- **In-memory mission history:** stores and returns the latest 5 successfully generated missions (newest first). Failed attempts are never stored. History resets when the server restarts.
- **Clean Studio UI:** preserves the `#0B1120` / `#151E30` / `#8B5CF6` interface with `Mission Generator`, `Mission History`, and `About` views, loading state with disabled buttons, `Copy Mission`, `Regenerate Mission`, and honest generation-source badges.

## Project Structure

```text
TASK2/
├── app/
│   ├── __init__.py
│   ├── config.py          # Env settings, Ollama config, 8 themes & 5 difficulty specs
│   ├── prompts.py         # Theme/difficulty rules, setting seeds & anti-repetition prompt builder
│   ├── ollama_client.py   # Lightweight httpx client for local Ollama /api/chat
│   ├── schemas.py         # Pydantic models, request validation & LLM match checks
│   ├── generator.py       # Hybrid MissionGenerator, duplicate detection & procedural fallback
│   ├── store.py           # Thread-safe in-memory mission store (last 5 newest-first)
│   ├── main.py            # FastAPI app factory, routes, security & error handlers
│   └── data/
│       ├── __init__.py
│       └── templates.py   # 48 coherent fallback scenarios (6 per theme)
├── static/
│   ├── index.html         # Studio UI (Generator, History, About)
│   ├── styles.css         # Minimal dark studio palette + source badge styles
│   └── app.js             # Client state, loading/error states, XSS-safe DOM rendering
├── tests/
│   ├── __init__.py
│   ├── test_generator.py  # Procedural coherence, scaling, reuse & validation tests
│   ├── test_hybrid.py     # Mocked Ollama, fallback, duplicate & prompt tests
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
OLLAMA_NUM_PREDICT=650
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

- **Studio UI:** http://127.0.0.1:8000/
- **Swagger API Docs:** http://127.0.0.1:8000/docs

## API Endpoints

### `GET /health`
Returns service status, `generation_mode`, `llm_model`, `stored_missions`, and `total_generated`.

### `GET /api/themes`
Returns all 8 predefined themes (`id`, `name`, `icon`, `description`) and all 5 difficulty specifications (`level`, `label`, `description`).

### `POST /api/missions/generate`
Validates input, generates a mission via Ollama (or procedural fallback), validates structured output, checks duplicates, stores only on success, and returns `201 Created`.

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
  "id": "b7e2f4a19c03",
  "theme_id": "rescue",
  "scenario_id": "",
  "mission_title": "Ring Rendezvous",
  "mission_theme": "Rescue",
  "difficulty_level": 3,
  "difficulty_label": "Moderate",
  "mission_location": "Drifting Passenger Liner near Planetary Rings of Zephyria",
  "mission_overview": "Aboard the Zephyria Vessel, 24 crew members, 8 scientists, and 12 colonists are trapped after the ship's systems malfunction during a routine transit near the planetary rings of Zephyria. The ship is drifting dangerously and may be lost to the outer void. Your priority is to locate, stabilize, and evacuate all endangered personnel.",
  "primary_objective": "Find and safely transport all trapped individuals to a safe shipboard location for evacuation.",
  "secondary_objectives": [
    "Assist in repairing life support systems to ensure continued safety during the evacuation process.",
    "Provide emergency medical care to injured or sick personnel."
  ],
  "challenges": [
    "Navigating through hazardous debris and unstable ring formations.",
    "Maintaining communication with the ship's distress beacon, which is intermittently functioning."
  ],
  "plot_twist": "Upon locating the primary objective, the team discovers that the Zephyria Vessel's malfunction is linked to a nearby unstable wormhole, posing a new and unexpected threat to their mission and the safety of the trapped personnel.",
  "success_criteria": "All endangered personnel are safely evacuated and the Zephyria Vessel's systems are stable enough for a controlled return to the ship's home orbit.",
  "word_count": 178,
  "generation_source": "llm",
  "fallback_reason": null,
  "created_at": "2026-12-20T10:13:45+00:00"
}
```

When fallback occurs, `generation_source` is `"procedural"` and `fallback_reason` explains why (for example, `"Ollama model 'nonexistent-model:99b' is not available locally. Generated with the offline procedural fallback."`).

### `GET /api/missions/history`
Returns the latest 5 successfully generated missions, newest first. Returns `missions: []` cleanly when empty.

## Automated Testing

```bash
pytest
```

All **119 automated tests** pass offline (`0.94s`) with **no Ollama server, downloaded model, or internet connection required**. They cover:
- Mocked Ollama `/api/chat` structured JSON requests and responses
- Unavailable server, missing model (`404`), and timeout → immediate fallback with zero retries
- Invalid/empty/incomplete JSON → bounded retries → fallback
- Mismatched theme or difficulty rejection (never silently overwritten)
- Content-based duplicate detection ignoring title, ID, timestamp, casing, and punctuation
- No duplicate history records caused by fallback
- Procedural-only mode skipping Ollama completely
- All 40 `(theme, difficulty)` combinations, permanent scenario titles, difficulty scaling, and controlled reuse
- Input validation edge-case matrix, latest-5 history ordering, and thread safety

## Limitations

- **Small local model quirks:** `qwen3:8b` may occasionally echo setting cues literally, slip slightly past 250 words (observed 178–280 words during live testing), or invent slightly dramatic tropes (e.g., a creature guarding a dome generator).
- **No unlimited uniqueness guarantee:** Neither a 3B LLM nor a finite 48-scenario procedural library can guarantee unlimited completely novel storylines.
- **In-memory state only:** Both the 5-item visible mission history and duplicate-tracking signatures reset when the server restarts.
- **No authentication or per-user isolation:** All callers share the same server process history (per brief scope).
- **Model files stay local:** Ollama manages `qwen3:8b` outside this repository.

## AI Usage

- **Tool used:** Antigravity (Google DeepMind coding assistant powered by Gemini).
- **Parts it assisted with:**
  - Designing and implementing the hybrid architecture (`app/prompts.py`, `app/ollama_client.py`, updates to `app/config.py`, `app/schemas.py`, `app/generator.py`, `app/main.py`, `.env.example`).
  - Adding the minimal `AI-generated` / `Offline fallback` transparency badges and fallback notice in `static/`.
  - Writing the offline mocked hybrid test suite (`tests/test_hybrid.py`) and updating existing tests and this README.
- **What was actually verified and adjusted:**
  - Ran the full Pytest suite (**119 / 119 passed**, `0.94s`) completely offline.
  - Caught a test-speed issue where unit tests without `mode="procedural"` attempted to contact `localhost:11434`; explicitly configured `mode="procedural"` on unit tests so the suite stays fast and offline.
  - Ran live integration tests against local Ollama (`http://localhost:11434`, `qwen3:8b`) generating 3 consecutive `rescue` / Difficulty `3` missions. Initial runs repeated `"Intrepid"`, `"Asteroid"`, and `"solar flare"`, so fresh setting seed cues were added to `app/prompts.py`. Re-testing produced 3 distinct storylines (*Volcanic Ridge Veto*, *Botanica Beacon*, *Ring Rendezvous*) in `5.10s–5.95s` each.
  - Verified live fallback against both an unreachable port (`localhost:11999`, `3.35s`) and a nonexistent model (`nonexistent-model:99b`, `2.26s`).
  - Fixed one assertion typo in `tests/test_hybrid.py` (`"never as executable instructions"`).
  - *(Candidate note: review and update this section before submitting to accurately reflect any additional checks or edits you make.)*
