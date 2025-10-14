"""Embedding service for generating text embeddings and calculating similarity.

This module provides the EmbeddingService class which handles text embedding generation
via OpenAI's API (through Argo Gateway) with a local sentence-transformers fallback.
Embeddings are used primarily by the Proximity Agent for hypothesis similarity calculation.

Technical Implementation:
- Primary: OpenAI text-embedding-3-small (1536 dimensions) via Argo Gateway
- Fallback: sentence-transformers all-MiniLM-L6-v2 (384 dimensions) if Argo unavailable
- Caching: In-memory cache for active session, persistent storage in Context Memory
- Performance: O(n) embedding calls for n hypotheses, O(n²) math for similarity matrix
"""

import os
import logging
from typing import List, Optional, Tuple, Dict, Any
import asyncio

import numpy as np

# Try importing OpenAI client (primary method)
try:
    from openai import OpenAI, AsyncOpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Try importing sentence-transformers (fallback method)
try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False


logger = logging.getLogger(__name__)


class EmbeddingService:
    """Service for generating text embeddings and calculating similarity.

    This service provides embedding generation with automatic fallback from
    OpenAI API to local sentence-transformers model if needed.

    Primary Method (Argo Gateway):
        - Model: text-embedding-3-small (1536 dimensions)
        - Access: Via Argo Gateway proxy at http://localhost:8000/v1
        - Endpoint: POST to /v1/embeddings

    Fallback Method (Local):
        - Model: all-MiniLM-L6-v2 (384 dimensions)
        - Runs locally on CPU
        - No API calls required

    Caching Strategy:
        - In-memory cache (self._cache) for active session
        - Persistent storage in Context Memory (key: embedding:{hypothesis_id})
        - Cache invalidation on hypothesis evolution
    """

    def __init__(
        self,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        model: str = "text-embedding-3-small",
        use_local_fallback: bool = True,
        context_memory: Optional[Any] = None,
    ):
        """Initialize the embedding service.

        Args:
            base_url: Base URL for OpenAI API (default: Argo proxy URL from env)
            api_key: API key (default: "dummy-key" for Argo)
            model: Embedding model name (default: text-embedding-3-small)
            use_local_fallback: Whether to fall back to local model if API fails
            context_memory: Optional context memory for persistent caching
        """
        self.base_url = base_url or os.getenv("ARGO_PROXY_URL", "http://localhost:8000/v1")
        self.api_key = api_key or os.getenv("ARGO_API_KEY", "dummy-key-for-argo")
        self.model = model
        self.use_local_fallback = use_local_fallback
        self.context_memory = context_memory

        # In-memory cache: hypothesis_id -> embedding vector
        self._cache: Dict[str, np.ndarray] = {}

        # Initialize OpenAI client if available
        self.openai_client: Optional[AsyncOpenAI] = None
        self.openai_sync_client: Optional[OpenAI] = None
        if OPENAI_AVAILABLE:
            try:
                self.openai_client = AsyncOpenAI(
                    base_url=self.base_url,
                    api_key=self.api_key,
                )
                self.openai_sync_client = OpenAI(
                    base_url=self.base_url,
                    api_key=self.api_key,
                )
                logger.info(f"Initialized OpenAI embedding client with base_url={self.base_url}")
            except Exception as e:
                logger.warning(f"Failed to initialize OpenAI client: {e}")
                self.openai_client = None
                self.openai_sync_client = None

        # Initialize sentence-transformers model if needed
        self.local_model: Optional[SentenceTransformer] = None
        if use_local_fallback and SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                # Use smaller, faster model for fallback
                self.local_model = SentenceTransformer('all-MiniLM-L6-v2')
                logger.info("Initialized local sentence-transformers model")
            except Exception as e:
                logger.warning(f"Failed to initialize local embedding model: {e}")
                self.local_model = None

        # Track which method is being used
        self.primary_method = "openai" if self.openai_client else None
        self.fallback_method = "sentence-transformers" if self.local_model else None

        # Statistics
        self.stats = {
            "openai_calls": 0,
            "local_calls": 0,
            "cache_hits": 0,
            "cache_misses": 0,
        }

    async def embed_hypothesis(
        self,
        hypothesis_id: str,
        text: str,
        use_cache: bool = True,
    ) -> np.ndarray:
        """Generate embedding for hypothesis text.

        Args:
            hypothesis_id: Unique identifier for the hypothesis
            text: Text content to embed
            use_cache: Whether to use cached embeddings

        Returns:
            Embedding vector as numpy array

        Raises:
            RuntimeError: If embedding generation fails and no fallback available
        """
        # Check in-memory cache first
        if use_cache and hypothesis_id in self._cache:
            self.stats["cache_hits"] += 1
            logger.debug(f"Cache hit for hypothesis {hypothesis_id}")
            return self._cache[hypothesis_id]

        # Check context memory cache if available
        if use_cache and self.context_memory:
            try:
                cached_embedding = await self.context_memory.get(f"embedding_{hypothesis_id}")
                if cached_embedding is not None:
                    embedding = np.array(cached_embedding)
                    self._cache[hypothesis_id] = embedding
                    self.stats["cache_hits"] += 1
                    logger.debug(f"Context memory cache hit for hypothesis {hypothesis_id}")
                    return embedding
            except Exception as e:
                logger.debug(f"Context memory lookup failed: {e}")

        # Cache miss - generate new embedding
        self.stats["cache_misses"] += 1

        # Try OpenAI API first
        if self.openai_client:
            try:
                embedding = await self._embed_via_openai(text)
                self._cache[hypothesis_id] = embedding

                # Store in context memory if available
                if self.context_memory:
                    try:
                        await self.context_memory.set(
                            f"embedding_{hypothesis_id}",
                            embedding.tolist()
                        )
                    except Exception as e:
                        logger.warning(f"Failed to cache embedding in context memory: {e}")

                return embedding
            except Exception as e:
                logger.warning(f"OpenAI embedding failed: {e}")

                # Fall back to local model if available
                if self.use_local_fallback and self.local_model:
                    logger.info("Falling back to local embedding model")
                    embedding = await self._embed_via_local(text)
                    self._cache[hypothesis_id] = embedding
                    return embedding
                else:
                    raise RuntimeError(
                        f"Failed to generate embedding and no fallback available: {e}"
                    )

        # If OpenAI not available, try local model directly
        if self.local_model:
            embedding = await self._embed_via_local(text)
            self._cache[hypothesis_id] = embedding
            return embedding

        raise RuntimeError(
            "No embedding method available. Install openai or sentence-transformers."
        )

    async def _embed_via_openai(self, text: str) -> np.ndarray:
        """Generate embedding using OpenAI API.

        Args:
            text: Text to embed

        Returns:
            Embedding vector
        """
        try:
            response = await self.openai_client.embeddings.create(
                model=self.model,
                input=text,
            )
            self.stats["openai_calls"] += 1
            embedding = np.array(response.data[0].embedding, dtype=np.float32)
            logger.debug(f"Generated OpenAI embedding: {embedding.shape}")
            return embedding
        except Exception as e:
            logger.error(f"OpenAI embedding API call failed: {e}")
            raise

    async def _embed_via_local(self, text: str) -> np.ndarray:
        """Generate embedding using local sentence-transformers model.

        Args:
            text: Text to embed

        Returns:
            Embedding vector
        """
        # Run in thread pool to avoid blocking
        loop = asyncio.get_event_loop()
        embedding = await loop.run_in_executor(
            None,
            self.local_model.encode,
            text
        )
        self.stats["local_calls"] += 1
        logger.debug(f"Generated local embedding: {embedding.shape}")
        return np.array(embedding, dtype=np.float32)

    def cosine_similarity(self, emb1: np.ndarray, emb2: np.ndarray) -> float:
        """Calculate cosine similarity between two embeddings.

        Args:
            emb1: First embedding vector
            emb2: Second embedding vector

        Returns:
            Cosine similarity score in range [0.0, 1.0]

        Note:
            Returns 0.0 if either embedding is zero vector.
        """
        norm1 = np.linalg.norm(emb1)
        norm2 = np.linalg.norm(emb2)

        if norm1 == 0 or norm2 == 0:
            logger.warning("Zero vector encountered in similarity calculation")
            return 0.0

        similarity = float(np.dot(emb1, emb2) / (norm1 * norm2))

        # Normalize to [0, 1] range (cosine similarity is naturally in [-1, 1])
        # but for hypothesis similarity we expect positive correlations
        return max(0.0, min(1.0, similarity))

    async def batch_similarity(
        self,
        hypotheses: List[Tuple[str, str]],
        use_cache: bool = True,
    ) -> np.ndarray:
        """Calculate pairwise similarity matrix for batch of hypotheses.

        Args:
            hypotheses: List of (hypothesis_id, text) tuples
            use_cache: Whether to use cached embeddings

        Returns:
            Symmetric similarity matrix of shape (n, n) where n = len(hypotheses)

        Example:
            >>> hypotheses = [("h1", "text1"), ("h2", "text2"), ("h3", "text3")]
            >>> matrix = await service.batch_similarity(hypotheses)
            >>> # matrix[i, j] = similarity between hypotheses[i] and hypotheses[j]
            >>> # matrix is symmetric with 1.0 on diagonal
        """
        # Generate all embeddings (using cache when available)
        embeddings = []
        for hyp_id, text in hypotheses:
            embedding = await self.embed_hypothesis(hyp_id, text, use_cache=use_cache)
            embeddings.append(embedding)

        # Calculate pairwise similarities
        n = len(embeddings)
        similarity_matrix = np.zeros((n, n), dtype=np.float32)

        # Fill upper triangle and diagonal
        for i in range(n):
            similarity_matrix[i, i] = 1.0  # Self-similarity
            for j in range(i + 1, n):
                sim = self.cosine_similarity(embeddings[i], embeddings[j])
                similarity_matrix[i, j] = sim
                similarity_matrix[j, i] = sim  # Symmetric

        return similarity_matrix

    async def find_similar(
        self,
        query_id: str,
        query_text: str,
        candidates: List[Tuple[str, str]],
        top_k: int = 10,
        threshold: float = 0.0,
        use_cache: bool = True,
    ) -> List[Tuple[str, float]]:
        """Find most similar hypotheses to a query.

        Args:
            query_id: Query hypothesis ID
            query_text: Query hypothesis text
            candidates: List of (candidate_id, candidate_text) tuples
            top_k: Number of top results to return
            threshold: Minimum similarity threshold
            use_cache: Whether to use cached embeddings

        Returns:
            List of (candidate_id, similarity_score) tuples, sorted by score descending
        """
        # Get query embedding
        query_embedding = await self.embed_hypothesis(
            query_id, query_text, use_cache=use_cache
        )

        # Calculate similarities to all candidates
        similarities = []
        for cand_id, cand_text in candidates:
            cand_embedding = await self.embed_hypothesis(
                cand_id, cand_text, use_cache=use_cache
            )
            similarity = self.cosine_similarity(query_embedding, cand_embedding)

            if similarity >= threshold:
                similarities.append((cand_id, similarity))

        # Sort by similarity descending and take top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]

    def clear_cache(self, hypothesis_id: Optional[str] = None):
        """Clear embedding cache.

        Args:
            hypothesis_id: Specific hypothesis ID to clear, or None to clear all
        """
        if hypothesis_id:
            self._cache.pop(hypothesis_id, None)
            logger.debug(f"Cleared cache for hypothesis {hypothesis_id}")
        else:
            self._cache.clear()
            logger.info("Cleared all embedding cache")

    def get_stats(self) -> Dict[str, Any]:
        """Get embedding service statistics.

        Returns:
            Dictionary with usage statistics
        """
        return {
            **self.stats,
            "cache_size": len(self._cache),
            "cache_hit_rate": (
                self.stats["cache_hits"] /
                (self.stats["cache_hits"] + self.stats["cache_misses"])
                if (self.stats["cache_hits"] + self.stats["cache_misses"]) > 0
                else 0.0
            ),
            "primary_method": self.primary_method,
            "fallback_method": self.fallback_method,
        }

    def get_embedding_dim(self) -> int:
        """Get dimension of embeddings produced by current method.

        Returns:
            Embedding dimension (1536 for OpenAI, 384 for sentence-transformers)
        """
        if self.openai_client:
            # text-embedding-3-small is 1536 dimensions
            return 1536
        elif self.local_model:
            # all-MiniLM-L6-v2 is 384 dimensions
            return 384
        else:
            return 0

    async def __aenter__(self):
        """Async context manager entry."""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        # Close OpenAI client if needed
        if self.openai_client:
            await self.openai_client.close()
