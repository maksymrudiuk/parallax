# Parallax

Parallax is a multimodal AI research assistant for space engineering, satellite systems, and Earth Observation.

It is a personal learning and portfolio project focused on practical AI engineering: document ingestion, multimodal retrieval, grounded responses, durable execution, and model evaluation. The initial knowledge base will use publicly available NASA, ESA, and USGS documentation.

## Project status

Parallax is in early development. The local development environment is ready and verified. The application foundation is ready and verified, including a Litestar health endpoint and typed configuration. The ingestion pipeline, retrieval system, and agent are not implemented yet.

## Technology stack

- **Application:** Python 3.12, Litestar, Pydantic Settings, SQLAlchemy 2.0, asyncpg, Alembic
- **AI:** PydanticAI, Docling
- **Data:** PostgreSQL 17, pgvector, Floci (local S3 emulator)
- **Workflow orchestration:** Temporal
- **Development:** uv, Docker Compose, Ruff, Pytest
- **Observability (planned):** Logfire

## Repository structure

```text
parallax/
├── modules/
│   ├── backend/
│   │   ├── src/
│   │   ├── tests/
│   │   ├── Makefile
│   │   ├── pyproject.toml
│   │   └── uv.lock
│   └── frontend/
├── compose/
├── Makefile
└── README.md
```

The backend is a self-contained Python project. The frontend module is reserved for the future chat interface.

## Local development

### Prerequisites

- Docker with Docker Compose
- uv
- Make
- Access to Python package repositories and Docker image registries

Run the following commands from the repository root:

```bash
make up
make ps
make verify
```

On the first build, `make up` generates `modules/backend/uv.lock` locally if it does not exist. The application image installs dependencies from the lockfile. Commit the generated lockfile to ensure reproducible builds.

Docker configuration lives in [compose/](compose/). The [backend module](modules/backend/) is the build context and is bind-mounted at `/app` in the application container. Its virtual environment is stored at `/opt/venv`.

The application container stays idle. Enter it from the repository root with `make shell`, then start the API server manually inside the container:

```bash
make run_app_server
```

