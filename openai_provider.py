
from openai import AsyncOpenAI, APIStatusError, APITimeoutError, APIConnectionError, RateLimitError, AuthenticationError, BadRequestError
from app.core.config import settings
from app.providers.base import BaseProvider, ProviderError

class OpenAIProvider(BaseProvider):
    name = "openai"
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key, timeout=45, max_retries=0) if settings.openai_api_key else None

    async def stream(self, messages, system):
        if not self.client:
            raise ProviderError("OpenAI provider is not configured", False)
        try:
            stream = await self.client.chat.completions.create(
                model=settings.openai_model,
                messages=[{"role": "system", "content": system}, *messages],
                stream=True,
                temperature=0.7
            )
            async for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        except (RateLimitError, APITimeoutError, APIConnectionError) as exc:
            raise ProviderError("OpenAI temporarily unavailable", True) from exc
        except AuthenticationError as exc:
            raise ProviderError("OpenAI authentication failed; check server configuration", False) from exc
        except BadRequestError as exc:
            raise ProviderError("OpenAI rejected the request", False) from exc
        except APIStatusError as exc:
            raise ProviderError("OpenAI service error", exc.status_code >= 500, exc.status_code) from exc
