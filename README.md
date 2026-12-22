# ci-python-app

![CI](https://github.com/natanisaivaibhav56-eng/ci-python-app/actions/workflows/ci.yml/badge.svg)

A tiny Flask API used to learn **Continuous Integration (CI) with GitHub Actions**.

| Endpoint | Example | Response |
|---|---|---|
| `GET /health` | `/health` | `{"status": "ok"}` |
| `GET /add` | `/add?a=1.5&b=2` | `{"result": 3.5}` |

## Run it locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

ruff check .          # lint
ruff format --check . # formatting
pytest --cov=app      # tests + coverage
python -m app.main    # start the API on http://localhost:8080
```

These are the **same commands the pipeline runs**. That is the main idea of CI: if it passes on your laptop, it should pass in CI, and CI makes sure nobody skips it.

## The pipeline

```
push / pull request
        │
        ▼
   ┌─────────┐      ┌──────────────────────────────┐
   │  lint   │ ───► │ test (3.10 │ 3.11 │ 3.12)    │ ──► coverage-report artifact
   └─────────┘      └──────────────────────────────┘
```

See [LEARNING.md](LEARNING.md) for how it works and hands-on exercises.
