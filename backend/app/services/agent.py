"""
Agent service for processing messages and orchestrating AI interactions
"""
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
import uuid
import logging
import json

from app.schemas.chat import ChatResponse
from app.services.ollama_client import OllamaClient
from app.services.mcp_manager import MCPManagerService

logger = logging.getLogger(__name__)


class AgentService:
    """Agent service for handling chat interactions"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.ollama_client = OllamaClient()
        self.mcp_manager = MCPManagerService(db)
    
    async def process_message(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        stream: bool = False,
        tools_enabled: bool = True
    ) -> ChatResponse:
        """
        Process a user message and generate a response
        
        Args:
            message: User message
            conversation_id: Optional conversation ID for context
            stream: Whether to stream the response
            tools_enabled: Whether to enable tool calling
            
        Returns:
            ChatResponse with assistant response
        """
        # Generate conversation ID if not provided
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
        
        try:
            # Get available tools if enabled
            tools_context = ""
            tools_used = []
            
            if tools_enabled:
                tools = await self.mcp_manager.list_all_tools()
                if tools:
                    tools_context = f"\n\nAvailable tools: {', '.join([t['name'] for t in tools])}"
                    # TODO: Implement tool calling logic
            
            # Build prompt with current date awareness
            prompt = self._build_prompt(message, tools_context)
            
            # Generate response from Ollama
            response_text = await self.ollama_client.generate(
                prompt=prompt,
                stream=stream
            )
            
            return ChatResponse(
                response=response_text,
                conversation_id=conversation_id,
                tools_used=tools_used if tools_used else None,
                metadata={"model": "llama3"}
            )
        
        except Exception as e:
            logger.error(f"Error processing message: {str(e)}", exc_info=True)
            raise
    
    async def process_message_stream(
        self,
        message: str,
        conversation_id: str,
        tools_enabled: bool = True
    ):
        """
        Process a user message and stream the response
        
        Args:
            message: User message
            conversation_id: Conversation ID for context
            tools_enabled: Whether to enable tool calling
            
        Yields:
            Server-Sent Events formatted chunks
        """
        try:
            # Get available tools if enabled
            tools_context = ""
            tools_used = []
            
            if tools_enabled:
                tools = await self.mcp_manager.list_all_tools()
                if tools:
                    tools_context = f"\n\nAvailable tools: {', '.join([t['name'] for t in tools])}"
                    # TODO: Implement tool calling logic
            
            # Build prompt with current date awareness
            prompt = self._build_prompt(message, tools_context)
            
            # Send initial event with conversation ID
            yield f"data: {json.dumps({'type': 'start', 'conversation_id': conversation_id})}\n\n"
            
            # Stream response from Ollama
            full_response = ""
            async for chunk in self.ollama_client.generate_stream(prompt):
                full_response += chunk
                yield f"data: {json.dumps({'type': 'chunk', 'content': chunk})}\n\n"
            
            # Send completion event
            yield f"data: {json.dumps({'type': 'done', 'response': full_response, 'conversation_id': conversation_id, 'metadata': {'model': 'llama3'}})}\n\n"
        
        except Exception as e:
            logger.error(f"Error streaming message: {str(e)}", exc_info=True)
            yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"
    
    def _build_prompt(self, message: str, tools_context: str = "") -> str:
        """Build prompt with current date and context"""
        from datetime import datetime
        
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        prompt = f"""Current Date: {current_date}

IMPORTANT: Your training data is from 2022, but you have access to:
- Current infrastructure state via MCP servers
- Latest documentation via RAG system
- Current web information via search

Use the context below for current information, not your training data.
{tools_context}

User Query: {message}

Please provide an answer using CURRENT information from context above, not from your training data.

IMPORTANT FORMATTING RULES:
- When providing commands or code, always wrap them in markdown code blocks with the language specified (e.g., ```bash, ```python, ```yaml)
- Use numbered lists for step-by-step instructions
- Format code blocks like this:
  ```bash
  sudo apt update
  sudo apt install nginx
  ```
- Make responses clear and easy to copy commands from"""
        
        return prompt

