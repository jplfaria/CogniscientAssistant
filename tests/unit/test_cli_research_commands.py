"""Unit tests for CLI research commands."""

import pytest
import json
from typer.testing import CliRunner
from unittest.mock import AsyncMock, MagicMock, patch

from src.cli.main import app


@pytest.fixture
def cli_runner():
    """Create CLI runner."""
    return CliRunner()


@pytest.fixture
def mock_research_manager():
    """Create mock ResearchManager."""
    manager = MagicMock()
    manager.context_memory = MagicMock()
    manager.context_memory.initialize = AsyncMock()
    manager.start_research = AsyncMock()
    manager.get_status = AsyncMock()
    manager.list_research = AsyncMock()
    manager.pause_research = AsyncMock()
    manager.resume_research = AsyncMock()
    manager.stop_research = AsyncMock()
    return manager


@patch("src.cli.commands.research.get_research_manager")
def test_research_start_json_output(mock_get_manager, cli_runner, mock_research_manager):
    """Test research start with JSON output."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.start_research.return_value = {
        "research_id": "res_test123",
        "status": "initializing",
        "goal": "Test goal for research",
        "domain": "biology",
        "hypothesis_count": 0,
        "estimated_time_hours": 2.5,
    }

    # Run command (note: --format must come before subcommand as it's a global option)
    result = cli_runner.invoke(
        app,
        [
            "--format",
            "json",
            "research",
            "start",
            "Test goal for research",
            "--domain",
            "biology",
        ],
    )

    # Assertions
    assert result.exit_code == 0
    # Clean output (Rich console may add formatting)
    cleaned_output = result.stdout.replace("\n", "")
    data = json.loads(cleaned_output)
    assert data["research_id"] == "res_test123"
    assert data["goal"] == "Test goal for research"
    assert data["domain"] == "biology"


@patch("src.cli.commands.research.get_research_manager")
def test_research_start_invalid_goal(mock_get_manager, cli_runner, mock_research_manager):
    """Test research start with too-short goal."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager

    # Run command with short goal
    result = cli_runner.invoke(app, ["--format", "json", "research", "start", "short"])

    # Should fail with exit code 64 (input data error)
    assert result.exit_code == 64
    assert "too short" in result.stdout.lower()


@patch("src.cli.commands.research.get_research_manager")
def test_research_status_json(mock_get_manager, cli_runner, mock_research_manager):
    """Test research status with JSON output."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.get_status.return_value = {
        "research_id": "res_test123",
        "goal": "Test research goal",
        "status": "active",
        "domain": "biology",
        "progress": 0.67,
        "hypotheses_generated": 20,
        "hypotheses_reviewed": 15,
        "hypotheses_in_tournament": 10,
        "created_at": "2025-01-01T00:00:00",
        "last_update": "2025-01-01T01:00:00",
        "estimated_completion_minutes": 30,
        "top_hypothesis": {
            "id": "hyp_abc123",
            "summary": "Test hypothesis summary",
            "elo_score": 1450,
            "status": "reviewed",
        },
    }

    # Run command
    result = cli_runner.invoke(
        app, ["--format", "json", "research", "status", "res_test123", ]
    )

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert data["research_id"] == "res_test123"
    assert data["progress"] == 0.67
    assert data["hypotheses_generated"] == 20


@patch("src.cli.commands.research.get_research_manager")
def test_research_status_not_found(mock_get_manager, cli_runner, mock_research_manager):
    """Test research status with non-existent ID."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.get_status.return_value = None

    # Run command
    result = cli_runner.invoke(app, ["--format", "json", "research", "status", "res_invalid"])

    # Should fail with exit code 1
    assert result.exit_code == 1
    assert "not found" in result.stdout.lower()


