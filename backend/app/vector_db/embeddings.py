"""
Embedding generation utilities
"""
import logging
from typing import List

logger = logging.getLogger(__name__)


class EmbeddingGenerator:
    """Generate embeddings for text"""
    
    def __init__(self):
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize embedding model"""
        try:
            # Try to use sentence-transformers
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Initialized sentence-transformers model")
        except ImportError:
            logger.warning("sentence-transformers not installed, using fallback")
            self.model = None
    
    def generate(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for texts"""
        if not self.model:
            # Fallback: return zero vectors
            logger.warning("Embedding model not available, returning zero vectors")
            return [[0.0] * 384 for _ in texts]
        
        try:
            embeddings = self.model.encode(texts, convert_to_numpy=True)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error generating embeddings: {str(e)}")
            return [[0.0] * 384 for _ in texts]

