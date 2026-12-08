from fastapi import APIRouter

from config import Settings
from src.adapters.http.handlers import LLMChatHandler
from src.adapters.http.server import HTTPRoutes
from src.adapters.llm.ollama.client import OllamaClient
from src.core.application.llm_service import ChatService


def start_instances(settings: Settings) -> APIRouter:

    llm_client = OllamaClient(settings.llm_model, settings.llm_endpoint, settings.system_prompt)

    chat_service = ChatService(llm_client)

    handler = LLMChatHandler(chat_service)

    router = HTTPRoutes(handler)
    
    return router.build_router()
