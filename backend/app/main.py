from fastapi import FastAPI

from app.core.config import settings
from app.routers.events import router as events_router
from app.routers.health import router as health_router
from app.routers.objects import router as objects_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router)
app.include_router(objects_router)
app.include_router(events_router)
