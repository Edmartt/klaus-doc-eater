from collections.abc import Iterator

from src.core.ports.llm_port import LLMInterface


class ChatService:

    def __init__(self, llm_client: LLMInterface ) -> None:
        self.llm_client = llm_client

    def stream_reply(self, content: str) -> Iterator[str]:
        return self.llm_client.generate_stream(content)
