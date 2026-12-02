# modern-python-week1

Week 1: Modern Python and typed APIs.

- uv for packages and Python versions
- Python 3.14 / 3.15 (frozendict, lazy imports)
- Ruff for linting and formatting
- pre-commit hook that runs Ruff before every commit

## Setup
```
uv python install 3.15
uv sync
uv run pre-commit install
```

## Run
```
uv run python main.py
uv run python explore_315.py
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
```
