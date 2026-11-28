
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database import engine, Base
from app.models.user import User
from app.models.conversation import Conversation, Message
from app.api import auth, chat, conversations, admin

app = FastAPI(title=settings.app_name, version="1.0.0")
app.state.guest_counts = {}

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"]
)

@app.on_event("startup")
async def startup():
    # Convenience for local development only. Production schema changes should use migrations.
    if engine and settings.app_env == "development":
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

@app.get(f"{settings.api_prefix}/health")
async def health():
    return {"status": "ok", "service": "lumi-ai-api"}

app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(chat.router, prefix=settings.api_prefix)
app.include_router(conversations.router, prefix=settings.api_prefix)
app.include_router(admin.router, prefix=settings.api_prefix)
