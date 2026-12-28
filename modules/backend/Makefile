.DEFAULT_GOAL := help

UV ?= uv

.PHONY: help lock sync run_app_server lint format test db_revision db_migrate db_current db_history db_downgrade

help:
	@echo "make lock                       Generate or update uv.lock"
	@echo "make sync                       Install dependencies from the lockfile"
	@echo "make run_app_server             Start the application API server"
	@echo "make lint                       Run Ruff lint and formatting checks"
	@echo "make format                     Format Python files"
	@echo "make test                       Run pytest"
	@echo "make db_revision name=...       Generate a migration"
	@echo "make db_migrate                 Apply migrations to head"
	@echo "make db_current                 Show the current database revision"
	@echo "make db_history                 Show migration history"
	@echo "make db_downgrade revision=...  Downgrade to a specific revision"

lock:
	$(UV) lock --python 3.12

sync:
	$(UV) sync --locked

run_app_server:
	uvicorn main:app --app-dir src --host 0.0.0.0 --port 8000 --reload --reload-dir src

lint:
	ruff check .
	ruff format --check .

format:
	ruff format .

test:
	pytest

db_revision:
	@test -n "$(strip $(name))" || { echo "Usage: make db_revision name=<migration_name>" >&2; exit 1; }
	alembic revision --autogenerate -m "$(name)"

db_migrate:
	alembic upgrade head

db_current:
	alembic current

db_history:
	alembic history

db_downgrade:
	@test -n "$(strip $(revision))" || { echo "Usage: make db_downgrade revision=<revision>" >&2; exit 1; }
	alembic downgrade "$(revision)"
