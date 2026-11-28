
from fastapi import APIRouter, Depends
from app.api.deps import require_admin
from app.core.config import settings

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/providers")
async def provider_status(_admin=Depends(require_admin)):
    return {
        "primary": settings.ai_primary_provider,
        "fallback": settings.ai_fallback_provider,
        "providers": {
            "openai": {"configured": bool(settings.openai_api_key), "model": settings.openai_model},
            "anthropic": {"configured": bool(settings.anthropic_api_key), "model": settings.anthropic_model}
        }
    }
