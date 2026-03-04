"""
Ollama client service for interacting with Ollama API
"""
import httpx
import logging
import json
from typing import Optional
from app.core.config import settings

logger = logging.getLogger(__name__)


class OllamaClient:
    """Client for interacting with Ollama API"""
    
    def __init__(self):
        self.base_url = settings.OLLAMA_URL
        self.model = settings.OLLAMA_MODEL
        self.client = httpx.AsyncClient(timeout=60.0)
    
    async def generate(
        self,
        prompt: str,
        stream: bool = False,
        model: Optional[str] = None
    ) -> str:
        """
        Generate a response from Ollama (non-streaming)
        
        Args:
            prompt: Input prompt
            stream: Whether to stream the response (ignored, use generate_stream for streaming)
            model: Model to use (defaults to configured model)
            
        Returns:
            Generated response text
        """
        model = model or self.model
        
        try:
            response = await self._generate_sync(prompt, model)
            return response
        
        except httpx.HTTPError as e:
            logger.error(f"Ollama API error: {str(e)}")
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise
    
    async def generate_stream(
        self,
        prompt: str,
        model: Optional[str] = None
    ):
        """
        Generate a streaming response from Ollama
        
        Args:
            prompt: Input prompt
            model: Model to use (defaults to configured model)
            
        Yields:
            Response chunks as they arrive
        """
        model = model or self.model
        
        try:
            async for chunk in self._generate_stream(prompt, model):
                yield chunk
        except httpx.HTTPError as e:
            logger.error(f"Ollama API error: {str(e)}")
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise
    
    async def _generate_sync(self, prompt: str, model: str) -> str:
        """Generate response synchronously"""
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False
        }
        
        response = await self.client.post(url, json=payload)
        response.raise_for_status()
        
        data = response.json()
        return data.get("response", "")
    
    async def _generate_stream(self, prompt: str, model: str):
        """Generate response with streaming - yields chunks as they arrive"""
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": True
        }
        
        async with self.client.stream("POST", url, json=payload) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if line:
                    try:
                        data = json.loads(line)
                        if "response" in data:
                            yield data["response"]
                        if data.get("done", False):
                            break
                    except json.JSONDecodeError:
                        continue
    
    async def list_models(self) -> list:
        """List available Ollama models"""
        try:
            url = f"{self.base_url}/api/tags"
            response = await self.client.get(url)
            response.raise_for_status()
            
            data = response.json()
            return data.get("models", [])
        except Exception as e:
            logger.error(f"Error listing models: {str(e)}")
            return []
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()

