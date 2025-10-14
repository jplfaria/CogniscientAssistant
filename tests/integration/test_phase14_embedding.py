"""Integration tests for Phase 14: Embedding Infrastructure.

Tests the embedding service's integration with the LLM infrastructure,
context memory, and its ability to support the Proximity Agent.
"""

import pytest
import numpy as np
from unittest.mock import AsyncMock, patch

from src.llm.embedding_service import EmbeddingService
from src.core.context_memory import ContextMemory


@pytest.fixture
async def context_memory(tmp_path):
    """Create a context memory instance for testing."""
    from pathlib import Path
    memory = ContextMemory(storage_path=Path(tmp_path) / "memory")
    await memory.initialize()
    yield memory
    # No cleanup method exists, so we skip it


@pytest.fixture
def sample_hypotheses():
    """Sample hypothesis texts for testing."""
    return [
        ("h1", "Metformin targets AMPK pathway to inhibit AML cell proliferation"),
        ("h2", "Rapamycin inhibits mTOR signaling in leukemic stem cells"),
        ("h3", "Aspirin reduces inflammation in cardiovascular disease"),
        ("h4", "Metformin combined with rapamycin shows synergistic effects in AML"),
        ("h5", "Statins lower cholesterol through HMG-CoA reductase inhibition"),
    ]


