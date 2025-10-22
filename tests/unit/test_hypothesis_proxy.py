"""Unit tests for HypothesisProxy - lazy loading pattern for hypothesis data.

This module tests the ACADEMY-inspired proxy pattern that provides:
- Lazy loading (no fetch until accessed)
- Caching (second access uses cached data)
- Summary-only access (no full load)
- Efficient memory usage
"""

import pytest
from datetime import datetime, timezone
from uuid import uuid4
from unittest.mock import Mock, AsyncMock, patch
from typing import List, Optional

from src.context.proxy import HypothesisProxy, HypothesisSummary
from src.core.models import (
    Hypothesis, HypothesisCategory, ExperimentalProtocol,
    Citation, Review, ReviewType, ReviewDecision, ReviewScores
)


# --- Fixtures ---

@pytest.fixture
def hypothesis_id():
    """Hypothesis ID for testing."""
    return str(uuid4())


@pytest.fixture
def hypothesis_summary(hypothesis_id):
    """Create a hypothesis summary for testing."""
    return HypothesisSummary(
        id=hypothesis_id,
        title="Test Hypothesis",
        elo_rating=1200.0,
        generation_iteration=1,
        created_at=datetime.now(timezone.utc).isoformat()
    )


@pytest.fixture
def full_hypothesis(hypothesis_id):
    """Create a full hypothesis for testing."""
    return Hypothesis(
        id=hypothesis_id,
        summary="Test hypothesis summary",
        category=HypothesisCategory.MECHANISTIC,
        full_description="Detailed hypothesis description",
        novelty_claim="Novel approach to testing",
        assumptions=["Assumption 1", "Assumption 2"],
        experimental_protocol=ExperimentalProtocol(
            objective="Test objective",
            methodology="Test methodology",
            required_resources=["Resource 1"],
            timeline="1 month",
            success_metrics=["Metric 1"],
            potential_challenges=["Challenge 1"],
            safety_considerations=["Safety 1"]
        ),
        supporting_evidence=[
            Citation(
                authors=["Author 1"],
                title="Paper Title",
                year=2024
            )
        ],
        confidence_score=0.8,
        generation_method="literature_based"
    )


@pytest.fixture
def mock_reviews(hypothesis_id):
    """Create mock reviews for testing."""
    return [
        Review(
            hypothesis_id=hypothesis_id,
            reviewer_agent_id="agent_1",
            review_type=ReviewType.INITIAL,
            decision=ReviewDecision.ACCEPT,
            scores=ReviewScores(
                correctness=0.8,
                quality=0.7,
                novelty=0.9,
                safety=1.0,
                feasibility=0.75
            ),
            narrative_feedback="Good hypothesis",
            key_strengths=["Strength 1"],
            key_weaknesses=["Weakness 1"],
            improvement_suggestions=["Suggestion 1"],
            confidence_level="high"
        )
    ]


@pytest.fixture
def mock_context_memory(full_hypothesis, mock_reviews):
    """Create mock context memory for testing."""
    context = AsyncMock()
    context.get_hypothesis = AsyncMock(return_value=full_hypothesis)
    context.get_reviews = AsyncMock(return_value=mock_reviews)
    context.get_match_history = AsyncMock(return_value=[])
    context.get_hypothesis_lineage = AsyncMock(return_value=[])
    context.get_hypothesis_cluster = AsyncMock(return_value=None)
    return context


# --- Test Lazy Loading ---

