# Autonomous Space Debris Avoidance Engine

Starter implementation aligned with the proposed C4 architecture:

- `backend/`: FastAPI services for TLE ingestion, SGP4 propagation, conjunction detection, and maneuver planning.
- `frontend/`: lightweight CesiumJS dashboard shell.
- `infra/`: local docker-compose stack.

## Python version

Use Python `3.12` or `3.13` for the smoothest local setup.

If you use Python `3.14`, some packages may try to build from source and require Visual C++ Build Tools.

## Quick start (backend, local venv)

```bash
cd backend
py -3.12 -m venv .venv
.venv\\Scripts\\activate


pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Quick start (backend, Docker)

From repo root:

```bash
docker compose -f infra/docker-compose.yml up
```

## Quick start (frontend)

Serve `frontend/` with any static server (for example `python -m http.server 5173`) and open `http://127.0.0.1:5173`.

## API endpoints (initial)

- `GET /health`
- `POST /api/v1/tle/ingest`
- `POST /api/v1/propagate`
- `POST /api/v1/conjunctions`
- `POST /api/v1/maneuvers/plan`

## Notes

This scaffold is intentionally deterministic for MVP development and testing. The RL planner is represented by a pluggable strategy class with a deterministic fallback policy.
