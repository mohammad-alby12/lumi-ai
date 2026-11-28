
from pydantic import BaseModel, Field
from typing import Literal

class HistoryMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(max_length=20000)

class ChatRequest(BaseModel):
    model: Literal["hanz", "farxz", "lumi"] = "hanz"
    message: str = Field(min_length=1, max_length=20000)
    history: list[HistoryMessage] = Field(default_factory=list, max_length=40)
    deep_thinking: bool = False
    web_search: bool = False
    conversation_id: int | None = None
