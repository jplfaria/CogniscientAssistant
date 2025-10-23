"""Unit tests for hypothesis proxy-aware tool handlers.

These tests verify that tools can work with HypothesisProxy objects
for efficient, selective data loading.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from src.context.proxy import HypothesisProxy, HypothesisSummary
from src.tools.hypothesis_tools import GetHypothesisDetailsTool


@pytest.fixture
def mock_context_memory():
    """Create a mock context memory."""
    memory = AsyncMock()
    return memory


@pytest.fixture
def hypothesis_proxy(mock_context_memory):
    """Create a hypothesis proxy with pre-loaded summary."""
    summary = HypothesisSummary(
        id="hyp_test123",
        title="Test Hypothesis",
        elo_rating=1350.0,
        created_at="2025-10-23T00:00:00"
    )
    return HypothesisProxy("hyp_test123", mock_context_memory, summary)


@pytest.fixture
def get_hypothesis_tool(mock_context_memory):
    """Create GetHypothesisDetailsTool instance."""
    return GetHypothesisDetailsTool(mock_context_memory)


class TestGetHypothesisDetailsTool:
    """Test GetHypothesisDetailsTool with proxy support."""

    @pytest.mark.asyncio
    async def test_summary_only_parameter(self, get_hypothesis_tool, mock_context_memory, hypothesis_proxy):
        """Test that summary_only parameter returns minimal data."""
        # Mock get_hypothesis_proxy to return the proxy
        mock_context_memory.get_hypothesis_proxy = lambda hyp_id: hypothesis_proxy

        # Execute with summary_only=True
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123",
            "summary_only": True
        })

        # Should return summary data only
        assert result["id"] == "hyp_test123"
        assert result["title"] == "Test Hypothesis"
        assert result["elo_rating"] == 1350.0
        assert "full_description" not in result
        assert "reviews" not in result

    @pytest.mark.asyncio
    async def test_full_details_without_reviews(self, get_hypothesis_tool, mock_context_memory):
        """Test full details without loading reviews."""
        # Mock hypothesis
        mock_hyp = MagicMock()
        mock_hyp.id = "hyp_test123"
        mock_hyp.summary = "Test Hypothesis"
        mock_hyp.full_description = "Full description of test hypothesis"
        mock_hyp.elo_rating = 1350.0
        mock_hyp.generation_iteration = 5
        mock_hyp.created_at = MagicMock()
        mock_hyp.created_at.isoformat.return_value = "2025-10-23T00:00:00"

        mock_context_memory.get_hypothesis.return_value = mock_hyp

        # Execute with include_reviews=False (default)
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123",
            "summary_only": False,
            "include_reviews": False
        })

        # Should return full details but no reviews
        assert result["id"] == "hyp_test123"
        assert result["full_description"] == "Full description of test hypothesis"
        assert "reviews" not in result

        # Verify get_reviews was NOT called
        mock_context_memory.get_reviews.assert_not_called()

    @pytest.mark.asyncio
    async def test_full_details_with_reviews(self, get_hypothesis_tool, mock_context_memory):
        """Test full details with selective review loading."""
        # Mock hypothesis
        mock_hyp = MagicMock()
        mock_hyp.id = "hyp_test123"
        mock_hyp.summary = "Test Hypothesis"
        mock_hyp.full_description = "Full description"
        mock_hyp.elo_rating = 1350.0
        mock_hyp.generation_iteration = 5
        mock_hyp.created_at = MagicMock()
        mock_hyp.created_at.isoformat.return_value = "2025-10-23T00:00:00"

        # Mock reviews
        mock_review = MagicMock()
        mock_review.id = "rev_001"
        mock_review.overall_score = 0.85

        mock_context_memory.get_hypothesis.return_value = mock_hyp
        mock_context_memory.get_reviews.return_value = [mock_review]

        # Execute with include_reviews=True
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123",
            "summary_only": False,
            "include_reviews": True
        })

        # Should return full details WITH reviews
        assert result["id"] == "hyp_test123"
        assert result["full_description"] == "Full description"
        assert "reviews" in result
        assert len(result["reviews"]) == 1
        assert result["reviews"][0]["id"] == "rev_001"

        # Verify get_reviews WAS called
        mock_context_memory.get_reviews.assert_called_once_with("hyp_test123")

    @pytest.mark.asyncio
    async def test_include_matches_parameter(self, get_hypothesis_tool, mock_context_memory):
        """Test selective loading of tournament matches."""
        # Mock hypothesis
        mock_hyp = MagicMock()
        mock_hyp.id = "hyp_test123"
        mock_hyp.summary = "Test Hypothesis"
        mock_hyp.elo_rating = 1350.0
        mock_hyp.generation_iteration = 5
        mock_hyp.created_at = MagicMock()
        mock_hyp.created_at.isoformat.return_value = "2025-10-23T00:00:00"

        # Mock match
        mock_match = MagicMock()
        mock_match.id = "match_001"
        mock_match.winner_id = "hyp_test123"

        mock_context_memory.get_hypothesis.return_value = mock_hyp
        mock_context_memory.get_match_history.return_value = [mock_match]

        # Execute with include_matches=True
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123",
            "summary_only": False,
            "include_matches": True
        })

        # Should include match history
        assert "matches" in result
        assert len(result["matches"]) == 1

        # Verify get_match_history WAS called
        mock_context_memory.get_match_history.assert_called_once_with("hyp_test123")

    @pytest.mark.asyncio
    async def test_default_parameters(self, get_hypothesis_tool, mock_context_memory):
        """Test default parameter values."""
        # Mock hypothesis
        mock_hyp = MagicMock()
        mock_hyp.id = "hyp_test123"
        mock_hyp.summary = "Test Hypothesis"
        mock_hyp.full_description = "Full description"
        mock_hyp.elo_rating = 1350.0
        mock_hyp.generation_iteration = 5
        mock_hyp.created_at = MagicMock()
        mock_hyp.created_at.isoformat.return_value = "2025-10-23T00:00:00"

        mock_context_memory.get_hypothesis.return_value = mock_hyp

        # Execute with only required parameter
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123"
        })

        # Defaults: summary_only=False, include_reviews=False, include_matches=False
        assert result["id"] == "hyp_test123"
        assert result["full_description"] == "Full description"
        assert "reviews" not in result
        assert "matches" not in result

        # Verify no extra calls
        mock_context_memory.get_reviews.assert_not_called()
        mock_context_memory.get_match_history.assert_not_called()

    @pytest.mark.asyncio
    async def test_summary_only_speed(self, get_hypothesis_tool, mock_context_memory):
        """Test that summary-only is faster than full load.

        This test verifies the performance benefit of proxy pattern.
        """
        import time

        # Create proxy with pre-loaded summary
        summary = HypothesisSummary(
            id="hyp_test123",
            title="Test Hypothesis",
            elo_rating=1350.0,
            created_at="2025-10-23T00:00:00"
        )

        # Mock get_hypothesis_proxy to return proxy with summary
        mock_proxy = HypothesisProxy("hyp_test123", mock_context_memory, summary)
        mock_context_memory.get_hypothesis_proxy.return_value = mock_proxy

        # Summary-only fetch (should be instant - no async fetch)
        start = time.perf_counter()
        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "hyp_test123",
            "summary_only": True
        })
        summary_time = time.perf_counter() - start

        # Should complete in under 100ms (actually much faster - microseconds)
        assert summary_time < 0.1, f"Summary fetch took {summary_time*1000:.1f}ms, expected <100ms"
        assert result["id"] == "hyp_test123"

    @pytest.mark.asyncio
    async def test_error_handling(self, get_hypothesis_tool, mock_context_memory):
        """Test error handling for missing hypothesis."""
        mock_context_memory.get_hypothesis.return_value = None

        result = await get_hypothesis_tool.execute({
            "hypothesis_id": "nonexistent"
        })

        # Should return error structure
        assert "error" in result
        assert "nonexistent" in result["error"]


class TestProxyToolPerformance:
    """Performance tests for proxy-aware tools."""

    @pytest.mark.asyncio
    async def test_batch_summary_fetch(self, mock_context_memory):
        """Test fetching summaries for multiple hypotheses."""
        tool = GetHypothesisDetailsTool(mock_context_memory)

        # Create summaries for 10 hypotheses
        summaries = [
            HypothesisSummary(
                id=f"hyp_{i}",
                title=f"Hypothesis {i}",
                elo_rating=1200.0 + i * 10,
                created_at="2025-10-23T00:00:00"
            )
            for i in range(10)
        ]

        # Mock get_hypothesis_proxy to return proxies with summaries
        def get_proxy(hyp_id):
            idx = int(hyp_id.split("_")[1])
            return HypothesisProxy(hyp_id, mock_context_memory, summaries[idx])

        mock_context_memory.get_hypothesis_proxy = get_proxy

        # Fetch all 10 summaries
        import time
        start = time.perf_counter()

        results = []
        for i in range(10):
            result = await tool.execute({
                "hypothesis_id": f"hyp_{i}",
                "summary_only": True
            })
            results.append(result)

        elapsed = time.perf_counter() - start

        # Should be very fast (all summaries pre-loaded)
        assert elapsed < 0.5, f"Batch summary fetch took {elapsed*1000:.1f}ms, expected <500ms"
        assert len(results) == 10
        assert all(r["title"].startswith("Hypothesis") for r in results)
