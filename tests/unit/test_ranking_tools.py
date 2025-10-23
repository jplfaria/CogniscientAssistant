"""Unit tests for ranking tool handlers."""

import pytest
from datetime import datetime
from unittest.mock import AsyncMock, Mock
from uuid import UUID

from src.tools.ranking.ranking_tools import (
    GetHypothesisDetailsTool,
    GetHypothesisReviewsTool,
    GetSimilarHypothesesTool,
    GetMatchHistoryTool,
    UpdateEloRatingTool,
    RecordMatchResultTool
)
from src.core.models import Hypothesis, HypothesisCategory, ExperimentalProtocol


@pytest.fixture
def mock_context_memory():
    """Create mock context memory for testing."""
    context = AsyncMock()

    # Mock hypothesis
    hypothesis = Mock(spec=Hypothesis)
    hypothesis.id = UUID("12345678-1234-5678-1234-567812345678")
    hypothesis.summary = "Test hypothesis summary"
    hypothesis.full_description = "Full description of test hypothesis"
    hypothesis.category = HypothesisCategory.THERAPEUTIC
    hypothesis.elo_rating = 1350.0
    hypothesis.created_at = datetime(2025, 1, 15, 12, 0, 0)

    context.get_hypothesis.return_value = hypothesis
    context.get_reviews.return_value = []
    context.get_match_history.return_value = []
    context.update_elo_rating.return_value = None
    context.save_match_result.return_value = "match_123"

    return context


@pytest.fixture
def mock_proximity_agent():
    """Create mock proximity agent for testing."""
    agent = AsyncMock()
    agent.get_neighbors.return_value = []
    return agent


class TestGetHypothesisDetailsTool:
    """Test suite for GetHypothesisDetailsTool."""

    @pytest.mark.asyncio
    async def test_execute_basic_success(self, mock_context_memory):
        """Test basic hypothesis details retrieval."""
        tool = GetHypothesisDetailsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert "error" not in result
        assert result["hypothesis_id"] == "12345678-1234-5678-1234-567812345678"
        assert result["content"] == "Test hypothesis summary"
        assert result["elo_rating"] == 1350.0
        assert result["domain"] == "therapeutic"

    @pytest.mark.asyncio
    async def test_execute_with_match_history(self, mock_context_memory):
        """Test hypothesis details with match history."""
        # Mock match history
        mock_context_memory.get_match_history.return_value = [
            {"winner_id": "12345678-1234-5678-1234-567812345678"},
            {"winner_id": "other-id"},
            {"winner_id": "12345678-1234-5678-1234-567812345678"}
        ]

        tool = GetHypothesisDetailsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert result["match_count"] == 3
        assert result["win_count"] == 2
        assert result["loss_count"] == 1

    @pytest.mark.asyncio
    async def test_execute_hypothesis_not_found(self, mock_context_memory):
        """Test error handling when hypothesis not found."""
        mock_context_memory.get_hypothesis.return_value = None

        tool = GetHypothesisDetailsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "nonexistent-id"
        })

        assert "error" in result
        assert result["error_type"] == "not_found"
        assert result["can_retry"] is False

    @pytest.mark.asyncio
    async def test_execute_missing_parameter(self, mock_context_memory):
        """Test error handling for missing required parameter."""
        tool = GetHypothesisDetailsTool(mock_context_memory)

        result = await tool.execute({})

        assert "error" in result
        assert result["error_type"] == "validation_error"
        assert result["can_retry"] is True

    @pytest.mark.asyncio
    async def test_execute_with_embedding(self, mock_context_memory):
        """Test hypothesis details with embedding included."""
        hypothesis = mock_context_memory.get_hypothesis.return_value
        hypothesis.embedding = [0.1, 0.2, 0.3]

        tool = GetHypothesisDetailsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678",
            "include_embedding": True
        })

        assert "embedding" in result
        assert result["embedding"] == [0.1, 0.2, 0.3]


