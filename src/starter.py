from fastapi import APIRouter

from config import Settings
from src.adapters.http.handlers.chat_handler import LLMChatHandler
from src.adapters.http.handlers.uploads_handler import DocumentUploadHandler
from src.adapters.http.server import HTTPRoutes
from src.adapters.llm.ollama.client import OllamaClient
from src.adapters.storage.local_storage import LocalStorage
from src.core.application.file_storage.upload_service import UploadDocument
from src.core.application.llm_service import ChatService


def start_instances(settings: Settings) -> APIRouter:

    llm_client = OllamaClient(settings.llm_model, settings.llm_endpoint, settings.system_prompt)
    doc_saver = LocalStorage(settings.assets_path)

    chat_service = ChatService(llm_client)
    upload_service = UploadDocument(doc_saver)

    chat_handler = LLMChatHandler(chat_service)
    upload_handler = DocumentUploadHandler(upload_service)

    router = HTTPRoutes(chat_handler, upload_handler)

    
    return router.build_router()
