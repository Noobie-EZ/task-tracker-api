# task-tracker-api

[Русский](#русский) · [English](#english)

---

## Русский

REST API для управления задачами. Создание задач, смена статуса, список с фильтрацией.

Python 3.12 + Flask, хранение в памяти.

### Установка

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Запуск

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8104 python -m task_tracker_api.app

# Windows
set PYTHONPATH=src && set APP_PORT=8104 && py -m task_tracker_api.app
```

### Эндпоинты

`POST /tasks` — создать задачу
```json
{"title": "Починить логин", "description": "не работает вход через Google"}
```

`PATCH /tasks/<id>` — сменить статус (`todo` → `in_progress` → `done`)
```json
{"status": "done"}
```

`GET /tasks` — список всех задач. Фильтр по статусу: `GET /tasks?status=done`

### Тесты

```bash
PYTHONPATH=src pytest checks -q
```

---

## English

Simple REST API for managing tasks. Create tasks, update their status, list them with optional status filter.

Python 3.12 + Flask, in-memory storage.

### Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Run

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8104 python -m task_tracker_api.app

# Windows
set PYTHONPATH=src && set APP_PORT=8104 && py -m task_tracker_api.app
```

### Endpoints

`POST /tasks` — create a task
```json
{"title": "Fix login bug", "description": "users can't log in with Google"}
```

`PATCH /tasks/<id>` — update status (`todo` → `in_progress` → `done`)
```json
{"status": "done"}
```

`GET /tasks` — list all tasks. Filter by status: `GET /tasks?status=done`

### Tests

```bash
PYTHONPATH=src pytest checks -q
```
