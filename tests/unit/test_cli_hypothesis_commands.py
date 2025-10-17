"""Unit tests for CLI hypothesis commands."""

import json
import pytest
from typer.testing import CliRunner
from unittest.mock import AsyncMock, MagicMock, patch

from src.cli.main import app


@pytest.fixture
def cli_runner():
    """Create CLI test runner."""
    return CliRunner()


@pytest.fixture
def mock_hypothesis_manager():
    """Create a mock HypothesisManager."""
    mock = MagicMock()

    # Mock async methods
    mock.context_memory = MagicMock()
    mock.context_memory.initialize = AsyncMock()

    mock.list_hypotheses = AsyncMock(return_value=[
        {
            "id": "hyp_abc",
            "research_id": "res_123",
            "summary": "Test hypothesis 1",
            "elo_score": 1432,
            "status": "reviewed",
            "created_at": "2025-01-01T00:00:00Z"
        },
        {
            "id": "hyp_def",
            "research_id": "res_123",
            "summary": "Test hypothesis 2",
            "elo_score": 1398,
            "status": "pending",
            "created_at": "2025-01-01T00:01:00Z"
        }
    ])

    mock.get_hypothesis = AsyncMock(return_value={
        "id": "hyp_abc",
        "research_id": "res_123",
        "summary": "Test hypothesis",
        "description": "Detailed description",
        "protocol": "Experimental protocol",
        "elo_score": 1432,
        "reviewed": True,
        "evolved": False,
        "created_at": "2025-01-01T00:00:00Z"
    })

    mock.generate_hypotheses = AsyncMock(return_value=[{
        "task_id": "task_abc",
        "research_id": "res_123",
        "status": "submitted",
        "count": 10,
        "method": "literature_based"
    }])

    mock.evolve_hypothesis = AsyncMock(return_value={
        "task_id": "task_def",
        "original_hypothesis_id": "hyp_abc",
        "strategy": "refine",
        "status": "submitted"
    })

    mock.submit_custom_hypothesis = AsyncMock(return_value={
        "id": "hyp_custom",
        "research_id": "res_123",
        "summary": "Custom hypothesis",
        "category": "mechanistic",
        "elo_score": 1000,
        "status": "pending"
    })

    return mock


class TestHypothesesListCommand:
    """Tests for hypotheses list command."""

    def test_list_hypotheses_json_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses list with JSON output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "list",
                    "--research-id", "res_123",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert len(data) == 2
        assert data[0]["id"] == "hyp_abc"
        assert data[0]["elo_score"] == 1432

    def test_list_hypotheses_with_filters(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses list with filters."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "list",
                    "--research-id", "res_123",
                    "--min-elo", "1400",
                    "--status", "reviewed",
                ],
            )

        assert result.exit_code == 0

        # Verify filters were passed to manager
        mock_hypothesis_manager.list_hypotheses.assert_called_once()
        call_kwargs = mock_hypothesis_manager.list_hypotheses.call_args[1]
        assert call_kwargs["min_elo"] == 1400
        assert call_kwargs["status"] == "reviewed"

    def test_list_hypotheses_field_filtering(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses list with field filtering."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "list",
                    "--research-id", "res_123",
                    "--fields", "id,summary",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)

        # Verify only specified fields are present
        assert "id" in data[0]
        assert "summary" in data[0]
        # Other fields should be filtered out
        assert "elo_score" not in data[0]

    def test_list_hypotheses_text_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses list with text output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "hypotheses", "list",
                    "--research-id", "res_123",
                ],
            )

        assert result.exit_code == 0
        assert "hyp_abc" in result.stdout
        assert "Test hypothesis 1" in result.stdout
        assert "1432" in result.stdout


class TestHypothesesShowCommand:
    """Tests for hypotheses show command."""

    def test_show_hypothesis_json_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses show with JSON output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "show", "hyp_abc",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["id"] == "hyp_abc"
        assert data["summary"] == "Test hypothesis"
        assert data["elo_score"] == 1432

    def test_show_hypothesis_not_found(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses show with non-existent ID."""
        mock_hypothesis_manager.get_hypothesis.side_effect = ValueError("Hypothesis not found")

        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["hypotheses", "show", "hyp_invalid"],
            )

        assert result.exit_code == 70  # Internal error
        assert "Failed to show hypothesis" in result.stdout

    def test_show_hypothesis_text_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses show with text output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["hypotheses", "show", "hyp_abc"],
            )

        assert result.exit_code == 0
        assert "Test hypothesis" in result.stdout
        assert "Detailed description" in result.stdout
        assert "Experimental protocol" in result.stdout


class TestHypothesesGenerateCommand:
    """Tests for hypotheses generate command."""

    def test_generate_hypotheses_json_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses generate with JSON output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "generate",
                    "--research-id", "res_123",
                    "--count", "10",
                ],
            )

        assert result.exit_code == 0
        # generate_hypotheses returns a list, we need the first item
        data = json.loads(result.stdout)
        assert data["task_id"] == "task_abc"
        assert data["research_id"] == "res_123"
        assert data["status"] == "submitted"

    def test_generate_hypotheses_with_method(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses generate with specific method."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "generate",
                    "--research-id", "res_123",
                    "--count", "5",
                    "--method", "debate",
                ],
            )

        assert result.exit_code == 0

        # Verify method was passed to manager
        mock_hypothesis_manager.generate_hypotheses.assert_called_once()
        call_kwargs = mock_hypothesis_manager.generate_hypotheses.call_args[1]
        assert call_kwargs["method"] == "debate"

    def test_generate_hypotheses_validation_error(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses generate with validation error."""
        mock_hypothesis_manager.generate_hypotheses.side_effect = ValueError(
            "Research not found"
        )

        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "hypotheses", "generate",
                    "--research-id", "res_invalid",
                ],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Research not found" in result.stdout


