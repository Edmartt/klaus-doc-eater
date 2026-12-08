from fastapi import FastAPI

from config import Settings
from src.starter import start_instances


def create_app() -> FastAPI:
    app = FastAPI()
    settings = Settings() # type: ignore[call-arg]
    router = start_instances(settings=settings)

    app.include_router(router, prefix="/api/v1")

    return app
