# Summative-Lab-Flask-SQLAlchemy-Workout-Application-Backend

# Workout API (Flask + SQLAlchemy + Marshmallow)

A backend API for personal trainers to track workouts and exercises with sets/reps/duration.

## Features
- Workouts ↔ Exercises via association object
- Validations at DB, model, and schema layers
- REST endpoints for common tasks
- Migrations + seed script

## Tech & Versions
- Python 3.8.13
- Flask 2.2.2, Flask-Migrate 3.1.0, Flask-SQLAlchemy 3.0.3
- Marshmallow 3.20.1
- SQLite

## Installation
```bash
pipenv install
pipenv shell
# If pip 25 breaks on Python 3.8:
python -m pip install "pip<25"
pipenv install