The server listens on port 8000 with hot reload enabled. Open [http://localhost:8000/health](http://localhost:8000/health) to check that the application is running. The endpoint reports application liveness only; use `make verify` for infrastructure checks.

Set `APP_DEBUG=true` when debugging locally. Debug mode is disabled by default.

Temporal workers will also be started manually once implemented.

### Local services

| Service | Address |
| --- | --- |
| Application | `http://localhost:8000` (once the API is running) |
| PostgreSQL | `localhost:5432` |
| Temporal Server | `localhost:7233` |
| Temporal UI | [http://localhost:8080](http://localhost:8080) |
| Floci (S3) | `http://localhost:4566` |

PostgreSQL uses a single instance with three databases: `parallax`, `temporal_main`, and `temporal_visibility`. The image is built from the official PostgreSQL image with pgvector installed through the PostgreSQL package repository. Temporal schemas are initialized before the server starts, and `make up` ensures the `default` namespace exists.

PostgreSQL and Floci use persistent named volumes. All published ports are bound to localhost. The credentials in the Compose configuration are for local development only.

### Development commands

| Command | Description |
| --- | --- |
| `make help` | List available commands |
| `make up` | Build and start the environment |
| `make down` | Stop and remove containers, preserving data |
| `make build` | Build local Docker images |
| `make ps` | Show service status |
| `make logs` | Follow service logs |
| `make shell` | Open a shell in the application container |
| `make config` | Validate the Compose configuration |
| `make verify` | Verify PostgreSQL, Temporal, and S3 connectivity |
| `make namespace` | Ensure the Temporal default namespace exists |
| `make lock` | Generate or update the dependency lockfile |
| `make sync` | Install dependencies from the lockfile in the running container |
| `make lint` | Check code and formatting with Ruff |
| `make format` | Format Python code |
| `make test` | Run Pytest |

The root Makefile manages the infrastructure and forwards backend commands to the module's Makefile. Inside the application container (or an attached development container), use the backend Makefile directly:

```bash
make test
make lint
make run_app_server
```

Run `make lock` from the repository root to update the backend lockfile locally, or directly from `modules/backend/`.

When working with model providers later, set `OPENAI_API_KEY` and/or `ANTHROPIC_API_KEY` locally or in an untracked `.env` file. No model API keys are needed to start the infrastructure.

### Database migrations

The backend uses SQLAlchemy's async engine with the `asyncpg` driver. The database URL is supplied through `DATABASE_URL`. The application manages the engine during its lifespan and provides a separate session for each request. Services explicitly manage transaction boundaries; sessions are not committed automatically.

Alembic uses the shared declarative metadata. Migrations live in [modules/backend/migrations/](modules/backend/migrations/) and are run explicitly from the backend container.

```bash
make shell
```

Inside the container:

| Command | Description |
| --- | --- |
| `make db_revision name="create_documents"` | Generate a migration from model metadata |
| `make db_migrate` | Apply migrations up to head |
| `make db_current` | Show the current database revision |
| `make db_history` | Show migration history |
| `make db_downgrade revision="..."` | Downgrade to an explicit revision |

Review generated migrations before applying them. The first migration will be created when the first domain model is introduced.

### Temporal client

The Temporal Python client is configured through `TEMPORAL_ADDRESS` (required) and `TEMPORAL_NAMESPACE` (defaults to `default`). Compose provides `temporal-server:7233` as the address. The async client factory lives in `apps.core.temporal.client` and will be reused by the API and worker when workflows are introduced. The API does not connect to Temporal at startup yet.

The worker and its task queue will be configured with the first document ingestion workflow.

### Object storage client

The S3 client uses Boto3 and is configured through `AWS_DEFAULT_REGION` (required) and `AWS_ENDPOINT_URL` (optional). Compose points it to Floci at `http://floci:4566`. A custom endpoint uses path-style bucket addressing; without one, Boto3's regular endpoint resolution and addressing apply. Settings expose `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN` as optional fields. Boto3 uses its standard credential provider chain when explicit credentials are omitted. The secret key and session token use Pydantic's `SecretStr`.

The synchronous client factory lives in `apps.core.s3.client`. Bucket provisioning, object operations, and client lifecycle integration will be introduced with document management. Do not call blocking S3 operations directly from async handlers or activities.

### Configuration and health tests

Application and infrastructure configuration checks are marked with `config`. Run them inside the backend container with `pytest -m config` or skip them with `pytest -m "not config"`. The database, Temporal, and S3 configuration tests require their respective local services; settings tests do not. The S3 test lists buckets without creating or changing any objects. Run health endpoint checks with `pytest -m health`.

## Roadmap

- [x] Local development environment
- [x] Application foundation: Litestar, typed settings, health endpoint, and initial tests
- [x] Database foundation: async SQLAlchemy, session lifecycle, and Alembic
- [x] Temporal foundation: typed settings and Python client
- [ ] Object storage foundation: S3 client
- [ ] Document ingestion: PDF parsing, tables, images, OCR, and visual descriptions
- [ ] Multimodal RAG: semantic chunking, hybrid search, parent-child retrieval, and reranking
- [ ] Metadata, embedding, and artifact storage
- [ ] PydanticAI agent with typed retrieval tools, structured responses, and source citations
- [ ] Model routing, fallback, and token budgets
- [ ] Guardrails and prompt injection protection
- [ ] Durable ingestion and agent execution with Temporal
- [ ] Retrieval and answer evaluation, latency, and cost tracking
- [ ] Simple chat interface

## Engineering principles

- Start with a modular monolith and evolve it incrementally.
- Prefer simple, explicit solutions over premature abstractions.
- Treat retrieved documents as untrusted input.
- Keep answers grounded in verifiable sources.
- Introduce additional infrastructure only when there is a concrete need.

Raw satellite imagery processing, GIS, and PostGIS are outside the initial scope.
