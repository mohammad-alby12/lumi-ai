
from abc import ABC, abstractmethod
from typing import AsyncIterator

class ProviderError(Exception):
    def __init__(self, message: str, retryable: bool = False, status_code: int | None = None):
        super().__init__(message)
        self.retryable = retryable
        self.status_code = status_code

class BaseProvider(ABC):
    name: str
    @abstractmethod
    async def stream(self, messages: list[dict], system: str) -> AsyncIterator[str]:
        raise NotImplementedError
