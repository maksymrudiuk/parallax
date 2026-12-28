from litestar import Litestar

from apps.core.routes import health
from settings import settings

app = Litestar(
    route_handlers=[health],
    debug=settings.debug,
)
