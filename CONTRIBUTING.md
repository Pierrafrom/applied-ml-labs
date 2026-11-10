# Contributing

Group coursework: keep `main` working and the history readable.

## Setup

```bash
uv sync                      # create .venv from uv.lock
uv run pre-commit install    # ruff, mdformat, mypy, nbstripout before each commit
```

Fetch datasets as described in [`data/README.md`](data/README.md).

## Workflow

- One branch per task from `main`: `inl1/svm-tuning`, `inl2/dbscan-eps`. Lowercase English names.
- Commits are atomic and conventional: `type(scope): description` with types `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf`; the scope is the assignment (`inl1`).
- Decisions are logged in the assignment's `NOTES.md` in the same commit as the experiment they explain.
- Two people never edit the same notebook concurrently: notebook merges are painful. Split work by notebook or move shared logic to `src/applied_ml/`.

## Before pushing

```bash
uv run ruff check . && uv run ruff format --check .
uv run mypy src
uv run pytest
```

Code, comments and docs are in English. Never commit data files, secrets or notebook outputs.
