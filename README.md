# hm-app
Aplicação simples para treinar criação e integração de modelos de ML

## Data

Os dados estão divididos nas seguintes tabelas.

```mermaid
erDiagram
  CUSTOMERS ||--o{ TRANSACTIONS : purchases
  ARTICLES  ||--o{ TRANSACTIONS : bought_in
```

## Install

```sh
uv sync
cp .env.example .env
uv run alembic upgrade head
uv run hm-import
```

## Run

```sh
uv run fastapi dev src/hm_app/app.py
```

## Lint

```sh
uv run ruff check . --fix
uv run ruff format .
```

## Tests

```sh
uv run pytest
```