class TestHypothesesEvolveCommand:
    """Tests for hypotheses evolve command."""

    def test_evolve_hypothesis_json_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses evolve with JSON output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "evolve", "hyp_abc",
                    "--strategy", "refine",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["task_id"] == "task_def"
        assert data["original_hypothesis_id"] == "hyp_abc"
        assert data["strategy"] == "refine"

    def test_evolve_hypothesis_with_strategy(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses evolve with different strategies."""
        strategies = ["refine", "combine", "simplify", "paradigm_shift"]

        for strategy in strategies:
            with patch(
                "src.cli.commands.hypotheses.get_hypothesis_manager",
                return_value=mock_hypothesis_manager,
            ):
                result = cli_runner.invoke(
                    app,
                    [
                        "--format", "json",
                        "hypotheses", "evolve", "hyp_abc",
                        "--strategy", strategy,
                    ],
                )

            assert result.exit_code == 0

    def test_evolve_hypothesis_not_found(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses evolve with non-existent ID."""
        mock_hypothesis_manager.evolve_hypothesis.side_effect = ValueError(
            "Hypothesis not found"
        )

        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["hypotheses", "evolve", "hyp_invalid"],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Hypothesis not found" in result.stdout


class TestHypothesesSubmitCommand:
    """Tests for hypotheses submit command."""

    def test_submit_hypothesis_json_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses submit with JSON output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "submit",
                    "--research-id", "res_123",
                    "--summary", "Custom hypothesis summary",
                    "--category", "mechanistic",
                    "--description", "This is a detailed description of my custom hypothesis that is at least 50 characters long",
                    "--novelty", "This is novel because it proposes a new mechanism",
                    "--assumptions", "Assumption 1, Assumption 2, Assumption 3",
                    "--confidence", "0.8",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["id"] == "hyp_custom"
        assert data["research_id"] == "res_123"
        assert data["category"] == "mechanistic"

    def test_submit_hypothesis_validation_error(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses submit with validation error."""
        mock_hypothesis_manager.submit_custom_hypothesis.side_effect = ValueError(
            "Summary must be at least 10 characters"
        )

        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "hypotheses", "submit",
                    "--research-id", "res_123",
                    "--summary", "Short",
                    "--category", "mechanistic",
                    "--description", "Description",
                    "--novelty", "Novel",
                    "--assumptions", "Assumption 1",
                ],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Summary must be at least 10 characters" in result.stdout

    def test_submit_hypothesis_parses_assumptions(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses submit parses comma-separated assumptions."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format", "json",
                    "hypotheses", "submit",
                    "--research-id", "res_123",
                    "--summary", "Custom hypothesis summary",
                    "--category", "mechanistic",
                    "--description", "This is a detailed description of my custom hypothesis that is at least 50 characters long",
                    "--novelty", "This is novel because it proposes a new mechanism",
                    "--assumptions", "Assumption 1, Assumption 2, Assumption 3",
                ],
            )

        assert result.exit_code == 0

        # Verify assumptions were parsed correctly
        mock_hypothesis_manager.submit_custom_hypothesis.assert_called_once()
        call_kwargs = mock_hypothesis_manager.submit_custom_hypothesis.call_args[1]
        assert call_kwargs["assumptions"] == [
            "Assumption 1",
            "Assumption 2",
            "Assumption 3",
        ]

    def test_submit_hypothesis_text_output(self, cli_runner, mock_hypothesis_manager):
        """Test hypotheses submit with text output."""
        with patch(
            "src.cli.commands.hypotheses.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "hypotheses", "submit",
                    "--research-id", "res_123",
                    "--summary", "Custom hypothesis summary",
                    "--category", "mechanistic",
                    "--description", "This is a detailed description of my custom hypothesis that is at least 50 characters long",
                    "--novelty", "This is novel because it proposes a new mechanism",
                    "--assumptions", "Assumption 1, Assumption 2",
                ],
            )

        assert result.exit_code == 0
        assert "Custom hypothesis submitted" in result.stdout
        assert "hyp_custom" in result.stdout
