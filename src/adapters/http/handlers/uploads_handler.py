from fastapi import File, UploadFile
from fastapi.responses import JSONResponse

from src.core.application.file_storage.upload_service import UploadDocument
from src.core.errors.uploader.errors import (
    DocumentReadError,
    InvalidDocumentError,
    StorageError,
)


class DocumentUploadHandler:
    ALLOWED_CONTENT_TYPE = frozenset({"application/pdf"})

    def __init__(self, use_case: UploadDocument) -> None:
        self.use_case = use_case

    def upload_document(self, file: UploadFile = File(...)): # File(...) is file from http request, default value and the (...) is for required argument


        if file.filename is None:
            return JSONResponse(status_code=400, content={"error": "filename is required"})

        allowed_content_type = file.content_type in self.ALLOWED_CONTENT_TYPE

        if not allowed_content_type:
            return JSONResponse({"error": "file type not allowed"}, status_code=415)

        try:
            file_id = self.use_case.upload(file.file, file.filename)

            return JSONResponse(status_code=201, content={"response": {"file_id": file_id}})

        except InvalidDocumentError:
            return JSONResponse(status_code=415, content={"error": "file type not allowed"})
        except StorageError:
            return JSONResponse(status_code=500, content={"error": "error while saving file data"})
        except DocumentReadError:
            return JSONResponse(status_code=500, content={"error":"error while reading file"})