class TestEmbeddingServiceIntegration:
    """Integration tests for EmbeddingService."""

    @pytest.mark.asyncio
    async def test_embedding_service_initialization(self):
        """Test that embedding service initializes correctly."""
        service = EmbeddingService()

        assert service is not None
        assert service._cache == {}
        assert service.stats["openai_calls"] == 0

    @pytest.mark.asyncio
    async def test_embedding_with_context_memory_integration(self, context_memory):
        """Test embedding service with context memory caching."""
        # Create service with context memory
        service = EmbeddingService(context_memory=context_memory)

        # Mock OpenAI client for testing
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                # Setup mock to return a sample embedding
                sample_embedding = np.random.randn(1536).astype(np.float32)

                from tests.unit.test_embedding_service import MockEmbeddingResponse
                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding.tolist())
                )
                mock_openai.return_value = mock_client

                service.openai_client = mock_client

                # First call - should generate and cache
                result1 = await service.embed_hypothesis("h1", "test hypothesis text")

                assert isinstance(result1, np.ndarray)
                assert result1.shape == (1536,)
                assert service.stats["cache_misses"] == 1

                # Verify cached in context memory
                cached = await context_memory.get("embedding_h1")
                assert cached is not None
                assert isinstance(cached, list)
                assert len(cached) == 1536

                # Second call - should use cache
                result2 = await service.embed_hypothesis("h1", "test hypothesis text")

                # In-memory cache should be hit
                assert np.array_equal(result1, result2)
                assert service.stats["cache_hits"] == 1

    @pytest.mark.asyncio
    async def test_similarity_calculation_workflow(self, sample_hypotheses):
        """Test complete similarity calculation workflow."""
        service = EmbeddingService()

        # Mock embeddings for testing
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                # Create embeddings that have known relationships
                # h1 and h4 should be similar (both about AML + metformin)
                # h2 and h4 should be similar (both about rapamycin + AML)
                # h3 and h5 should be similar (both about cardiovascular)

                embeddings = {
                    "h1": np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float32),  # AML + metformin
                    "h2": np.array([0.9, 0.1, 0.0, 0.0], dtype=np.float32),  # AML + rapamycin
                    "h3": np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float32),  # Cardiovascular
                    "h4": np.array([0.95, 0.05, 0.0, 0.0], dtype=np.float32), # AML + both
                    "h5": np.array([0.0, 0.0, 0.9, 0.1], dtype=np.float32),  # Cardiovascular
                }

                # Pre-populate cache
                for hyp_id, embedding in embeddings.items():
                    service._cache[hyp_id] = embedding

                # Calculate similarity matrix
                matrix = await service.batch_similarity(sample_hypotheses, use_cache=True)

                # Verify matrix properties
                assert matrix.shape == (5, 5)
                assert np.allclose(np.diag(matrix), 1.0)  # Diagonal is 1.0
                assert np.allclose(matrix, matrix.T)  # Symmetric

                # Verify expected similarities
                # h1 and h4 should be highly similar
                assert matrix[0, 3] > 0.9
                # h3 and h5 should be similar
                assert matrix[2, 4] > 0.8
                # h1 and h3 should be dissimilar
                assert matrix[0, 2] < 0.5

    @pytest.mark.asyncio
    async def test_find_similar_hypotheses(self, sample_hypotheses):
        """Test finding similar hypotheses in a set."""
        service = EmbeddingService()

        # Create embeddings with clear similarity structure
        embeddings = {
            "h1": np.array([1.0, 0.0], dtype=np.float32),
            "h2": np.array([0.9, 0.1], dtype=np.float32),  # Similar to h1
            "h3": np.array([0.0, 1.0], dtype=np.float32),  # Dissimilar
            "h4": np.array([0.95, 0.05], dtype=np.float32), # Very similar to h1
            "h5": np.array([0.1, 0.9], dtype=np.float32),  # Dissimilar
        }

        for hyp_id, embedding in embeddings.items():
            service._cache[hyp_id] = embedding

        # Find hypotheses similar to h1
        query_id, query_text = sample_hypotheses[0]
        candidates = sample_hypotheses[1:]  # h2, h3, h4, h5

        results = await service.find_similar(
            query_id, query_text,
            candidates,
            top_k=3,
            threshold=0.5,
        )

        # Verify results
        assert len(results) <= 3
        # h4 should be most similar, then h2
        similar_ids = [r[0] for r in results]
        assert "h4" in similar_ids
        assert "h2" in similar_ids
        # h3 and h5 should not be in results (below threshold)
        assert "h3" not in similar_ids
        assert "h5" not in similar_ids

    @pytest.mark.asyncio
    async def test_cache_persistence_across_operations(self, context_memory):
        """Test that embeddings persist in context memory across operations."""
        service = EmbeddingService(context_memory=context_memory)

        # Mock embedding generation
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                sample_embedding = np.random.randn(1536).astype(np.float32)

                from tests.unit.test_embedding_service import MockEmbeddingResponse
                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding.tolist())
                )
                mock_openai.return_value = mock_client
                service.openai_client = mock_client

                # Generate embedding
                result1 = await service.embed_hypothesis("h1", "test text")

                # Clear in-memory cache
                service.clear_cache()

                # Create new service instance with same context memory
                service2 = EmbeddingService(context_memory=context_memory)

                # Should retrieve from context memory
                result2 = await service2.embed_hypothesis("h1", "test text", use_cache=True)

                # Verify same embedding retrieved
                assert np.allclose(result1, result2, rtol=1e-5)

    @pytest.mark.asyncio
    async def test_cache_invalidation(self):
        """Test that cache can be properly invalidated."""
        service = EmbeddingService()

        # Add embeddings to cache
        service._cache["h1"] = np.random.randn(1536).astype(np.float32)
        service._cache["h2"] = np.random.randn(1536).astype(np.float32)

        assert len(service._cache) == 2

        # Clear specific hypothesis
        service.clear_cache("h1")
        assert "h1" not in service._cache
        assert "h2" in service._cache

        # Clear all
        service.clear_cache()
        assert len(service._cache) == 0

    @pytest.mark.asyncio
    async def test_statistics_tracking(self):
        """Test that service tracks statistics correctly."""
        service = EmbeddingService()

        # Mock embedding generation
        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                from tests.unit.test_embedding_service import MockEmbeddingResponse

                call_count = 0
                async def mock_create(**kwargs):
                    nonlocal call_count
                    call_count += 1
                    embedding = np.random.randn(1536).astype(np.float32)
                    return MockEmbeddingResponse(embedding.tolist())

                mock_client = AsyncMock()
                mock_client.embeddings.create = mock_create
                mock_openai.return_value = mock_client
                service.openai_client = mock_client

                # Generate embeddings
                await service.embed_hypothesis("h1", "text1")
                await service.embed_hypothesis("h2", "text2")
                await service.embed_hypothesis("h1", "text1")  # Cache hit

                # Check statistics
                stats = service.get_stats()
                assert stats["openai_calls"] == 2  # h1 and h2
                assert stats["cache_hits"] == 1    # Second h1 call
                assert stats["cache_misses"] == 2  # First h1 and h2 calls
                assert stats["cache_size"] == 2
                assert stats["cache_hit_rate"] == pytest.approx(1.0 / 3.0)


