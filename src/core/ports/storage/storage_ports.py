from abc import ABC, abstractmethod
from typing import BinaryIO


class DocumentStorage(ABC):

    @abstractmethod
    def save_document(self, file: BinaryIO, filename: str) -> str:
         """Persist the document and return its stored filename.

        Raises:
            StorageError: if the document could not be persisted.
                Implementations must translate any backend-specific
                error into StorageError and never let it escape.
        """