class TestGetHypothesisReviewsTool:
    """Test suite for GetHypothesisReviewsTool."""

    @pytest.mark.asyncio
    async def test_execute_no_reviews(self, mock_context_memory):
        """Test fetching reviews when none exist."""
        tool = GetHypothesisReviewsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert isinstance(result, list)
        assert len(result) == 0

    @pytest.mark.asyncio
    async def test_execute_with_reviews(self, mock_context_memory):
        """Test fetching reviews with data."""
        mock_context_memory.get_reviews.return_value = [
            {
                "id": "review_1",
                "review_type": "novelty",
                "overall_score": 0.85,
                "critique": "Highly novel approach",
                "strengths": ["Novel mechanism"],
                "weaknesses": ["Limited evidence"]
            },
            {
                "id": "review_2",
                "review_type": "correctness",
                "overall_score": 0.75,
                "critique": "Scientifically sound",
                "strengths": ["Well-grounded"],
                "weaknesses": ["Some assumptions"]
            }
        ]

        tool = GetHypothesisReviewsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert len(result) == 2
        assert result[0]["review_type"] == "novelty"
        assert result[0]["score"] == 0.85
        assert result[1]["review_type"] == "correctness"

    @pytest.mark.asyncio
    async def test_execute_filter_by_type(self, mock_context_memory):
        """Test filtering reviews by type."""
        mock_context_memory.get_reviews.return_value = [
            {"review_type": "novelty", "overall_score": 0.85},
            {"review_type": "correctness", "overall_score": 0.75},
            {"review_type": "novelty", "overall_score": 0.90}
        ]

        tool = GetHypothesisReviewsTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678",
            "review_type": "novelty"
        })

        assert len(result) == 2
        assert all(r["review_type"] == "novelty" for r in result)

    @pytest.mark.asyncio
    async def test_execute_missing_parameter(self, mock_context_memory):
        """Test error handling for missing required parameter."""
        tool = GetHypothesisReviewsTool(mock_context_memory)

        result = await tool.execute({})

        assert "error" in result
        assert result["error_type"] == "validation_error"


class TestGetSimilarHypothesesTool:
    """Test suite for GetSimilarHypothesesTool."""

    @pytest.mark.asyncio
    async def test_execute_no_neighbors(self, mock_proximity_agent):
        """Test when no similar hypotheses found."""
        tool = GetSimilarHypothesesTool(mock_proximity_agent)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert isinstance(result, list)
        assert len(result) == 0

    @pytest.mark.asyncio
    async def test_execute_with_neighbors(self, mock_proximity_agent):
        """Test fetching similar hypotheses."""
        mock_proximity_agent.get_neighbors.return_value = [
            {
                "hypothesis_id": "similar_1",
                "similarity": 0.85,
                "content": "Similar hypothesis content goes here"
            },
            {
                "hypothesis_id": "similar_2",
                "similarity": 0.75,
                "content": "Another similar hypothesis"
            }
        ]

        tool = GetSimilarHypothesesTool(mock_proximity_agent)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678",
            "min_similarity": 0.7,
            "limit": 5
        })

        assert len(result) == 2
        assert result[0]["hypothesis_id"] == "similar_1"
        assert result[0]["similarity_score"] == 0.85
        assert len(result[0]["content_preview"]) <= 200  # Truncated

    @pytest.mark.asyncio
    async def test_execute_custom_parameters(self, mock_proximity_agent):
        """Test custom min_similarity and limit parameters."""
        tool = GetSimilarHypothesesTool(mock_proximity_agent)

        await tool.execute({
            "hypothesis_id": "test-id",
            "min_similarity": 0.9,
            "limit": 10
        })

        # Verify proximity agent was called with correct params
        mock_proximity_agent.get_neighbors.assert_called_once_with(
            hypothesis_id="test-id",
            min_similarity=0.9,
            limit=10
        )


