from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from litestar import Litestar
from litestar.datastructures import State
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from apps.core.db.engine import create_engine, create_session_factory
from settings import get_database_settings


@asynccontextmanager
async def database_lifespan(app: Litestar) -> AsyncIterator[None]:
    engine = create_engine(get_database_settings())
    try:
        app.state.db_session_factory = create_session_factory(engine)
        yield
    finally:
        await engine.dispose()


async def provide_db_session(state: State) -> AsyncIterator[AsyncSession]:
    session_factory: async_sessionmaker[AsyncSession] = state.db_session_factory
    async with session_factory() as session:
        yield session
