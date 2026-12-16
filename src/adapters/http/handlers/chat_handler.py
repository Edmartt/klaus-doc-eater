import logging

from fastapi.responses import JSONResponse, StreamingResponse

from src.adapters.http.dtos.request import ClientBodyRequest
from src.core.application.llm_service import ChatService
from src.core.errors.errors import LLMUnavailableError, LLMUpstreamError


class LLMChatHandler:

    def __init__(self, llm_client_service: ChatService) -> None:
        self.llm_client_service = llm_client_service

    def post(self, request: ClientBodyRequest):
        logger = logging.getLogger(__name__)

        try:

            return StreamingResponse(self.llm_client_service.stream_reply(request.content), media_type="text/plain")

        except LLMUnavailableError as ex:
            logger.error("LLM unavailable error: %s", ex)
            return JSONResponse(status_code=503, content={"error": "LLM service unavailable", "detail": str(ex)})
        except LLMUpstreamError as ex:
            logger.error("LLM upstream error: %s", ex)
            return JSONResponse(status_code=502, content={"error": "LLM service returned an error", "detail": str(ex)})

