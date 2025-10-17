"""Unit tests for CLI review commands."""

import json
import pytest
from typer.testing import CliRunner
from unittest.mock import AsyncMock, MagicMock, patch

from src.cli.main import app
from src.managers.review import ReviewStatistics


@pytest.fixture
def cli_runner():
    """Create CLI test runner."""
    return CliRunner()


@pytest.fixture
def mock_review_manager():
    """Create a mock ReviewManager."""
    mock = MagicMock()

    # Mock async methods
    mock.context_memory = MagicMock()
    mock.context_memory.initialize = AsyncMock()

    mock.submit_review = AsyncMock(
        return_value={
            "id": "rev_abc123",
            "hypothesis_id": "hyp_abc",
            "reviewer_agent_id": "agent_reflection_1",
            "review_type": "initial",
            "decision": "accept",
            "scores": {
                "correctness": 0.85,
                "quality": 0.80,
                "novelty": 0.75,
                "safety": 0.90,
                "feasibility": 0.85,
            },
            "narrative_feedback": "This is a strong hypothesis with good scientific grounding.",
            "key_strengths": ["Well-grounded in literature", "Clear testable predictions"],
            "key_weaknesses": ["Sample size may be limiting", "Cost considerations"],
            "improvement_suggestions": ["Expand sample size", "Consider cost-benefit"],
            "confidence_level": "high",
            "created_at": "2025-01-15T10:00:00Z",
        }
    )

    mock.get_reviews = AsyncMock(
        return_value=[
            {
                "id": "rev_abc123",
                "hypothesis_id": "hyp_abc",
                "reviewer_agent_id": "agent_reflection_1",
                "review_type": "initial",
                "decision": "accept",
                "confidence_level": "high",
                "created_at": "2025-01-15T10:00:00Z",
            },
            {
                "id": "rev_def456",
                "hypothesis_id": "hyp_def",
                "reviewer_agent_id": "agent_reflection_2",
                "review_type": "full",
                "decision": "revise",
                "confidence_level": "medium",
                "created_at": "2025-01-15T11:00:00Z",
            },
        ]
    )

    mock.get_review_statistics = AsyncMock(
        return_value=ReviewStatistics(
            hypothesis_id="hyp_abc",
            review_count=5,
            average_correctness=0.85,
            average_quality=0.80,
            average_novelty=0.75,
            average_safety=0.90,
            average_feasibility=0.82,
            average_overall=0.82,
            decision_counts={"accept": 3, "revise": 2},
            confidence_distribution={"high": 3, "medium": 2},
        )
    )

    return mock