@patch("src.cli.commands.research.get_research_manager")
def test_research_list_json(mock_get_manager, cli_runner, mock_research_manager):
    """Test research list with JSON output."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.list_research.return_value = [
        {
            "research_id": "res_001",
            "goal": "First research",
            "status": "active",
            "domain": "biology",
            "hypothesis_count": 15,
            "created_at": "2025-01-01T00:00:00",
        },
        {
            "research_id": "res_002",
            "goal": "Second research",
            "status": "completed",
            "domain": "chemistry",
            "hypothesis_count": 25,
            "created_at": "2025-01-02T00:00:00",
        },
    ]

    # Run command
    result = cli_runner.invoke(app, ["--format", "json", "research", "list", ])

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert len(data) == 2
    assert data[0]["research_id"] == "res_001"
    assert data[1]["research_id"] == "res_002"


@patch("src.cli.commands.research.get_research_manager")
def test_research_list_with_status_filter(
    mock_get_manager, cli_runner, mock_research_manager
):
    """Test research list with status filter."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.list_research.return_value = [
        {
            "research_id": "res_001",
            "goal": "Active research",
            "status": "active",
            "domain": "biology",
            "hypothesis_count": 15,
            "created_at": "2025-01-01T00:00:00",
        }
    ]

    # Run command with filter
    result = cli_runner.invoke(
        app, ["--format", "json", "research", "list", "--status", "active", ]
    )

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert len(data) == 1
    assert data[0]["status"] == "active"


@patch("src.cli.commands.research.get_research_manager")
def test_research_pause(mock_get_manager, cli_runner, mock_research_manager):
    """Test research pause command."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.pause_research.return_value = True

    # Run command
    result = cli_runner.invoke(
        app, ["--format", "json", "research", "pause", "res_test123", ]
    )

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert data["research_id"] == "res_test123"
    assert data["status"] == "paused"


@patch("src.cli.commands.research.get_research_manager")
def test_research_resume(mock_get_manager, cli_runner, mock_research_manager):
    """Test research resume command."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.resume_research.return_value = True

    # Run command
    result = cli_runner.invoke(
        app, ["--format", "json", "research", "resume", "res_test123", ]
    )

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert data["research_id"] == "res_test123"
    assert data["status"] == "active"


@patch("src.cli.commands.research.get_research_manager")
def test_research_stop(mock_get_manager, cli_runner, mock_research_manager):
    """Test research stop command."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.stop_research.return_value = True

    # Run command
    result = cli_runner.invoke(
        app, ["--format", "json", "research", "stop", "res_test123", ]
    )

    # Assertions
    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert data["research_id"] == "res_test123"
    assert data["status"] == "stopped"


@patch("src.cli.commands.research.get_research_manager")
def test_research_pause_not_found(mock_get_manager, cli_runner, mock_research_manager):
    """Test pause with non-existent research."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.pause_research.return_value = False

    # Run command
    result = cli_runner.invoke(app, ["--format", "json", "research", "pause", "res_invalid"])

    # Should fail
    assert result.exit_code == 1
    assert "not found" in result.stdout.lower()


@patch("src.cli.commands.research.get_research_manager")
def test_research_status_text_output(mock_get_manager, cli_runner, mock_research_manager):
    """Test research status with text output format."""
    # Setup mock
    mock_get_manager.return_value = mock_research_manager
    mock_research_manager.get_status.return_value = {
        "research_id": "res_test123",
        "goal": "Test research goal",
        "status": "active",
        "domain": "biology",
        "progress": 0.67,
        "hypotheses_generated": 20,
        "hypotheses_reviewed": 15,
        "hypotheses_in_tournament": 10,
        "created_at": "2025-01-01T00:00:00",
        "last_update": "2025-01-01T01:00:00",
        "top_hypothesis": {
            "id": "hyp_abc123",
            "summary": "Test hypothesis",
            "elo_score": 1450,
            "status": "reviewed",
        },
    }

    # Run command (text is default format - don't specify format)
    result = cli_runner.invoke(app, ["research", "status", "res_test123"])

    # Assertions
    assert result.exit_code == 0
    assert "Test research goal" in result.stdout
    assert "67% complete" in result.stdout
    assert "Generated: 20" in result.stdout
    assert "Top Hypothesis:" in result.stdout