@pytest.mark.asyncio
async def test_proxy_lazy_loading_no_fetch_until_accessed(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy does not fetch data until it's accessed."""
    # Create proxy
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # No data should be loaded yet
    assert proxy._hypothesis is None
    assert proxy._reviews is None
    assert proxy._matches is None
    assert proxy._lineage is None

    # Context memory should not have been called
    mock_context_memory.get_hypothesis.assert_not_called()
    mock_context_memory.get_reviews.assert_not_called()


@pytest.mark.asyncio
async def test_proxy_loads_on_first_access(
    hypothesis_id,
    mock_context_memory,
    full_hypothesis
):
    """Test that proxy loads data on first access."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Access hypothesis
    hypothesis = await proxy.get_hypothesis()

    # Should have called context memory
    mock_context_memory.get_hypothesis.assert_called_once_with(hypothesis_id)

    # Should have cached the result
    assert proxy._hypothesis is hypothesis
    assert str(hypothesis.id) == hypothesis_id


@pytest.mark.asyncio
async def test_proxy_loads_reviews_on_first_access(
    hypothesis_id,
    mock_context_memory,
    mock_reviews
):
    """Test that proxy loads reviews on first access."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Access reviews
    reviews = await proxy.get_reviews()

    # Should have called context memory
    mock_context_memory.get_reviews.assert_called_once_with(hypothesis_id)

    # Should have cached the result
    assert proxy._reviews is reviews
    assert len(reviews) == 1


# --- Test Caching ---

@pytest.mark.asyncio
async def test_proxy_caches_hypothesis_data(
    hypothesis_id,
    mock_context_memory
):
    """Test that second access uses cached data (no second fetch)."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # First access
    hypothesis1 = await proxy.get_hypothesis()

    # Second access
    hypothesis2 = await proxy.get_hypothesis()

    # Should have called context memory only once
    assert mock_context_memory.get_hypothesis.call_count == 1

    # Should return the same cached object
    assert hypothesis1 is hypothesis2


@pytest.mark.asyncio
async def test_proxy_caches_reviews_data(
    hypothesis_id,
    mock_context_memory
):
    """Test that second access to reviews uses cached data."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # First access
    reviews1 = await proxy.get_reviews()

    # Second access
    reviews2 = await proxy.get_reviews()

    # Should have called context memory only once
    assert mock_context_memory.get_reviews.call_count == 1

    # Should return the same cached object
    assert reviews1 is reviews2


@pytest.mark.asyncio
async def test_proxy_caches_all_data_types(
    hypothesis_id,
    mock_context_memory
):
    """Test that all data types are cached independently."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Access different data types
    await proxy.get_hypothesis()
    await proxy.get_reviews()
    await proxy.get_matches()
    await proxy.get_lineage()
    await proxy.get_cluster_id()

    # Each should have been called exactly once
    assert mock_context_memory.get_hypothesis.call_count == 1
    assert mock_context_memory.get_reviews.call_count == 1
    assert mock_context_memory.get_match_history.call_count == 1
    assert mock_context_memory.get_hypothesis_lineage.call_count == 1
    assert mock_context_memory.get_hypothesis_cluster.call_count == 1

    # Second access should use cache
    await proxy.get_hypothesis()
    await proxy.get_reviews()

    # Still only called once each
    assert mock_context_memory.get_hypothesis.call_count == 1
    assert mock_context_memory.get_reviews.call_count == 1


# --- Test Summary-Only Access ---

@pytest.mark.asyncio
async def test_proxy_summary_only_no_full_load(
    hypothesis_id,
    hypothesis_summary,
    mock_context_memory
):
    """Test summary-only access does not load full hypothesis."""
    # Create proxy with pre-loaded summary
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory,
        summary=hypothesis_summary
    )

    # Access summary
    summary = await proxy.get_summary()

    # Should return the summary
    assert summary.id == hypothesis_id
    assert summary.title == "Test Hypothesis"
    assert summary.elo_rating == 1200.0

    # Should NOT have loaded full hypothesis
    mock_context_memory.get_hypothesis.assert_not_called()
    assert proxy._hypothesis is None


@pytest.mark.asyncio
async def test_proxy_summary_lazy_creation_from_full(
    hypothesis_id,
    mock_context_memory,
    full_hypothesis
):
    """Test that summary is created lazily from full hypothesis if not provided."""
    # Create proxy without pre-loaded summary
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Access summary (will need to load full hypothesis)
    summary = await proxy.get_summary()

    # Should have loaded full hypothesis
    mock_context_memory.get_hypothesis.assert_called_once()

    # Should have created summary from full hypothesis
    assert summary.id == hypothesis_id
    assert proxy._summary is not None


@pytest.mark.asyncio
async def test_proxy_summary_cached_after_creation(
    hypothesis_id,
    mock_context_memory
):
    """Test that summary is cached after being created."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # First access (loads full hypothesis and creates summary)
    summary1 = await proxy.get_summary()

    # Second access (should use cached summary)
    summary2 = await proxy.get_summary()

    # Should have called get_hypothesis only once
    assert mock_context_memory.get_hypothesis.call_count == 1

    # Should return same summary object
    assert summary1 is summary2


# --- Test Resolve All ---

@pytest.mark.asyncio
async def test_proxy_resolve_all_loads_everything(
    hypothesis_id,
    mock_context_memory
):
    """Test that resolve_all() loads all data types."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Resolve all data
    hypothesis = await proxy.resolve_all()

    # Should have called all fetch methods
    mock_context_memory.get_hypothesis.assert_called_once()
    mock_context_memory.get_reviews.assert_called_once()
    mock_context_memory.get_match_history.assert_called_once()
    mock_context_memory.get_hypothesis_lineage.assert_called_once()
    mock_context_memory.get_hypothesis_cluster.assert_called_once()

    # All data should be cached (cluster_id can be None if not clustered)
    assert proxy._hypothesis is not None
    assert proxy._reviews is not None
    assert proxy._matches is not None
    assert proxy._lineage is not None
    # cluster_id was loaded (even if it's None)
    assert hasattr(proxy, '_cluster_id')

    # Should return the hypothesis
    assert str(hypothesis.id) == hypothesis_id


@pytest.mark.asyncio
async def test_proxy_resolve_all_returns_hypothesis(
    hypothesis_id,
    mock_context_memory,
    full_hypothesis
):
    """Test that resolve_all() returns the full hypothesis object."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    result = await proxy.resolve_all()

    assert result is full_hypothesis


# --- Test Serialization ---

def test_proxy_to_dict_minimal(hypothesis_id, hypothesis_summary):
    """Test that to_dict() returns minimal representation with proxy flag."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=Mock(),
        summary=hypothesis_summary
    )

    data = proxy.to_dict()

    # Should have proxy flag
    assert data['proxy'] is True
    assert data['id'] == hypothesis_id

    # Should include summary if available
    assert 'summary' in data
    assert data['summary']['title'] == "Test Hypothesis"


def test_proxy_to_dict_without_summary(hypothesis_id):
    """Test to_dict() when summary is not yet loaded."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=Mock()
    )

    data = proxy.to_dict()

    assert data['proxy'] is True
    assert data['id'] == hypothesis_id
    assert data['summary'] is None


