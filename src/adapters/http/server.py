from fastapi import APIRouter

from src.adapters.http.handlers.chat_handler import LLMChatHandler
from src.adapters.http.handlers.uploads_handler import DocumentUploadHandler


class HTTPRoutes:

    def __init__(self, chat_handler: LLMChatHandler, upload_handler: DocumentUploadHandler) -> None:
        self.handler = chat_handler
        self.upload_handler = upload_handler


    def build_router(self) -> APIRouter:
        api_router = APIRouter()

        api_router.add_api_route("/content", self.handler.post, methods=["POST"], responses={
        502: {"description": "LLM provider error"},
        503: {"description": "LLM not available"},
        })

        api_router.add_api_route("/documents", self.upload_handler.upload_document, methods=["POST"], responses={201:{"description": "Document uploaded successfully"}, 400:{"description": "filename is required"} ,415:{"description":"file type not allowed"}, 500:{"description": "error while reading file or saving file"}})
        return api_router
