.DEFAULT_GOAL := help

UV ?= uv

.PHONY: help lock sync runserver lint format test dbrevision dbmigrate dbcurrent dbhistory dbdowngrade

help:
	@echo "make lock           Generate or update uv.lock"
	@echo "make sync           Install dependencies from the lockfile"
	@echo "make runserver      Start the application API server"
	@echo "make lint           Run Ruff lint and formatting checks"
	@echo "make format         Format Python files"
	@echo "make test           Run pytest"
	@echo "make dbrevision name=...       Generate a migration"
	@echo "make dbmigrate                Apply migrations to head"
	@echo "make dbcurrent                Show the current database revision"
	@echo "make dbhistory                Show migration history"
	@echo "make dbdowngrade revision=... Downgrade to a specific revision"

lock:
	$(UV) lock --python 3.12

sync:
	$(UV) sync --locked

runserver:
	uvicorn main:app --app-dir src --host 0.0.0.0 --port 8000 --reload --reload-dir src

lint:
	ruff check .
	ruff format --check .

format:
	ruff format .

test:
	pytest

dbrevision:
	@test -n "$(strip $(name))" || { echo "Usage: make dbrevision name=<migration_name>" >&2; exit 1; }
	alembic revision --autogenerate -m "$(name)"

dbmigrate:
	alembic upgrade head

dbcurrent:
	alembic current

dbhistory:
	alembic history

dbdowngrade:
	@test -n "$(strip $(revision))" || { echo "Usage: make dbdowngrade revision=<revision>" >&2; exit 1; }
	alembic downgrade "$(revision)"
