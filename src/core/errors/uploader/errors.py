class DocumentError(Exception):
    """errors related to documents"""

class DocumentReadError(DocumentError):
    """failed to read the document"""

class InvalidDocumentError(DocumentError):
    """wrong content type, bad document signature or document extension not allowed"""

class StorageError(DocumentError):
    """failed to persist a document in storage"""
