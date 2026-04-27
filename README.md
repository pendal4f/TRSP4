# TRSP4 — Контрольная работа №4 (FastAPI)

Реализовано:
- FastAPI-приложение с пользовательскими исключениями и валидацией данных.
- Alembic + миграции для сущности `Product` (создание таблицы и добавление `description NOT NULL`).
- Асинхронные модульные тесты для `/users` (pytest-asyncio + httpx.AsyncClient + ASGITransport + Faker).

## Установка

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Запуск приложения

```powershell
uvicorn app.main:app --reload
```

## Миграции (Alembic)

По умолчанию используется SQLite: `sqlite:///./app.db`.

```powershell
alembic upgrade head
```

## Проверка основной функциональности

### Users (in-memory)
- `POST /users` — создать пользователя
- `GET /users/{user_id}` — получить пользователя
- `DELETE /users/{user_id}` — удалить пользователя

### Demo/Validation
- `GET /demo/a` и `GET /demo/b` — демонстрация пользовательских ошибок
- `POST /validate-user` — проверка Pydantic-валидации (см. `app.schemas.ValidatedUser`)

## Тестирование

```powershell
pytest -q
```

