# Parallax

Parallax is a multimodal AI research assistant for space engineering, satellite systems, and Earth Observation.

It is a personal learning and portfolio project focused on practical AI engineering: document ingestion, multimodal retrieval, grounded responses, durable execution, and model evaluation. The initial knowledge base will use publicly available NASA, ESA, and USGS documentation.

## Project status

Parallax is in early development. The local development environment is ready and verified. The API, ingestion pipeline, retrieval system, and agent are not implemented yet.

## Technology stack

- **Application:** Python 3.12, Litestar, SQLAlchemy 2.0, asyncpg, Alembic
- **AI:** PydanticAI, Docling
- **Data:** PostgreSQL 17, pgvector, Floci (local S3 emulator)
- **Workflow orchestration:** Temporal
- **Development:** uv, Docker Compose, Ruff, Pytest
- **Observability (planned):** Logfire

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

On the first build, `make up` generates `uv.lock` locally if it does not exist. The application image installs dependencies from the lockfile. Commit the generated lockfile to ensure reproducible builds.

Docker configuration lives in [compose/](compose/). The application source is bind-mounted at `/app`, and its virtual environment is stored inside the container at `/opt/venv`.

The application container stays idle. The API and Temporal workers will be started manually once implemented.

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
| `make test` | Run Pytest once tests are available |

When working with model providers later, set `OPENAI_API_KEY` and/or `ANTHROPIC_API_KEY` locally or in an untracked `.env` file. No model API keys are needed to start the infrastructure.

## Roadmap

- [x] Local development environment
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
