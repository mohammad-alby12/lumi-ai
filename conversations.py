
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.conversation import Conversation
from app.api.deps import current_user

router = APIRouter(prefix="/conversations", tags=["conversations"])

@router.get("")
async def list_conversations(db: AsyncSession = Depends(get_db), user=Depends(current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Sign in to view saved conversations")
    result = await db.execute(select(Conversation).where(Conversation.user_id == user.id).order_by(Conversation.created_at.desc()))
    return [{"id": c.id, "title": c.title, "model": c.model, "created_at": c.created_at.isoformat()} for c in result.scalars().all()]

@router.get("/{conversation_id}")
async def get_conversation(conversation_id: int, db: AsyncSession = Depends(get_db), user=Depends(current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Sign in required")
    result = await db.execute(select(Conversation).where(Conversation.id == conversation_id, Conversation.user_id == user.id))
    c = result.scalar_one_or_none()
    if not c:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"id": c.id, "title": c.title, "model": c.model, "messages": [{"role": m.role, "content": m.content} for m in c.messages]}

@router.delete("/{conversation_id}")
async def delete_conversation(conversation_id: int, db: AsyncSession = Depends(get_db), user=Depends(current_user)):
    if not user:
        raise HTTPException(status_code=401, detail="Sign in required")
    result = await db.execute(select(Conversation).where(Conversation.id == conversation_id, Conversation.user_id == user.id))
    c = result.scalar_one_or_none()
    if not c:
        raise HTTPException(status_code=404, detail="Conversation not found")
    await db.delete(c)
    await db.commit()
    return {"deleted": True}