class TestReviewSubmitCommand:
    """Tests for review submit command."""

    def test_submit_review_json_output(self, cli_runner, mock_review_manager):
        """Test review submit with JSON output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "review",
                    "submit",
                    "hyp_abc",
                    "--reviewer",
                    "agent_reflection_1",
                    "--type",
                    "initial",
                    "--decision",
                    "accept",
                    "--correctness",
                    "0.85",
                    "--quality",
                    "0.80",
                    "--novelty",
                    "0.75",
                    "--safety",
                    "0.90",
                    "--feasibility",
                    "0.85",
                    "--feedback",
                    "Strong hypothesis",
                    "--strengths",
                    "Well-grounded, Clear predictions",
                    "--weaknesses",
                    "Sample size, Cost considerations",
                    "--suggestions",
                    "Expand sample, Consider cost",
                    "--confidence",
                    "high",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["id"] == "rev_abc123"
        assert data["hypothesis_id"] == "hyp_abc"
        assert data["review_type"] == "initial"
        assert data["decision"] == "accept"
        assert data["scores"]["correctness"] == 0.85

    def test_submit_review_text_output(self, cli_runner, mock_review_manager):
        """Test review submit with text output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "review",
                    "submit",
                    "hyp_abc",
                    "--reviewer",
                    "agent_reflection_1",
                    "--type",
                    "initial",
                    "--decision",
                    "accept",
                    "--correctness",
                    "0.85",
                    "--quality",
                    "0.80",
                    "--novelty",
                    "0.75",
                    "--safety",
                    "0.90",
                    "--feasibility",
                    "0.85",
                    "--feedback",
                    "Strong hypothesis",
                    "--strengths",
                    "Well-grounded",
                    "--weaknesses",
                    "Sample size",
                    "--suggestions",
                    "Expand sample",
                    "--confidence",
                    "high",
                ],
            )

        assert result.exit_code == 0
        assert "Review submitted" in result.stdout
        assert "rev_abc123" in result.stdout
        assert "hyp_abc" in result.stdout

    def test_submit_review_validation_error(self, cli_runner, mock_review_manager):
        """Test review submit with validation error."""
        mock_review_manager.submit_review.side_effect = ValueError(
            "Invalid review_type: invalid"
        )

        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "review",
                    "submit",
                    "hyp_abc",
                    "--reviewer",
                    "agent_1",
                    "--type",
                    "invalid",
                    "--decision",
                    "accept",
                    "--correctness",
                    "0.85",
                    "--quality",
                    "0.80",
                    "--novelty",
                    "0.75",
                    "--safety",
                    "0.90",
                    "--feasibility",
                    "0.85",
                    "--feedback",
                    "Test",
                    "--strengths",
                    "Good",
                    "--weaknesses",
                    "Bad",
                    "--suggestions",
                    "Improve",
                    "--confidence",
                    "high",
                ],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Invalid review_type" in result.stdout

    def test_submit_review_parses_lists(self, cli_runner, mock_review_manager):
        """Test review submit parses comma-separated lists."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "review",
                    "submit",
                    "hyp_abc",
                    "--reviewer",
                    "agent_1",
                    "--type",
                    "initial",
                    "--decision",
                    "accept",
                    "--correctness",
                    "0.85",
                    "--quality",
                    "0.80",
                    "--novelty",
                    "0.75",
                    "--safety",
                    "0.90",
                    "--feasibility",
                    "0.85",
                    "--feedback",
                    "Test feedback",
                    "--strengths",
                    "Strength 1, Strength 2, Strength 3",
                    "--weaknesses",
                    "Weakness 1, Weakness 2",
                    "--suggestions",
                    "Suggestion 1, Suggestion 2",
                    "--confidence",
                    "high",
                ],
            )

        assert result.exit_code == 0

        # Verify lists were parsed correctly
        mock_review_manager.submit_review.assert_called_once()
        call_kwargs = mock_review_manager.submit_review.call_args[1]
        assert call_kwargs["key_strengths"] == ["Strength 1", "Strength 2", "Strength 3"]
        assert call_kwargs["key_weaknesses"] == ["Weakness 1", "Weakness 2"]
        assert call_kwargs["improvement_suggestions"] == ["Suggestion 1", "Suggestion 2"]


class TestReviewListCommand:
    """Tests for review list command."""

    def test_list_reviews_json_output(self, cli_runner, mock_review_manager):
        """Test review list with JSON output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "review",
                    "list",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert len(data) == 2
        assert data[0]["id"] == "rev_abc123"
        assert data[1]["id"] == "rev_def456"

    def test_list_reviews_with_filters(self, cli_runner, mock_review_manager):
        """Test review list with filters."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "review",
                    "list",
                    "--hypothesis-id",
                    "hyp_abc",
                    "--type",
                    "initial",
                    "--decision",
                    "accept",
                    "--min-confidence",
                    "high",
                ],
            )

        assert result.exit_code == 0

        # Verify filters were passed to manager
        mock_review_manager.get_reviews.assert_called_once()
        call_kwargs = mock_review_manager.get_reviews.call_args[1]
        assert call_kwargs["hypothesis_id"] == "hyp_abc"
        assert call_kwargs["review_type"] == "initial"
        assert call_kwargs["decision"] == "accept"
        assert call_kwargs["min_confidence"] == "high"

    def test_list_reviews_text_output(self, cli_runner, mock_review_manager):
        """Test review list with text output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "review",
                    "list",
                ],
            )

        assert result.exit_code == 0
        assert "rev_abc123" in result.stdout
        assert "rev_def456" in result.stdout

    def test_list_reviews_yaml_output(self, cli_runner, mock_review_manager):
        """Test review list with YAML output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "yaml",
                    "review",
                    "list",
                ],
            )

        assert result.exit_code == 0
        assert "id: rev_abc123" in result.stdout
        assert "hypothesis_id: hyp_abc" in result.stdout

    def test_list_reviews_error(self, cli_runner, mock_review_manager):
        """Test review list with error."""
        mock_review_manager.get_reviews.side_effect = Exception("Database error")

        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["review", "list"],
            )

        assert result.exit_code == 70  # Internal error
        assert "Failed to list reviews" in result.stdout


class TestReviewStatsCommand:
    """Tests for review stats command."""

    def test_review_stats_json_output(self, cli_runner, mock_review_manager):
        """Test review stats with JSON output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "review",
                    "stats",
                    "hyp_abc",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["hypothesis_id"] == "hyp_abc"
        assert data["review_count"] == 5
        assert data["average_scores"]["correctness"] == 0.85
        assert data["decision_counts"]["accept"] == 3

    def test_review_stats_text_output(self, cli_runner, mock_review_manager):
        """Test review stats with text output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "review",
                    "stats",
                    "hyp_abc",
                ],
            )

        assert result.exit_code == 0
        assert "Review Statistics" in result.stdout
        assert "hyp_abc" in result.stdout
        assert "Total Reviews: 5" in result.stdout
        assert "0.850" in result.stdout  # Correctness score

    def test_review_stats_yaml_output(self, cli_runner, mock_review_manager):
        """Test review stats with YAML output."""
        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "yaml",
                    "review",
                    "stats",
                    "hyp_abc",
                ],
            )

        assert result.exit_code == 0
        assert "hypothesis_id: hyp_abc" in result.stdout
        assert "review_count: 5" in result.stdout
        assert "correctness: 0.85" in result.stdout

    def test_review_stats_hypothesis_not_found(self, cli_runner, mock_review_manager):
        """Test review stats with non-existent hypothesis."""
        mock_review_manager.get_review_statistics.side_effect = ValueError(
            "Hypothesis not found: hyp_invalid"
        )

        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["review", "stats", "hyp_invalid"],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Hypothesis not found" in result.stdout

    def test_review_stats_no_reviews(self, cli_runner, mock_review_manager):
        """Test review stats with no reviews for hypothesis."""
        mock_review_manager.get_review_statistics.side_effect = ValueError(
            "No reviews found for hypothesis: hyp_abc"
        )

        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["review", "stats", "hyp_abc"],
            )

        assert result.exit_code == 64  # Input validation error
        assert "No reviews found" in result.stdout

    def test_review_stats_internal_error(self, cli_runner, mock_review_manager):
        """Test review stats with internal error."""
        mock_review_manager.get_review_statistics.side_effect = Exception(
            "Database connection failed"
        )

        with patch(
            "src.cli.commands.review.get_review_manager",
            return_value=mock_review_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["review", "stats", "hyp_abc"],
            )

        assert result.exit_code == 70  # Internal error
        assert "Failed to get review statistics" in result.stdout
