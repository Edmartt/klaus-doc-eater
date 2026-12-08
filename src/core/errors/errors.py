class LLMError(Exception):
    """Base for LLM errors"""

class LLMUnavailableError(LLMError):
    """Provider unavailable. Service down/timeout/network"""

class LLMUpstreamError(LLMError):
    """Provider response with error: model does not exist or 4xx/5xx"""
