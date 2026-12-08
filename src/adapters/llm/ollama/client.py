import json
from collections.abc import Iterator

import httpx

from src.adapters.llm.ollama.dtos.dto import generate_request
from src.core.errors.errors import LLMUnavailableError, LLMUpstreamError
from src.core.ports.llm_port import LLMInterface


class OllamaClient(LLMInterface):

    def __init__(self, model: str, llm_endpoint: str, system_prompt: str) -> None:
        self.http_client = httpx.Client(timeout=httpx.Timeout(60.0))
        self.model = model
        self.url = llm_endpoint
        self.system_prompt = system_prompt

    def generate_stream(self, content: str) -> Iterator[str]:
        request_payload = generate_request(self.model, content, self.system_prompt,think=False, stream=True)
        
        request = self.http_client.build_request("POST", self.url, json=request_payload)

        try:
            response = self.http_client.send(request, stream=True)
        except httpx.RequestError as ex:
            raise LLMUnavailableError() from ex
            
        try:
            response.raise_for_status()
        except httpx.HTTPStatusError as ex:
            response.close()
            raise LLMUpstreamError() from ex

        def consume() -> Iterator[str]:
            try:
                for line in response.iter_lines():
                    if line:
                        data = json.loads(line)
                        yield data.get("response", "")
            finally:
                response.close()
        return consume()
