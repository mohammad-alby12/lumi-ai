
from app.core.config import settings
from app.providers.openai_provider import OpenAIProvider
from app.providers.anthropic_provider import AnthropicProvider
from app.providers.base import ProviderError

class ProviderManager:
    def __init__(self):
        self.providers = {"openai": OpenAIProvider(), "anthropic": AnthropicProvider()}

    def order(self):
        primary = settings.ai_primary_provider.lower()
        fallback = settings.ai_fallback_provider.lower()
        names = [primary]
        if fallback != primary:
            names.append(fallback)
        return [name for name in names if name in self.providers]

    async def stream(self, messages, system):
        errors = []
        order = self.order()
        for index, name in enumerate(order):
            provider = self.providers[name]
            try:
                async for part in provider.stream(messages, system):
                    yield {"type": "delta", "text": part, "provider": name}
                return
            except ProviderError as exc:
                errors.append(f"{name}: {exc}")
                can_fallback = exc.retryable and index < len(order) - 1
                if not can_fallback:
                    raise
        raise ProviderError("All configured providers failed: " + "; ".join(errors), False)
