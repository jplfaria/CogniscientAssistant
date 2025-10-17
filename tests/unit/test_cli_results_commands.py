"""Unit tests for CLI results commands."""

import json
import pytest
from typer.testing import CliRunner
from unittest.mock import AsyncMock, MagicMock, patch, mock_open

from src.cli.main import app


@pytest.fixture
def cli_runner():
    """Create CLI test runner."""
    return CliRunner()


@pytest.fixture
def mock_research_manager():
    """Create a mock ResearchManager."""
    mock = MagicMock()

    # Mock async methods
    mock.context_memory = MagicMock()
    mock.context_memory.initialize = AsyncMock()

    mock.get_research_metrics = AsyncMock(
        return_value={
            "research_id": "res_abc123",
            "goal": "Find treatments for liver fibrosis",
            "status": "active",
            "progress": 0.85,
            "hypotheses_generated": 47,
            "hypotheses_reviewed": 40,
            "elo_statistics": {"average": 1315.5, "maximum": 1432.0, "minimum": 1050.0},
            "hypotheses_by_status": {"reviewed": 40, "pending": 7},
            "top_hypothesis": {
                "id": "hyp_abc",
                "summary": "Target KDM4A demethylase",
                "elo_score": 1432.0,
            },
        }
    )

    return mock


@pytest.fixture
def mock_hypothesis_manager():
    """Create a mock HypothesisManager."""
    mock = MagicMock()

    # Mock async methods
    mock.context_memory = MagicMock()
    mock.context_memory.initialize = AsyncMock()

    mock.list_hypotheses = AsyncMock(
        return_value=[
            {
                "id": "hyp_abc",
                "research_id": "res_abc123",
                "summary": "Target KDM4A demethylase to reverse stellate cell activation",
                "description": "Based on literature showing KDM4A upregulation in fibrotic tissue",
                "protocol": "Screen small molecule inhibitors for KDM4A",
                "elo_score": 1432.0,
                "status": "reviewed",
            },
            {
                "id": "hyp_def",
                "research_id": "res_abc123",
                "summary": "Inhibit DNMT3B to prevent hepatocyte transition",
                "description": "Novel connection between DNA methylation and cellular phenotype",
                "protocol": "Test DNMT3B knockdown in organoid models",
                "elo_score": 1398.0,
                "status": "reviewed",
            },
            {
                "id": "hyp_ghi",
                "research_id": "res_abc123",
                "summary": "Block TGF-β signaling pathway",
                "description": "Well-established fibrosis pathway",
                "protocol": "Use TGF-β receptor inhibitors",
                "elo_score": 1365.0,
                "status": "pending",
            },
        ]
    )

    return mock


