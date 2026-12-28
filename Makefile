.DEFAULT_GOAL := help

COMPOSE := docker compose -f compose/local.yaml
APP := $(COMPOSE) exec app
BACKEND := modules/backend

.PHONY: help up build down ps logs shell config verify namespace lock sync run-app-server lint format test

help:
	@echo "make up           Build and start the development environment"
	@echo "make build        Build the local Docker images"
	@echo "make down         Stop and remove containers (preserve data)"
	@echo "make ps           Show service status"
	@echo "make logs         Follow service logs"
	@echo "make shell        Enter the app container"
	@echo "make config       Validate Docker Compose configuration"
	@echo "make verify       Check PostgreSQL, Temporal and S3 connectivity"
	@echo "make namespace    Ensure the Temporal default namespace exists"
	@echo "make lock         Generate or update uv.lock locally"
	@echo "make sync         Install dependencies from the lockfile"
	@echo "make run-app-server Start the application API server"
	@echo "make lint         Run Ruff lint and formatting checks"
	@echo "make format       Format Python files"
	@echo "make test         Run pytest"

up: build
	$(COMPOSE) up -d --no-build --wait
	$(COMPOSE) exec -T temporal-server /etc/temporal/boot/namespace.sh

build: $(BACKEND)/uv.lock
	$(COMPOSE) build

$(BACKEND)/uv.lock:
	$(MAKE) -C $(BACKEND) lock

down:
	$(COMPOSE) down

ps:
	$(COMPOSE) ps -a

logs:
	$(COMPOSE) logs -f

shell:
	$(APP) sh

config:
	$(COMPOSE) config --quiet

verify:
	$(COMPOSE) exec -T postgres psql -U parallax -d parallax -v ON_ERROR_STOP=1 -Atc "SELECT 1 FROM pg_extension WHERE extname = 'vector';" | grep -qx 1
	$(COMPOSE) exec -T postgres psql -U parallax -d temporal_main -v ON_ERROR_STOP=1 -Atc "SELECT 1 FROM schema_version LIMIT 1;" | grep -qx 1
	$(COMPOSE) exec -T postgres psql -U parallax -d temporal_visibility -v ON_ERROR_STOP=1 -Atc "SELECT 1 FROM schema_version LIMIT 1;" | grep -qx 1
	$(COMPOSE) exec -T temporal-server temporal operator namespace describe --address 127.0.0.1:7233 --namespace default
	$(COMPOSE) exec -T app python -c 'import boto3, os; print(boto3.client("s3", endpoint_url=os.environ["AWS_ENDPOINT_URL"]).list_buckets()["Buckets"])'

namespace:
	$(COMPOSE) exec -T temporal-server /etc/temporal/boot/namespace.sh

lock:
	$(MAKE) -C $(BACKEND) lock

sync run-app-server lint format test:
	$(APP) make $@
