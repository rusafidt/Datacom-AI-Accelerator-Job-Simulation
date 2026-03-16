# Task 2: Kudos System Prototype

## Overview

This task converts a vague product request into an approved specification and a working prototype for an internal employee-recognition feature.

## Deliverables

- `SPECIFICATION.md`
- `app.py`
- `kudos_service.py`
- `test_kudos_service.py`
- `submission.md`

## Feature Scope

- Employee-to-employee kudos submission
- Public dashboard feed of recent visible kudos
- Admin moderation for hiding or deleting inappropriate entries
- SQLite persistence using an `is_visible` moderation flag

## Run

```powershell
cd "Task 2"
python app.py
```

Open `http://127.0.0.1:8000`.

## Test

```powershell
cd "Task 2"
python -m unittest test_kudos_service.py
```
