"""
Chat API endpoints
"""
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
import json
import uuid

from app.schemas.chat import ChatRequest, ChatResponse
from app.db.session import get_db
from app.services.agent import AgentService

router = APIRouter()


@router.post("/chat")
async def chat(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Chat endpoint for interacting with the AI agent
    Supports both streaming and non-streaming responses
    """
    try:
        agent_service = AgentService(db)
        
        # Generate conversation ID if not provided
        conversation_id = request.conversation_id or str(uuid.uuid4())
        
        if request.stream:
            # Return streaming response
            return StreamingResponse(
                agent_service.process_message_stream(
                    message=request.message,
                    conversation_id=conversation_id,
                    tools_enabled=request.tools_enabled
                ),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "Connection": "keep-alive",
                    "X-Accel-Buffering": "no",
                }
            )
        else:
            # Return regular response
            response = await agent_service.process_message(
                message=request.message,
                conversation_id=conversation_id,
                stream=False,
                tools_enabled=request.tools_enabled
            )
            return response
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat message: {str(e)}"
        )

