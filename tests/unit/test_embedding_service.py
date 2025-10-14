"""Unit tests for EmbeddingService.

Tests the embedding service's ability to generate embeddings and calculate
similarity using both OpenAI API (primary) and sentence-transformers (fallback).
"""

import pytest
import numpy as np
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from typing import List, Tuple

from src.llm.embedding_service import EmbeddingService


# Mock OpenAI response structure
class MockEmbeddingData:
    """Mock OpenAI embedding response data."""
    def __init__(self, embedding: List[float]):
        self.embedding = embedding


class MockEmbeddingResponse:
    """Mock OpenAI embeddings.create response."""
    def __init__(self, embedding: List[float]):
        self.data = [MockEmbeddingData(embedding)]


@pytest.fixture
def mock_context_memory():
    """Mock context memory for testing caching."""
    memory = AsyncMock()
    memory.get = AsyncMock(return_value=None)
    memory.set = AsyncMock()
    return memory


@pytest.fixture
def sample_embedding_1536():
    """Sample 1536-dimensional embedding (OpenAI size)."""
    np.random.seed(42)
    return np.random.randn(1536).astype(np.float32)


@pytest.fixture
def sample_embedding_384():
    """Sample 384-dimensional embedding (sentence-transformers size)."""
    np.random.seed(42)
    return np.random.randn(384).astype(np.float32)


class TestEmbeddingServiceInitialization:
    """Tests for EmbeddingService initialization."""

    def test_init_with_defaults(self):
        """Test initialization with default parameters."""
        service = EmbeddingService()
        assert service.model == "text-embedding-3-small"
        assert service.use_local_fallback is True
        assert service._cache == {}
        assert service.stats["openai_calls"] == 0

    def test_init_with_custom_params(self):
        """Test initialization with custom parameters."""
        service = EmbeddingService(
            base_url="http://custom:8000/v1",
            api_key="custom-key",
            model="custom-model",
            use_local_fallback=False,
        )
        assert service.base_url == "http://custom:8000/v1"
        assert service.api_key == "custom-key"
        assert service.model == "custom-model"
        assert service.use_local_fallback is False

    def test_init_with_context_memory(self, mock_context_memory):
        """Test initialization with context memory."""
        service = EmbeddingService(context_memory=mock_context_memory)
        assert service.context_memory is mock_context_memory


