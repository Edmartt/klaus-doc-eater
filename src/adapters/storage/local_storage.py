import os
import shutil
from pathlib import Path
from typing import BinaryIO

from src.core.errors.uploader import errors
from src.core.ports.storage.storage_ports import DocumentStorage


class LocalStorage(DocumentStorage):

    def __init__(self, destination: Path) -> None:
        self.destination = destination
        self.destination.mkdir(parents=True, exist_ok=True)

    def save_document(self, file: BinaryIO, filename: str) -> str:

        final_path = self.destination / filename
        temp_path = self.destination / f"{filename}.part" # for atomic writing

        try:
            with open(temp_path, "wb") as dest_file:
                shutil.copyfileobj(file, dest_file) # copy bytes from original file to dest_file

            os.replace(temp_path, final_path)

            return filename

        except OSError as ex:
            try:
                temp_path.unlink(missing_ok=True) # unlink can throw its own exception
            except OSError:
                pass
            raise errors.StorageError("could not save document") from ex
