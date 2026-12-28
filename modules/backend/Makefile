.DEFAULT_GOAL := help

UV ?= uv

.PHONY: help lock sync run-app-server lint format test

help:
	@echo "make lock           Generate or update uv.lock"
	@echo "make sync           Install dependencies from the lockfile"
	@echo "make runserver      Start the application API server"
	@echo "make lint           Run Ruff lint and formatting checks"
	@echo "make format         Format Python files"
	@echo "make test           Run pytest"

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
