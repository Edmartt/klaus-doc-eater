from typing import BinaryIO

from azure.storage.blob import BlobServiceClient

from config import Settings
from src.core.ports.storage.storage_ports import DocumentStorage


class AZBLOBStorage(DocumentStorage):

    def __init__(self, settings: Settings) -> None:
        self.az_service = BlobServiceClient.from_connection_string(settings.azure_storage_connection)
        self.settings_container_name = settings.azure_container_name

    def save_document(self, file: BinaryIO, filename: str) -> str:
        blob_container = self.az_service.get_container_client(self.settings_container_name)
        blo_upload_result = blob_container.upload_blob(name=filename, data=file)

        return blo_upload_result.blob_name
