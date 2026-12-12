

class DocumentValidations:
    ALLOWED_EXTENSIONS = frozenset({"pdf"})

    @staticmethod
    def is_extension_allowed(extension: str) -> bool:
        return extension in DocumentValidations.ALLOWED_EXTENSIONS


    @staticmethod
    def is_valid_signature(signature: bytes) -> bool:
        return signature == b"%PDF-"
