from typing import BinaryIO
from uuid import uuid4

from src.core.domain.documents.documents_validations import DocumentValidations
from src.core.errors.uploader.errors import DocumentReadError, InvalidDocumentError
from src.core.ports.storage.storage_ports import DocumentStorage


class UploadDocument:

    def __init__(self, doc_saver: DocumentStorage) -> None:
        self._doc_saver = doc_saver

    def upload(self, file: BinaryIO, filename: str) -> str:

        file_ext = self._extract_extension(filename)
        allowed_extension = DocumentValidations.is_extension_allowed(file_ext)

        if not allowed_extension:
            raise InvalidDocumentError("file type not allowed")

        try:
            file.seek(0)
            signature = file.read(5)
            file.seek(0)
        except OSError as ex:
            raise DocumentReadError("error reading the file") from ex
        

        if not DocumentValidations.is_valid_signature(signature):
            raise InvalidDocumentError("file type not allowed")


        unique_filename = f"{uuid4()}.{file_ext}"
        
        return self._doc_saver.save_document(file, unique_filename)


    @staticmethod
    def _extract_extension(filename: str) -> str:
        if "." not in filename:
            return ""

        return filename.rsplit(".", 1)[1].lower()
