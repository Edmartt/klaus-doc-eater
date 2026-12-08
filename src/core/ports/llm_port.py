from abc import ABC, abstractmethod
from collections.abc import Iterator


class LLMInterface(ABC):
    @abstractmethod
    def generate_stream(self, content: str) -> Iterator[str]:
        pass
