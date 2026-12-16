from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import Settings
from src.starter import start_instances


def create_app() -> FastAPI:
    app = FastAPI()
    settings = Settings() # type: ignore[call-arg]
    router = start_instances(settings=settings)

    app.include_router(router, prefix="/api/v1")
    app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:5173"], allow_methods=["POST"], allow_headers="*")

    return app
