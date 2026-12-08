from fastapi import APIRouter

from src.adapters.http.handlers import LLMChatHandler


class HTTPRoutes:

    def __init__(self, handler: LLMChatHandler) -> None:
        self.handler = handler


    def build_router(self) -> APIRouter:
        api_router = APIRouter()
        api_router.add_api_route("/content", self.handler.post, methods=["POST"], responses={
        502: {"description": "LLM provider error"},
        503: {"description": "LLM not available"},
    })
        return api_router