# --- Test Edge Cases ---

@pytest.mark.asyncio
async def test_proxy_handles_none_cluster_id(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy handles None cluster_id correctly."""
    mock_context_memory.get_hypothesis_cluster = AsyncMock(return_value=None)

    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    cluster_id = await proxy.get_cluster_id()

    assert cluster_id is None
    assert proxy._cluster_id is None


@pytest.mark.asyncio
async def test_proxy_handles_empty_reviews(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy handles empty reviews list correctly."""
    mock_context_memory.get_reviews = AsyncMock(return_value=[])

    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    reviews = await proxy.get_reviews()

    assert reviews == []
    assert proxy._reviews == []


@pytest.mark.asyncio
async def test_proxy_handles_empty_lineage(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy handles empty lineage correctly."""
    mock_context_memory.get_hypothesis_lineage = AsyncMock(return_value=[])

    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    lineage = await proxy.get_lineage()

    assert lineage == []
    assert proxy._lineage == []


# --- Test Performance Benefits ---

@pytest.mark.asyncio
async def test_proxy_memory_efficiency(
    hypothesis_id,
    hypothesis_summary,
    mock_context_memory
):
    """Test that proxy with summary-only access uses less memory."""
    # Create proxy with summary only
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory,
        summary=hypothesis_summary
    )

    # Access only summary (no full load)
    summary = await proxy.get_summary()

    # Memory footprint should be minimal (no full hypothesis loaded)
    assert proxy._hypothesis is None
    assert proxy._reviews is None
    assert proxy._matches is None

    # Only summary should be in memory
    assert proxy._summary is not None


@pytest.mark.asyncio
async def test_proxy_selective_loading(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy loads only what's requested."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Load only hypothesis (not reviews or matches)
    await proxy.get_hypothesis()

    # Should have loaded only hypothesis
    assert proxy._hypothesis is not None
    assert proxy._reviews is None
    assert proxy._matches is None

    # Only get_hypothesis should have been called
    mock_context_memory.get_hypothesis.assert_called_once()
    mock_context_memory.get_reviews.assert_not_called()
    mock_context_memory.get_match_history.assert_not_called()


# --- Test Integration with Context Memory ---

@pytest.mark.asyncio
async def test_proxy_id_consistency(hypothesis_id, mock_context_memory):
    """Test that proxy maintains ID consistency."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # ID should be accessible immediately
    assert proxy.id == hypothesis_id

    # Should remain consistent after loading data
    await proxy.get_hypothesis()
    assert proxy.id == hypothesis_id


@pytest.mark.asyncio
async def test_proxy_passes_correct_id_to_context(
    hypothesis_id,
    mock_context_memory
):
    """Test that proxy passes correct ID to context memory methods."""
    proxy = HypothesisProxy(
        hypothesis_id=hypothesis_id,
        context_memory=mock_context_memory
    )

    # Access different data types
    await proxy.get_hypothesis()
    await proxy.get_reviews()
    await proxy.get_matches()

    # All should have been called with correct hypothesis_id
    mock_context_memory.get_hypothesis.assert_called_with(hypothesis_id)
    mock_context_memory.get_reviews.assert_called_with(hypothesis_id)
    mock_context_memory.get_match_history.assert_called_with(hypothesis_id)
