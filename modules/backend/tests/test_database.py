import pytest
from litestar import Litestar, get
from litestar.di import NamedDependency, Provide
from litestar.status_codes import HTTP_200_OK
from litestar.testing import TestClient
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from apps.core.db.dependencies import database_lifespan, provide_db_session


@get("/database-check")
async def database_check(db_session: NamedDependency[AsyncSession]) -> dict[str, int]:
    return {"result": await db_session.scalar(text("SELECT 1"))}


@pytest.mark.config
def test_database_session() -> None:
    app = Litestar(
        route_handlers=[database_check],
        dependencies={"db_session": Provide(provide_db_session)},
        lifespan=[database_lifespan],
    )

    with TestClient(app=app) as client:
        response = client.get("/database-check")

    assert response.status_code == HTTP_200_OK
    assert response.json() == {"result": 1}