class TestProximityAgentPreparation:
    """Tests to verify embedding service is ready for Proximity Agent."""

    @pytest.mark.asyncio
    async def test_proximity_agent_workflow_simulation(self, sample_hypotheses):
        """Simulate Proximity Agent workflow using embedding service."""
        service = EmbeddingService()

        # Create realistic embeddings (normalized)
        np.random.seed(42)
        embeddings = {}
        for hyp_id, _ in sample_hypotheses:
            emb = np.random.randn(128).astype(np.float32)
            emb = emb / np.linalg.norm(emb)  # Normalize
            embeddings[hyp_id] = emb
            service._cache[hyp_id] = emb

        # Step 1: Calculate similarity matrix (Proximity Agent's main task)
        matrix = await service.batch_similarity(sample_hypotheses, use_cache=True)

        assert matrix.shape == (5, 5)

        # Step 2: Identify similar pairs (threshold-based clustering)
        threshold = 0.7
        similar_pairs = []
        for i in range(len(sample_hypotheses)):
            for j in range(i + 1, len(sample_hypotheses)):
                if matrix[i, j] >= threshold:
                    similar_pairs.append((
                        sample_hypotheses[i][0],
                        sample_hypotheses[j][0],
                        matrix[i, j]
                    ))

        # Step 3: For each hypothesis, find its nearest neighbors
        for idx, (hyp_id, hyp_text) in enumerate(sample_hypotheses):
            # Get similarities to all other hypotheses
            similarities = [(sample_hypotheses[j][0], matrix[idx, j])
                          for j in range(len(sample_hypotheses)) if j != idx]

            # Sort by similarity
            similarities.sort(key=lambda x: x[1], reverse=True)

            # Top 2 most similar
            top_similar = similarities[:2]
            assert len(top_similar) == 2
            assert all(0.0 <= sim <= 1.0 for _, sim in top_similar)

    @pytest.mark.asyncio
    async def test_embedding_service_performance_characteristics(self, sample_hypotheses):
        """Test that embedding service has expected performance characteristics."""
        service = EmbeddingService()

        # Pre-populate cache to test performance
        for hyp_id, _ in sample_hypotheses:
            service._cache[hyp_id] = np.random.randn(1536).astype(np.float32)

        # Measure cache hit performance
        import time
        start = time.time()

        # Should be very fast with cache
        for hyp_id, hyp_text in sample_hypotheses * 10:  # 50 lookups
            result = await service.embed_hypothesis(hyp_id, hyp_text, use_cache=True)
            assert isinstance(result, np.ndarray)

        elapsed = time.time() - start

        # Cache lookups should be extremely fast
        assert elapsed < 0.1  # Less than 100ms for 50 cached lookups

        # Verify all were cache hits
        assert service.stats["cache_hits"] == 50

    @pytest.mark.asyncio
    async def test_embedding_dimensions_consistent(self):
        """Test that embedding dimensions are consistent across service."""
        service = EmbeddingService()

        dim = service.get_embedding_dim()

        # Dimension should be valid
        assert dim in [0, 384, 1536]  # 0=none, 384=local, 1536=openai

        # If we have embeddings in cache, verify dimension
        if service._cache:
            for embedding in service._cache.values():
                assert len(embedding) == dim

    @pytest.mark.asyncio
    async def test_async_context_manager_integration(self):
        """Test embedding service works as async context manager."""
        async with EmbeddingService() as service:
            assert service is not None

            # Add some test data
            service._cache["test"] = np.random.randn(128).astype(np.float32)

            # Service should be usable
            stats = service.get_stats()
            assert isinstance(stats, dict)

        # After context exit, service should have cleaned up
        # (no assertions here as cleanup is best-effort)


class TestEmbeddingServiceEdgeCases:
    """Tests for edge cases and error handling."""

    @pytest.mark.asyncio
    async def test_empty_text_handling(self):
        """Test handling of empty text input."""
        service = EmbeddingService()

        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                from tests.unit.test_embedding_service import MockEmbeddingResponse
                # OpenAI typically returns zeros for empty string
                empty_embedding = np.zeros(1536, dtype=np.float32)

                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(empty_embedding.tolist())
                )
                mock_openai.return_value = mock_client
                service.openai_client = mock_client

                result = await service.embed_hypothesis("h1", "")

                assert isinstance(result, np.ndarray)
                # Empty text may return zero vector
                assert result.shape == (1536,)

    @pytest.mark.asyncio
    async def test_very_long_text_handling(self):
        """Test handling of very long text input."""
        service = EmbeddingService()

        # Create very long text (typical embedding models have token limits)
        long_text = "test " * 10000  # ~50k characters

        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                from tests.unit.test_embedding_service import MockEmbeddingResponse
                sample_embedding = np.random.randn(1536).astype(np.float32)

                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding.tolist())
                )
                mock_openai.return_value = mock_client
                service.openai_client = mock_client

                # Should handle long text (may truncate internally)
                result = await service.embed_hypothesis("h1", long_text)

                assert isinstance(result, np.ndarray)
                assert result.shape == (1536,)

    @pytest.mark.asyncio
    async def test_special_characters_handling(self):
        """Test handling of text with special characters."""
        service = EmbeddingService()

        special_text = "Test \n\t with\r\n special©™ characters: α β γ 中文"

        with patch('src.llm.embedding_service.OPENAI_AVAILABLE', True):
            with patch('src.llm.embedding_service.AsyncOpenAI') as mock_openai:
                from tests.unit.test_embedding_service import MockEmbeddingResponse
                sample_embedding = np.random.randn(1536).astype(np.float32)

                mock_client = AsyncMock()
                mock_client.embeddings.create = AsyncMock(
                    return_value=MockEmbeddingResponse(sample_embedding.tolist())
                )
                mock_openai.return_value = mock_client
                service.openai_client = mock_client

                # Should handle special characters
                result = await service.embed_hypothesis("h1", special_text)

                assert isinstance(result, np.ndarray)
                assert result.shape == (1536,)
