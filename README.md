# Запуск
`uv venv`

`source .venv/bin/activate`

`cp .env.example .env`

### Задать перменные в .env
`alembic upgrade head`

`fastapi dev main.py`



# Alembic

Чтобы сделать миграцию 
`alembic revision --autogenerate --rev-id 1 -m "comment"`
--rev-id кастомный id миграции

Чтобы применить миграцию
`alembic upgrade head`