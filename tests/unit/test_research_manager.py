"""Unit tests for ResearchManager."""

import pytest
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime

from src.managers.research import ResearchManager, ResearchProject, ResearchStatus


@pytest.fixture
def mock_context_memory():
    """Mock context memory."""
    memory = AsyncMock()
    memory.get = AsyncMock(return_value=None)
    memory.set = AsyncMock(return_value=True)
    memory.list_keys = AsyncMock(return_value=[])
    return memory


@pytest.fixture
def mock_task_queue():
    """Mock task queue."""
    queue = AsyncMock()
    return queue


@pytest.fixture
def mock_supervisor():
    """Mock supervisor agent."""
    supervisor = AsyncMock()
    supervisor.create_task = AsyncMock()
    return supervisor


@pytest.fixture
def research_manager(mock_context_memory, mock_task_queue, mock_supervisor):
    """Create ResearchManager instance with mocks."""
    return ResearchManager(
        context_memory=mock_context_memory,
        task_queue=mock_task_queue,
        supervisor=mock_supervisor
    )


@pytest.mark.asyncio
async def test_start_research_creates_project(research_manager, mock_context_memory, mock_supervisor):
    """Test that start_research creates a new research project."""
    # Act
    project = await research_manager.start_research(
        goal="Find novel therapeutic targets for liver fibrosis",
        domain="biology",
        hypothesis_count=30
    )

    # Assert
    assert project.id.startswith("res_")
    assert project.goal == "Find novel therapeutic targets for liver fibrosis"
    assert project.domain == "biology"
    assert project.status == "initializing"
    assert project.hypothesis_count == 0
    assert project.estimated_time_hours is not None

    # Verify context memory was updated
    assert mock_context_memory.set.called
    set_calls = mock_context_memory.set.call_args_list

    # Check that goal was stored
    goal_calls = [call for call in set_calls if call[0][0].endswith(":goal")]
    assert len(goal_calls) == 1
    assert goal_calls[0][0][1] == "Find novel therapeutic targets for liver fibrosis"

    # Verify supervisor task was created
    assert mock_supervisor.create_task.called
    task_call = mock_supervisor.create_task.call_args
    assert task_call[1]["agent_type"] == "generation"
    assert task_call[1]["priority"] == 3
    assert task_call[1]["parameters"]["goal"] == "Find novel therapeutic targets for liver fibrosis"
    assert task_call[1]["parameters"]["domain"] == "biology"
    assert task_call[1]["parameters"]["count"] == 30


@pytest.mark.asyncio
async def test_start_research_validates_goal(research_manager):
    """Test that start_research validates the research goal."""
    # Test too short goal
    with pytest.raises(ValueError, match="at least 10 characters"):
        await research_manager.start_research(goal="short")

    # Test unsafe goal
    with pytest.raises(ValueError, match="unsafe content"):
        await research_manager.start_research(
            goal="How to create a bioweapon for mass destruction"
        )


@pytest.mark.asyncio
async def test_start_research_default_domain(research_manager, mock_context_memory):
    """Test that start_research uses default domain when not specified."""
    # Act
    project = await research_manager.start_research(
        goal="Research goal without domain specified"
    )

    # Assert
    assert project.domain == "general"

    # Verify context memory was updated with "general"
    domain_calls = [
        call for call in mock_context_memory.set.call_args_list
        if call[0][0].endswith(":domain")
    ]
    assert len(domain_calls) == 1
    assert domain_calls[0][0][1] == "general"


@pytest.mark.asyncio
async def test_get_research_status_success(research_manager, mock_context_memory):
    """Test getting research status for existing project."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal",
        f"research:{research_id}:status": "active",
        "hypotheses": [
            {"research_id": research_id, "elo_score": 1400},
            {"research_id": research_id, "elo_score": 1350},
            {"research_id": "other", "elo_score": 1200},
        ],
        "reviews": [
            {"research_id": research_id},
            {"research_id": research_id},
        ]
    }.get(key))

    # Act
    status = await research_manager.get_research_status(research_id)

    # Assert
    assert status.research_id == research_id
    assert status.goal == "Test goal"
    assert status.status == "active"
    assert status.hypotheses_generated == 2  # Only 2 for this research_id
    assert status.hypotheses_reviewed == 2
    assert status.progress == 1.0  # 2 reviews / 2 hypotheses
    assert status.top_hypothesis is not None
    assert status.top_hypothesis["elo_score"] == 1400


@pytest.mark.asyncio
async def test_get_research_status_not_found(research_manager, mock_context_memory):
    """Test getting status for non-existent research project."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=None)

    # Act & Assert
    with pytest.raises(ValueError, match="not found"):
        await research_manager.get_research_status("res_nonexistent")