class TestGetMatchHistoryTool:
    """Test suite for GetMatchHistoryTool."""

    @pytest.mark.asyncio
    async def test_execute_no_matches(self, mock_context_memory):
        """Test when no match history exists."""
        tool = GetMatchHistoryTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678"
        })

        assert isinstance(result, list)
        assert len(result) == 0

    @pytest.mark.asyncio
    async def test_execute_with_matches(self, mock_context_memory):
        """Test fetching match history."""
        mock_context_memory.get_match_history.return_value = [
            {
                "id": "match_1",
                "hypothesis_1_id": "12345678-1234-5678-1234-567812345678",
                "hypothesis_2_id": "opponent_1",
                "winner_id": "12345678-1234-5678-1234-567812345678",
                "elo_before": 1300.0,
                "elo_after": 1316.0,
                "created_at": "2025-01-15T10:00:00"
            },
            {
                "id": "match_2",
                "hypothesis_1_id": "opponent_2",
                "hypothesis_2_id": "12345678-1234-5678-1234-567812345678",
                "winner_id": "opponent_2",
                "elo_before": 1316.0,
                "elo_after": 1300.0,
                "created_at": "2025-01-15T11:00:00"
            }
        ]

        tool = GetMatchHistoryTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678",
            "limit": 10
        })

        assert len(result) == 2
        assert result[0]["result"] == "LOSS"  # More recent match (sorted)
        assert result[0]["opponent_id"] == "opponent_2"
        assert result[1]["result"] == "WIN"
        assert result[1]["opponent_id"] == "opponent_1"

    @pytest.mark.asyncio
    async def test_execute_limit_results(self, mock_context_memory):
        """Test limiting match history results."""
        # Create 15 matches
        matches = [
            {
                "id": f"match_{i}",
                "hypothesis_1_id": "12345678-1234-5678-1234-567812345678",
                "hypothesis_2_id": f"opponent_{i}",
                "winner_id": "12345678-1234-5678-1234-567812345678",
                "created_at": f"2025-01-{i:02d}T10:00:00"
            }
            for i in range(1, 16)
        ]
        mock_context_memory.get_match_history.return_value = matches

        tool = GetMatchHistoryTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_id": "12345678-1234-5678-1234-567812345678",
            "limit": 5
        })

        assert len(result) == 5  # Limited to 5


class TestUpdateEloRatingTool:
    """Test suite for UpdateEloRatingTool."""

    @pytest.mark.asyncio
    async def test_execute_equal_ratings(self, mock_context_memory):
        """Test Elo update with equal initial ratings."""
        # Both hypotheses start at 1400
        winner = Mock(spec=Hypothesis)
        winner.id = UUID("12345678-1234-5678-1234-567812345678")
        winner.elo_rating = 1400.0

        loser = Mock(spec=Hypothesis)
        loser.id = UUID("87654321-4321-8765-4321-876543218765")
        loser.elo_rating = 1400.0

        mock_context_memory.get_hypothesis.side_effect = [winner, loser]

        tool = UpdateEloRatingTool(mock_context_memory)

        result = await tool.execute({
            "winner_id": "12345678-1234-5678-1234-567812345678",
            "loser_id": "87654321-4321-8765-4321-876543218765",
            "k_factor": 32
        })

        assert "error" not in result
        # With equal ratings, winner gains ~16 points, loser loses ~16
        assert result["winner"]["new_elo"] > 1400.0
        assert result["loser"]["new_elo"] < 1400.0
        assert abs(result["winner"]["change"] + result["loser"]["change"]) < 0.01

    @pytest.mark.asyncio
    async def test_execute_unequal_ratings(self, mock_context_memory):
        """Test Elo update with unequal initial ratings."""
        # Higher rated winner gains fewer points
        winner = Mock(spec=Hypothesis)
        winner.id = UUID("12345678-1234-5678-1234-567812345678")
        winner.elo_rating = 1600.0

        loser = Mock(spec=Hypothesis)
        loser.id = UUID("87654321-4321-8765-4321-876543218765")
        loser.elo_rating = 1200.0

        mock_context_memory.get_hypothesis.side_effect = [winner, loser]

        tool = UpdateEloRatingTool(mock_context_memory)

        result = await tool.execute({
            "winner_id": "12345678-1234-5678-1234-567812345678",
            "loser_id": "87654321-4321-8765-4321-876543218765"
        })

        # Higher rated winner gains fewer points (upset factor)
        assert 0 < result["winner"]["change"] < 10
        assert -10 < result["loser"]["change"] < 0

    @pytest.mark.asyncio
    async def test_execute_winner_not_found(self, mock_context_memory):
        """Test error handling when winner not found."""
        mock_context_memory.get_hypothesis.return_value = None

        tool = UpdateEloRatingTool(mock_context_memory)

        result = await tool.execute({
            "winner_id": "nonexistent",
            "loser_id": "also-nonexistent"
        })

        assert "error" in result
        assert result["error_type"] == "not_found"

    @pytest.mark.asyncio
    async def test_execute_custom_k_factor(self, mock_context_memory):
        """Test Elo update with custom K-factor."""
        winner = Mock(spec=Hypothesis)
        winner.elo_rating = 1400.0
        loser = Mock(spec=Hypothesis)
        loser.elo_rating = 1400.0

        mock_context_memory.get_hypothesis.side_effect = [winner, loser]

        tool = UpdateEloRatingTool(mock_context_memory)

        result = await tool.execute({
            "winner_id": "winner-id",
            "loser_id": "loser-id",
            "k_factor": 64  # Double the default
        })

        # With K=64, changes should be approximately double K=32
        assert abs(result["winner"]["change"]) > 16