class TestEmbeddingGeneration:
    """Tests for embedding generation."""

    @pytest.mark.asyncio
    async def test_embed_via_openai(self, sample_embedding_1536):
        """Test embedding generation via OpenAI API."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                # Setup mock client
                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding_1536.tolist())
                )
                mock_openai.return_value = mock_client

                service = EmbeddingService()
                service.openai_client = mock_client

                # Generate embedding
                result = await service.embed_hypothesis("h1", "test text")

                # Verify
                assert isinstance(result, np.ndarray)
                assert result.shape == (1536,)
                assert service.stats["openai_calls"] == 1
                assert service.stats["cache_misses"] == 1
                mock_client.embeddings.create.assert_called_once()

    @pytest.mark.asyncio
    async def test_embed_via_local_fallback(self):
        """Test embedding generation via local sentence-transformers."""
        with patch('src.llm.embedding_service.SENTENCE_TRANSFORMERS_AVAILABLE', True):
            with patch('src.llm.embedding_service.SentenceTransformer') as mock_st:
                # Setup mock model
                mock_model = Mock()
                mock_embedding = np.random.randn(384).astype(np.float32)
                mock_model.encode = Mock(return_value=mock_embedding)
                mock_st.return_value = mock_model

                service = EmbeddingService(use_local_fallback=True)
                service.local_model = mock_model
                service.openai_client = None  # Force local fallback

                # Generate embedding
                result = await service.embed_hypothesis("h1", "test text")

                # Verify
                assert isinstance(result, np.ndarray)
                assert result.shape == (384,)
                assert service.stats["local_calls"] == 1
                mock_model.encode.assert_called_once_with("test text")

    @pytest.mark.asyncio
    async def test_embed_with_cache_hit(self, sample_embedding_1536):
        """Test that cached embeddings are returned without API call."""
        service = EmbeddingService()

        # Pre-populate cache
        service._cache["h1"] = sample_embedding_1536

        # Get embedding (should be from cache)
        result = await service.embed_hypothesis("h1", "test text", use_cache=True)

        # Verify
        assert np.array_equal(result, sample_embedding_1536)
        assert service.stats["cache_hits"] == 1
        assert service.stats["cache_misses"] == 0

    @pytest.mark.asyncio
    async def test_embed_with_context_memory_cache(self, mock_context_memory, sample_embedding_1536):
        """Test retrieval from context memory cache."""
        service = EmbeddingService(context_memory=mock_context_memory)

        # Setup context memory to return cached embedding
        mock_context_memory.get = AsyncMock(return_value=sample_embedding_1536.tolist())

        # Get embedding
        result = await service.embed_hypothesis("h1", "test text", use_cache=True)

        # Verify
        assert isinstance(result, np.ndarray)
        assert result.shape == sample_embedding_1536.shape
        assert service.stats["cache_hits"] == 1
        mock_context_memory.get.assert_called_once_with("embedding_h1")

    @pytest.mark.asyncio
    async def test_embed_caches_in_context_memory(self, mock_context_memory, sample_embedding_1536):
        """Test that generated embeddings are cached in context memory."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                # Setup mock client
                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding_1536.tolist())
                )
                mock_openai.return_value = mock_client

                service = EmbeddingService(context_memory=mock_context_memory)
                service.openai_client = mock_client

                # Generate embedding
                await service.embed_hypothesis("h1", "test text")

                # Verify cached in context memory
                mock_context_memory.set.assert_called_once()
                call_args = mock_context_memory.set.call_args
                assert call_args[0][0] == "embedding_h1"
                assert isinstance(call_args[0][1], list)

    @pytest.mark.asyncio
    async def test_embed_no_cache_option(self, sample_embedding_1536):
        """Test that use_cache=False bypasses cache."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding_1536.tolist())
                )
                mock_openai.return_value = mock_client

                service = EmbeddingService()
                service.openai_client = mock_client

                # Pre-populate cache
                cached_embedding = np.random.randn(1536).astype(np.float32)
                service._cache["h1"] = cached_embedding

                # Get embedding without cache
                result = await service.embed_hypothesis("h1", "test text", use_cache=False)

                # Verify new embedding generated
                assert not np.array_equal(result, cached_embedding)
                assert service.stats["cache_misses"] == 1

    @pytest.mark.asyncio
    async def test_embed_openai_fallback_to_local(self):
        """Test fallback to local model when OpenAI fails."""
        with patch('src.llm.embedding_service.SENTENCE_TRANSFORMERS_AVAILABLE', True):
            with patch('src.llm.embedding_service.SentenceTransformer') as mock_st:
                # Setup local model
                mock_model = Mock()
                local_embedding = np.random.randn(384).astype(np.float32)
                mock_model.encode = Mock(return_value=local_embedding)
                mock_st.return_value = mock_model

                # Setup failing OpenAI client
                mock_openai_client = AsyncMock()
                mock_openai_client.embeddings.create = AsyncMock(
                    side_effect=Exception("API Error")
                )

                service = EmbeddingService(use_local_fallback=True)
                service.openai_client = mock_openai_client
                service.local_model = mock_model

                # Generate embedding (should fallback)
                result = await service.embed_hypothesis("h1", "test text")

                # Verify fallback was used
                assert isinstance(result, np.ndarray)
                assert result.shape == (384,)
                assert service.stats["local_calls"] == 1
                mock_model.encode.assert_called_once()

    @pytest.mark.asyncio
    async def test_embed_no_method_available_raises(self):
        """Test that RuntimeError is raised when no embedding method available."""
        service = EmbeddingService(use_local_fallback=False)
        service.openai_client = None
        service.local_model = None

        with pytest.raises(RuntimeError, match="No embedding method available"):
            await service.embed_hypothesis("h1", "test text")


class TestSimilarityCalculation:
    """Tests for similarity calculation."""

    def test_cosine_similarity_identical_vectors(self):
        """Test cosine similarity of identical vectors is 1.0."""
        service = EmbeddingService()
        vec = np.random.randn(128).astype(np.float32)

        similarity = service.cosine_similarity(vec, vec)

        assert abs(similarity - 1.0) < 1e-6

    def test_cosine_similarity_orthogonal_vectors(self):
        """Test cosine similarity of orthogonal vectors is near 0.0."""
        service = EmbeddingService()
        vec1 = np.array([1.0, 0.0], dtype=np.float32)
        vec2 = np.array([0.0, 1.0], dtype=np.float32)

        similarity = service.cosine_similarity(vec1, vec2)

        assert abs(similarity - 0.0) < 1e-6

    def test_cosine_similarity_opposite_vectors(self):
        """Test cosine similarity of opposite vectors is clamped to 0.0."""
        service = EmbeddingService()
        vec1 = np.array([1.0, 0.0], dtype=np.float32)
        vec2 = np.array([-1.0, 0.0], dtype=np.float32)

        similarity = service.cosine_similarity(vec1, vec2)

        # Should be clamped to 0.0 (we don't expect negative similarities)
        assert similarity == 0.0

    def test_cosine_similarity_zero_vector(self):
        """Test cosine similarity with zero vector returns 0.0."""
        service = EmbeddingService()
        vec1 = np.array([1.0, 2.0], dtype=np.float32)
        vec2 = np.array([0.0, 0.0], dtype=np.float32)

        similarity = service.cosine_similarity(vec1, vec2)

        assert similarity == 0.0

    def test_cosine_similarity_similar_vectors(self):
        """Test cosine similarity of similar vectors is high."""
        service = EmbeddingService()
        vec1 = np.array([1.0, 2.0, 3.0], dtype=np.float32)
        vec2 = np.array([1.1, 2.1, 2.9], dtype=np.float32)

        similarity = service.cosine_similarity(vec1, vec2)

        assert similarity > 0.95  # Very similar


class TestBatchOperations:
    """Tests for batch embedding and similarity operations."""

    @pytest.mark.asyncio
    async def test_batch_similarity(self, sample_embedding_1536):
        """Test batch similarity matrix calculation."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                # Setup mock client to return different embeddings
                embeddings = [
                    np.random.randn(1536).astype(np.float32) for _ in range(3)
                ]

                call_count = 0
                async def mock_create(**kwargs):
                    nonlocal call_count
                    result = MockEmbeddingResponse(embeddings[call_count].tolist())
                    call_count += 1
                    return result

                mock_client = AsyncMock()
                mock_client.embeddings.create = mock_create
                mock_openai.return_value = mock_client

                service = EmbeddingService()
                service.openai_client = mock_client

                # Calculate batch similarity
                hypotheses = [
                    ("h1", "text1"),
                    ("h2", "text2"),
                    ("h3", "text3"),
                ]
                matrix = await service.batch_similarity(hypotheses)

                # Verify
                assert matrix.shape == (3, 3)
                assert np.allclose(np.diag(matrix), 1.0)  # Diagonal is 1.0
                assert np.allclose(matrix, matrix.T)  # Symmetric

    @pytest.mark.asyncio
    async def test_batch_similarity_uses_cache(self, sample_embedding_1536):
        """Test that batch similarity uses cached embeddings."""
        service = EmbeddingService()

        # Pre-populate cache
        embeddings = [np.random.randn(1536).astype(np.float32) for _ in range(2)]
        service._cache["h1"] = embeddings[0]
        service._cache["h2"] = embeddings[1]

        # Calculate batch similarity
        hypotheses = [("h1", "text1"), ("h2", "text2")]
        matrix = await service.batch_similarity(hypotheses, use_cache=True)

        # Verify
        assert matrix.shape == (2, 2)
        assert service.stats["cache_hits"] == 2
        assert service.stats["cache_misses"] == 0

    @pytest.mark.asyncio
    async def test_find_similar(self):
        """Test finding similar hypotheses."""
        service = EmbeddingService()

        # Create embeddings with known similarities
        query_emb = np.array([1.0, 0.0], dtype=np.float32)
        cand1_emb = np.array([0.9, 0.1], dtype=np.float32)  # High similarity
        cand2_emb = np.array([0.0, 1.0], dtype=np.float32)  # Low similarity
        cand3_emb = np.array([0.8, 0.2], dtype=np.float32)  # Medium similarity

        # Pre-populate cache
        service._cache["query"] = query_emb
        service._cache["cand1"] = cand1_emb
        service._cache["cand2"] = cand2_emb
        service._cache["cand3"] = cand3_emb

        # Find similar
        candidates = [
            ("cand1", "text1"),
            ("cand2", "text2"),
            ("cand3", "text3"),
        ]
        results = await service.find_similar(
            "query", "query text",
            candidates,
            top_k=2,
            threshold=0.5,
        )

        # Verify
        assert len(results) == 2
        assert results[0][0] == "cand1"  # Most similar
        assert results[1][0] == "cand3"  # Second most similar
        assert results[0][1] > results[1][1]  # Scores descending

    @pytest.mark.asyncio
    async def test_find_similar_with_threshold(self):
        """Test that threshold filters out low similarity results."""
        service = EmbeddingService()

        # Create embeddings
        query_emb = np.array([1.0, 0.0], dtype=np.float32)
        cand1_emb = np.array([0.9, 0.1], dtype=np.float32)  # High: ~0.99
        cand2_emb = np.array([0.0, 1.0], dtype=np.float32)  # Low: ~0.0

        service._cache["query"] = query_emb
        service._cache["cand1"] = cand1_emb
        service._cache["cand2"] = cand2_emb

        # Find similar with high threshold
        candidates = [("cand1", "text1"), ("cand2", "text2")]
        results = await service.find_similar(
            "query", "query text",
            candidates,
            top_k=10,
            threshold=0.8,
        )

        # Verify only cand1 passes threshold
        assert len(results) == 1
        assert results[0][0] == "cand1"