class TestResultsTopCommand:
    """Tests for results top command."""

    def test_results_top_json_output(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results top with JSON output."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "results",
                    "top",
                    "res_abc123",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert len(data) == 3
        assert data[0]["id"] == "hyp_abc"
        assert data[0]["elo_score"] == 1432.0

    def test_results_top_text_output(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results top with text output."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "results",
                    "top",
                    "res_abc123",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        assert "Top 3 Hypotheses" in result.stdout
        assert "hyp_abc" in result.stdout
        assert "1432" in result.stdout

    def test_results_top_no_hypotheses(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results top with no hypotheses."""
        mock_hypothesis_manager.list_hypotheses = AsyncMock(return_value=[])

        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "top", "res_abc123"],
            )

        assert result.exit_code == 0
        assert "No hypotheses found" in result.stdout

    def test_results_top_error(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results top with error."""
        mock_hypothesis_manager.list_hypotheses.side_effect = Exception("Database error")

        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "top", "res_abc123"],
            )

        assert result.exit_code == 70  # Internal error
        assert "Failed to get top hypotheses" in result.stdout


class TestResultsSummaryCommand:
    """Tests for results summary command."""

    def test_results_summary_json_output(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results summary with JSON output."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "json",
                    "results",
                    "summary",
                    "res_abc123",
                ],
            )

        assert result.exit_code == 0
        data = json.loads(result.stdout)
        assert data["research_id"] == "res_abc123"
        assert data["hypotheses_generated"] == 47
        assert "top_5_hypotheses" in data
        assert len(data["top_5_hypotheses"]) == 3  # Limited by mock data

    def test_results_summary_text_output(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results summary with text output."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "summary", "res_abc123"],
            )

        assert result.exit_code == 0
        assert "Research Summary" in result.stdout
        assert "res_abc123" in result.stdout
        assert "Find treatments for liver fibrosis" in result.stdout
        assert "ELO Statistics" in result.stdout
        assert "Top 5 Hypotheses" in result.stdout

    def test_results_summary_research_not_found(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results summary with non-existent research."""
        mock_research_manager.get_research_metrics.side_effect = ValueError(
            "Research project not found: res_invalid"
        )

        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "summary", "res_invalid"],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Research project not found" in result.stdout

    def test_results_summary_yaml_output(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results summary with YAML output."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "--format",
                    "yaml",
                    "results",
                    "summary",
                    "res_abc123",
                ],
            )

        assert result.exit_code == 0
        assert "research_id: res_abc123" in result.stdout
        assert "hypotheses_generated: 47" in result.stdout
        assert "top_5_hypotheses:" in result.stdout


class TestResultsExportCommand:
    """Tests for results export command."""

    def test_results_export_markdown_stdout(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export markdown to stdout."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "results",
                    "export",
                    "res_abc123",
                    "--export-format",
                    "markdown",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        assert "# Research Results: res_abc123" in result.stdout
        assert "## Research Goal" in result.stdout
        assert "Find treatments for liver fibrosis" in result.stdout
        assert "## Top 3 Hypotheses" in result.stdout

    def test_results_export_json_to_file(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export JSON to file."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ), patch("builtins.open", mock_open()) as mock_file:
            result = cli_runner.invoke(
                app,
                [
                    "results",
                    "export",
                    "res_abc123",
                    "--output",
                    "results.json",
                    "--export-format",
                    "json",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        assert "Results exported to: results.json" in result.stdout
        mock_file.assert_called_once_with("results.json", "w")

    def test_results_export_with_protocols(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export with protocols included."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "results",
                    "export",
                    "res_abc123",
                    "--export-format",
                    "markdown",
                    "--include-protocols",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        assert "**Experimental Protocol**" in result.stdout
        assert "Screen small molecule inhibitors for KDM4A" in result.stdout

    def test_results_export_yaml_format(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export with YAML format."""
        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                [
                    "results",
                    "export",
                    "res_abc123",
                    "--export-format",
                    "yaml",
                    "--top-n",
                    "3",
                ],
            )

        assert result.exit_code == 0
        assert "research_id: res_abc123" in result.stdout
        assert "top_hypotheses:" in result.stdout

    def test_results_export_research_not_found(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export with non-existent research."""
        mock_research_manager.get_research_metrics.side_effect = ValueError(
            "Research project not found: res_invalid"
        )

        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "export", "res_invalid"],
            )

        assert result.exit_code == 64  # Input validation error
        assert "Research project not found" in result.stdout

    def test_results_export_error(
        self, cli_runner, mock_research_manager, mock_hypothesis_manager
    ):
        """Test results export with error."""
        mock_research_manager.get_research_metrics.side_effect = Exception(
            "Database error"
        )

        with patch(
            "src.cli.commands.results.get_research_manager",
            return_value=mock_research_manager,
        ), patch(
            "src.cli.commands.results.get_hypothesis_manager",
            return_value=mock_hypothesis_manager,
        ):
            result = cli_runner.invoke(
                app,
                ["results", "export", "res_abc123"],
            )

        assert result.exit_code == 70  # Internal error
        assert "Failed to export results" in result.stdout