class TestRecordMatchResultTool:
    """Test suite for RecordMatchResultTool."""

    @pytest.mark.asyncio
    async def test_execute_success(self, mock_context_memory):
        """Test successful match result recording."""
        h1 = Mock(spec=Hypothesis)
        h1.elo_rating = 1400.0
        h2 = Mock(spec=Hypothesis)
        h2.elo_rating = 1350.0

        mock_context_memory.get_hypothesis.side_effect = [h1, h2]

        tool = RecordMatchResultTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_1_id": "h1-id",
            "hypothesis_2_id": "h2-id",
            "winner_id": "h1-id",
            "debate_summary": "Hypothesis 1 demonstrated superior novelty",
            "rationale": "H1 provided stronger evidence and clearer mechanism"
        })

        assert "error" not in result
        assert result["match_id"] == "match_123"
        assert result["status"] == "recorded"
        assert "timestamp" in result

    @pytest.mark.asyncio
    async def test_execute_invalid_winner(self, mock_context_memory):
        """Test error when winner is not a participant."""
        h1 = Mock(spec=Hypothesis)
        h1.elo_rating = 1400.0
        h2 = Mock(spec=Hypothesis)
        h2.elo_rating = 1350.0

        mock_context_memory.get_hypothesis.side_effect = [h1, h2]

        tool = RecordMatchResultTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_1_id": "h1-id",
            "hypothesis_2_id": "h2-id",
            "winner_id": "not-a-participant",
            "debate_summary": "Summary",
            "rationale": "Rationale"
        })

        assert "error" in result
        assert result["error_type"] == "validation_error"
        assert "must be one of" in result["error"].lower()

    @pytest.mark.asyncio
    async def test_execute_hypothesis_not_found(self, mock_context_memory):
        """Test error when hypothesis not found."""
        mock_context_memory.get_hypothesis.side_effect = [None, None]

        tool = RecordMatchResultTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_1_id": "h1-id",
            "hypothesis_2_id": "h2-id",
            "winner_id": "h1-id",
            "debate_summary": "Summary",
            "rationale": "Rationale"
        })

        assert "error" in result
        assert result["error_type"] == "not_found"

    @pytest.mark.asyncio
    async def test_execute_missing_parameters(self, mock_context_memory):
        """Test error for missing required parameters."""
        tool = RecordMatchResultTool(mock_context_memory)

        result = await tool.execute({
            "hypothesis_1_id": "h1-id"
            # Missing other required parameters
        })

        assert "error" in result
        assert result["error_type"] == "validation_error"
