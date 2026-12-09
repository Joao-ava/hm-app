# hm-app
Aplicação simples para treinar criação e integração de modelos de ML

## Install

```sh
uv sync
```

## Run

```sh
uv run fastapi dev src/hm_app/app.py
```

# Lint

```sh
uv run ruff check . --fix
uv run ruff format .
```

# Tests

```sh
uv run pytest
```
