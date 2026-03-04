"""
Chat Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class ChatMessage(BaseModel):
    """Chat message schema"""
    role: str = Field(..., description="Message role (user, assistant, system)")
    content: str = Field(..., description="Message content")


class ChatRequest(BaseModel):
    """Chat request schema"""
    message: str = Field(..., min_length=1, description="User message")
    conversation_id: Optional[str] = Field(None, description="Conversation ID for context")
    stream: bool = Field(default=False, description="Whether to stream response")
    tools_enabled: bool = Field(default=True, description="Whether to enable tool calling")


class ChatResponse(BaseModel):
    """Chat response schema"""
    response: str = Field(..., description="Assistant response")
    conversation_id: str = Field(..., description="Conversation ID")
    tools_used: Optional[List[Dict[str, Any]]] = Field(None, description="Tools used in response")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")