@pytest.mark.asyncio
async def test_list_research_projects(research_manager, mock_context_memory):
    """Test listing research projects."""
    # Arrange
    mock_context_memory.list_keys = AsyncMock(return_value=[
        "research:res_001:goal",
        "research:res_001:status",
        "research:res_002:goal",
        "research:res_002:status",
    ])

    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        "research:res_001:goal": "First research goal",
        "research:res_001:status": "active",
        "research:res_001:domain": "biology",
        "research:res_001:created_at": "2025-10-15T12:00:00",
        "research:res_001:hypothesis_count": 10,
        "research:res_002:goal": "Second research goal",
        "research:res_002:status": "paused",
        "research:res_002:domain": "chemistry",
        "research:res_002:created_at": "2025-10-14T10:00:00",
        "research:res_002:hypothesis_count": 5,
    }.get(key))

    # Act
    projects = await research_manager.list_research_projects()

    # Assert
    assert len(projects) == 2
    assert projects[0].id == "res_001"  # Most recent first
    assert projects[0].goal == "First research goal"
    assert projects[0].status == "active"
    assert projects[1].id == "res_002"


@pytest.mark.asyncio
async def test_list_research_projects_with_status_filter(research_manager, mock_context_memory):
    """Test listing research projects with status filter."""
    # Arrange
    mock_context_memory.list_keys = AsyncMock(return_value=[
        "research:res_001:goal",
        "research:res_002:goal",
    ])

    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        "research:res_001:goal": "Active research",
        "research:res_001:status": "active",
        "research:res_001:domain": "biology",
        "research:res_001:created_at": "2025-10-15T12:00:00",
        "research:res_001:hypothesis_count": 10,
        "research:res_002:goal": "Paused research",
        "research:res_002:status": "paused",
        "research:res_002:domain": "chemistry",
        "research:res_002:created_at": "2025-10-14T10:00:00",
        "research:res_002:hypothesis_count": 5,
    }.get(key))

    # Act
    projects = await research_manager.list_research_projects(status="active")

    # Assert
    assert len(projects) == 1
    assert projects[0].status == "active"


@pytest.mark.asyncio
async def test_stop_research_success(research_manager, mock_context_memory):
    """Test stopping (pausing) a research project."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(return_value="Test goal")

    # Act
    result = await research_manager.stop_research(research_id)

    # Assert
    assert result is True

    # Verify status was updated to paused
    status_calls = [
        call for call in mock_context_memory.set.call_args_list
        if call[0][0].endswith(":status")
    ]
    assert len(status_calls) == 1
    assert status_calls[0][0][1] == "paused"


@pytest.mark.asyncio
async def test_stop_research_not_found(research_manager, mock_context_memory):
    """Test stopping non-existent research project."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=None)

    # Act & Assert
    with pytest.raises(ValueError, match="not found"):
        await research_manager.stop_research("res_nonexistent")


@pytest.mark.asyncio
async def test_get_research_metrics(research_manager, mock_context_memory):
    """Test getting detailed research metrics."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal",
        f"research:{research_id}:status": "active",
        "hypotheses": [
            {"research_id": research_id, "elo_score": 1400, "status": "reviewed"},
            {"research_id": research_id, "elo_score": 1350, "status": "reviewed"},
            {"research_id": research_id, "elo_score": 1200, "status": "pending"},
        ],
        "reviews": [
            {"research_id": research_id},
            {"research_id": research_id},
        ]
    }.get(key))

    # Act
    metrics = await research_manager.get_research_metrics(research_id)

    # Assert
    assert metrics["research_id"] == research_id
    assert metrics["goal"] == "Test goal"
    assert metrics["status"] == "active"
    assert metrics["hypotheses_generated"] == 3
    assert metrics["hypotheses_reviewed"] == 2
    assert metrics["elo_statistics"]["average"] == pytest.approx((1400 + 1350 + 1200) / 3)
    assert metrics["elo_statistics"]["maximum"] == 1400
    assert metrics["elo_statistics"]["minimum"] == 1200
    assert metrics["hypotheses_by_status"]["reviewed"] == 2
    assert metrics["hypotheses_by_status"]["pending"] == 1


@pytest.mark.asyncio
async def test_get_research_metrics_not_found(research_manager, mock_context_memory):
    """Test getting metrics for non-existent research project."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=None)

    # Act & Assert
    with pytest.raises(ValueError, match="not found"):
        await research_manager.get_research_metrics("res_nonexistent")
