
from anthropic import AsyncAnthropic, APIStatusError, APITimeoutError, APIConnectionError, RateLimitError, AuthenticationError, BadRequestError
from app.core.config import settings
from app.providers.base import BaseProvider, ProviderError

class AnthropicProvider(BaseProvider):
    name = "anthropic"
    def __init__(self):
        self.client = AsyncAnthropic(api_key=settings.anthropic_api_key, timeout=45, max_retries=0) if settings.anthropic_api_key else None

    async def stream(self, messages, system):
        if not self.client:
            raise ProviderError("Anthropic provider is not configured", False)
        try:
            async with self.client.messages.stream(
                model=settings.anthropic_model,
                max_tokens=4096,
                system=system,
                messages=messages
            ) as stream:
                async for text in stream.text_stream:
                    yield text
        except (RateLimitError, APITimeoutError, APIConnectionError) as exc:
            raise ProviderError("Anthropic temporarily unavailable", True) from exc
        except AuthenticationError as exc:
            raise ProviderError("Anthropic authentication failed; check server configuration", False) from exc
        except BadRequestError as exc:
            raise ProviderError("Anthropic rejected the request", False) from exc
        except APIStatusError as exc:
            raise ProviderError("Anthropic service error", exc.status_code >= 500, exc.status_code) from exc
