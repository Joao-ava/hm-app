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
cp .env.example .env
uv sync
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
