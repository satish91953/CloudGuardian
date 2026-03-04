"""
Chroma vector database client
"""
import logging
from typing import List, Dict, Any, Optional
from app.core.config import settings

logger = logging.getLogger(__name__)


class ChromaClient:
    """Client for Chroma vector database"""
    
    def __init__(self):
        self.host = settings.CHROMA_HOST
        self.port = settings.CHROMA_PORT
        self.collection_name = settings.CHROMA_COLLECTION
        self.client = None
        self.collection = None
    
    async def initialize(self):
        """Initialize Chroma client"""
        try:
            import chromadb
            from chromadb.config import Settings as ChromaSettings
            
            self.client = chromadb.HttpClient(
                host=self.host,
                port=self.port,
                settings=ChromaSettings(anonymized_telemetry=False)
            )
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name
            )
            
            logger.info(f"Chroma client initialized: {self.collection_name}")
        
        except ImportError:
            logger.warning("Chroma not installed, vector DB features disabled")
            self.client = None
        except Exception as e:
            logger.error(f"Failed to initialize Chroma: {str(e)}")
            self.client = None
    
    async def add_documents(
        self,
        documents: List[str],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None
    ):
        """Add documents to the collection"""
        if not self.collection:
            await self.initialize()
        
        if not self.collection:
            logger.warning("Chroma not available, skipping document addition")
            return
        
        try:
            self.collection.add(
                documents=documents,
                metadatas=metadatas or [{}] * len(documents),
                ids=ids or [f"doc_{i}" for i in range(len(documents))]
            )
            logger.info(f"Added {len(documents)} documents to collection")
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
    
    async def query(
        self,
        query_texts: List[str],
        n_results: int = 5
    ) -> Dict[str, Any]:
        """Query the collection"""
        if not self.collection:
            await self.initialize()
        
        if not self.collection:
            return {"documents": [], "metadatas": [], "distances": []}
        
        try:
            results = self.collection.query(
                query_texts=query_texts,
                n_results=n_results
            )
            return results
        except Exception as e:
            logger.error(f"Error querying collection: {str(e)}")
            return {"documents": [], "metadatas": [], "distances": []}