class TestCacheManagement:
    """Tests for cache management."""

    def test_clear_cache_specific_id(self, sample_embedding_1536):
        """Test clearing cache for specific hypothesis."""
        service = EmbeddingService()
        service._cache["h1"] = sample_embedding_1536
        service._cache["h2"] = np.random.randn(1536).astype(np.float32)

        service.clear_cache("h1")

        assert "h1" not in service._cache
        assert "h2" in service._cache

    def test_clear_cache_all(self, sample_embedding_1536):
        """Test clearing entire cache."""
        service = EmbeddingService()
        service._cache["h1"] = sample_embedding_1536
        service._cache["h2"] = np.random.randn(1536).astype(np.float32)

        service.clear_cache()

        assert len(service._cache) == 0


class TestStatistics:
    """Tests for statistics and monitoring."""

    def test_get_stats_initial(self):
        """Test statistics at initialization."""
        service = EmbeddingService()
        stats = service.get_stats()

        assert stats["openai_calls"] == 0
        assert stats["local_calls"] == 0
        assert stats["cache_hits"] == 0
        assert stats["cache_misses"] == 0
        assert stats["cache_size"] == 0
        assert stats["cache_hit_rate"] == 0.0

    def test_get_stats_with_usage(self, sample_embedding_1536):
        """Test statistics after usage."""
        service = EmbeddingService()
        service.stats["openai_calls"] = 5
        service.stats["cache_hits"] = 3
        service.stats["cache_misses"] = 2
        service._cache["h1"] = sample_embedding_1536

        stats = service.get_stats()

        assert stats["openai_calls"] == 5
        assert stats["cache_hits"] == 3
        assert stats["cache_misses"] == 2
        assert stats["cache_size"] == 1
        assert stats["cache_hit_rate"] == 0.6  # 3 / (3 + 2)

    def test_get_embedding_dim_openai(self):
        """Test getting embedding dimension for OpenAI."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI'):
                service = EmbeddingService()
                if service.openai_client:
                    assert service.get_embedding_dim() == 1536

    def test_get_embedding_dim_local(self):
        """Test getting embedding dimension for local model."""
        service = EmbeddingService()
        service.openai_client = None

        with patch('src.llm.embedding_service.SENTENCE_TRANSFORMERS_AVAILABLE', True):
            with patch('src.llm.embedding_service.SentenceTransformer') as mock_st:
                mock_model = Mock()
                mock_st.return_value = mock_model
                service.local_model = mock_model
                assert service.get_embedding_dim() == 384

    def test_get_embedding_dim_none(self):
        """Test getting embedding dimension when no method available."""
        service = EmbeddingService()
        service.openai_client = None
        service.local_model = None
        assert service.get_embedding_dim() == 0


class TestAsyncContextManager:
    """Tests for async context manager protocol."""

    @pytest.mark.asyncio
    async def test_context_manager(self):
        """Test using EmbeddingService as async context manager."""
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                mock_client = AsyncMock()
                mock_client.close = AsyncMock()
                mock_openai.return_value = mock_client

                async with EmbeddingService() as service:
                    assert service is not None
                    service.openai_client = mock_client

                # Verify cleanup called
                mock_client.close.assert_called_once()
