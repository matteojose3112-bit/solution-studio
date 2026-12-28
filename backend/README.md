# Backend

Python API built with [FastAPI](https://fastapi.tiangolo.com/). The application serves the static frontend from the same origin.

## Run

From the repository root:

```bash
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies and launch:

```bash
python -m pip install -r backend/requirements.txt
uvicorn app.main:app --reload --app-dir backend
```

## Routes

- `GET /api/health`
- `GET /api/version`
- `GET /docs` — interactive API documentation

## Tests

Install test-only dependencies and Chromium, then run `pytest -ra` from the repository root:\n\n```bash\npython -m pip install -r backend/requirements-dev.txt\npython -m playwright install chromium\npytest -ra\n```\n\nThe suite includes API regressions and Playwright browser smoke tests for all five studios, synthetic file-picker flows, downloads, navigation, keyboard focus, form labels and responsive layouts. CI uploads the synthetic JUnit report as a seven-day artifact. Playwright is intentionally kept out of the production `requirements.txt`.
