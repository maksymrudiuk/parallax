from litestar import Litestar
from litestar.di import Provide

from apps.core.db.dependencies import database_lifespan, provide_db_session
from apps.core.routes import health
from settings import settings

app = Litestar(
    route_handlers=[health],
    dependencies={"db_session": Provide(provide_db_session)},
    lifespan=[database_lifespan],
    debug=settings.debug,
)
