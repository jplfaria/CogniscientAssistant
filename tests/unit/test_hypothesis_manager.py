"""Unit tests for HypothesisManager."""

import pytest
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime
from uuid import uuid4

from src.managers.hypotheses import HypothesisManager


@pytest.fixture
def mock_context_memory():
    """Mock context memory."""
    memory = AsyncMock()
    memory.get = AsyncMock(return_value=None)
    memory.set = AsyncMock(return_value=True)
    return memory


@pytest.fixture
def mock_supervisor():
    """Mock supervisor agent."""
    supervisor = AsyncMock()
    supervisor.create_task = AsyncMock()
    # Return a mock task with an ID
    mock_task = MagicMock()
    mock_task.id = str(uuid4())
    supervisor.create_task.return_value = mock_task
    return supervisor


@pytest.fixture
def hypothesis_manager(mock_context_memory, mock_supervisor):
    """Create HypothesisManager instance with mocks."""
    return HypothesisManager(
        context_memory=mock_context_memory,
        supervisor=mock_supervisor
    )


@pytest.mark.asyncio
async def test_generate_hypotheses_creates_task(hypothesis_manager, mock_context_memory, mock_supervisor):
    """Test that generate_hypotheses creates a generation task."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Find novel therapeutic targets",
        f"research:{research_id}:domain": "biology"
    }.get(key))

    # Act
    result = await hypothesis_manager.generate_hypotheses(
        research_id=research_id,
        count=10,
        method="literature_based"
    )

    # Assert
    assert mock_supervisor.create_task.called
    task_call = mock_supervisor.create_task.call_args
    assert task_call[1]["agent_type"] == "generation"
    assert task_call[1]["priority"] == 3
    assert task_call[1]["parameters"]["research_id"] == research_id
    assert task_call[1]["parameters"]["count"] == 10
    assert task_call[1]["parameters"]["method"] == "literature_based"

    # Check result
    assert len(result) == 1
    assert result[0]["research_id"] == research_id
    assert result[0]["status"] == "submitted"


@pytest.mark.asyncio
async def test_generate_hypotheses_validates_count(hypothesis_manager):
    """Test that generate_hypotheses validates count parameter."""
    # Test count > 50
    with pytest.raises(ValueError, match="Maximum 50 hypotheses"):
        await hypothesis_manager.generate_hypotheses("res_123", count=51)

    # Test count < 1
    with pytest.raises(ValueError, match="at least 1 hypothesis"):
        await hypothesis_manager.generate_hypotheses("res_123", count=0)


@pytest.mark.asyncio
async def test_generate_hypotheses_validates_research_exists(hypothesis_manager, mock_context_memory):
    """Test that generate_hypotheses validates research project exists."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=None)

    # Act & Assert
    with pytest.raises(ValueError, match="Research not found"):
        await hypothesis_manager.generate_hypotheses("res_nonexistent", count=10)


@pytest.mark.asyncio
async def test_get_hypothesis_retrieves_from_memory(hypothesis_manager, mock_context_memory):
    """Test that get_hypothesis retrieves hypothesis from context memory."""
    # Arrange
    hypothesis_id = str(uuid4())
    mock_hypotheses = [
        {"id": hypothesis_id, "summary": "Test hypothesis", "elo_score": 1400},
        {"id": str(uuid4()), "summary": "Other hypothesis", "elo_score": 1200}
    ]
    mock_context_memory.get = AsyncMock(return_value=mock_hypotheses)

    # Act
    result = await hypothesis_manager.get_hypothesis(hypothesis_id)

    # Assert
    assert result is not None
    assert result["id"] == hypothesis_id
    assert result["summary"] == "Test hypothesis"


@pytest.mark.asyncio
async def test_get_hypothesis_raises_if_not_found(hypothesis_manager, mock_context_memory):
    """Test that get_hypothesis raises ValueError if hypothesis not found."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=[])

    # Act & Assert
    with pytest.raises(ValueError, match="Hypothesis not found"):
        await hypothesis_manager.get_hypothesis("hyp_nonexistent")


@pytest.mark.asyncio
async def test_list_hypotheses_applies_filters(hypothesis_manager, mock_context_memory):
    """Test that list_hypotheses applies filters correctly."""
    # Arrange
    research_id = "res_abc123"
    mock_hypotheses = [
        {
            "id": "hyp1",
            "research_id": research_id,
            "elo_score": 1400,
            "status": "reviewed",
            "category": "mechanistic"
        },
        {
            "id": "hyp2",
            "research_id": research_id,
            "elo_score": 1300,
            "status": "pending",
            "category": "therapeutic"
        },
        {
            "id": "hyp3",
            "research_id": research_id,
            "elo_score": 1500,
            "status": "reviewed",
            "category": "mechanistic"
        },
        {
            "id": "hyp4",
            "research_id": "other_research",
            "elo_score": 1600,
            "status": "reviewed",
            "category": "mechanistic"
        }
    ]

    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal",
        "hypotheses": mock_hypotheses
    }.get(key))

    # Act - Filter by min_elo and status
    result = await hypothesis_manager.list_hypotheses(
        research_id=research_id,
        min_elo=1350,
        status="reviewed"
    )

    # Assert
    assert len(result) == 2  # hyp1 and hyp3
    assert all(h["status"] == "reviewed" for h in result)
    assert all(h["elo_score"] >= 1350 for h in result)
    assert all(h["research_id"] == research_id for h in result)


@pytest.mark.asyncio
async def test_list_hypotheses_sorts_by_elo(hypothesis_manager, mock_context_memory):
    """Test that list_hypotheses sorts by ELO score by default."""
    # Arrange
    research_id = "res_abc123"
    mock_hypotheses = [
        {"id": "hyp1", "research_id": research_id, "elo_score": 1300},
        {"id": "hyp2", "research_id": research_id, "elo_score": 1500},
        {"id": "hyp3", "research_id": research_id, "elo_score": 1400}
    ]

    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal",
        "hypotheses": mock_hypotheses
    }.get(key))

    # Act
    result = await hypothesis_manager.list_hypotheses(research_id=research_id)

    # Assert
    assert len(result) == 3
    assert result[0]["id"] == "hyp2"  # Highest ELO (1500)
    assert result[1]["id"] == "hyp3"  # Middle ELO (1400)
    assert result[2]["id"] == "hyp1"  # Lowest ELO (1300)


@pytest.mark.asyncio
async def test_list_hypotheses_filters_by_category(hypothesis_manager, mock_context_memory):
    """Test that list_hypotheses filters by category."""
    # Arrange
    research_id = "res_abc123"
    mock_hypotheses = [
        {"id": "hyp1", "research_id": research_id, "category": "mechanistic", "elo_score": 1400},
        {"id": "hyp2", "research_id": research_id, "category": "therapeutic", "elo_score": 1500},
        {"id": "hyp3", "research_id": research_id, "category": "mechanistic", "elo_score": 1300}
    ]

    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal",
        "hypotheses": mock_hypotheses
    }.get(key))

    # Act
    result = await hypothesis_manager.list_hypotheses(
        research_id=research_id,
        category="mechanistic"
    )

    # Assert
    assert len(result) == 2
    assert all(h["category"] == "mechanistic" for h in result)


@pytest.mark.asyncio
async def test_evolve_hypothesis_creates_evolution_task(hypothesis_manager, mock_context_memory, mock_supervisor):
    """Test that evolve_hypothesis creates an evolution task."""
    # Arrange
    hypothesis_id = "hyp_abc123"
    mock_hypotheses = [
        {
            "id": hypothesis_id,
            "research_id": "res_123",
            "summary": "Test hypothesis"
        }
    ]
    mock_context_memory.get = AsyncMock(return_value=mock_hypotheses)

    # Act
    result = await hypothesis_manager.evolve_hypothesis(
        hypothesis_id=hypothesis_id,
        strategy="refine"
    )

    # Assert
    assert mock_supervisor.create_task.called
    task_call = mock_supervisor.create_task.call_args
    assert task_call[1]["agent_type"] == "evolution"
    assert task_call[1]["priority"] == 2
    assert task_call[1]["parameters"]["hypothesis_id"] == hypothesis_id
    assert task_call[1]["parameters"]["strategy"] == "refine"

    # Check result
    assert result["original_hypothesis_id"] == hypothesis_id
    assert result["strategy"] == "refine"
    assert result["status"] == "submitted"


@pytest.mark.asyncio
async def test_evolve_hypothesis_validates_strategy(hypothesis_manager, mock_context_memory):
    """Test that evolve_hypothesis validates strategy parameter."""
    # Arrange
    hypothesis_id = "hyp_abc123"
    mock_hypotheses = [{"id": hypothesis_id, "research_id": "res_123"}]
    mock_context_memory.get = AsyncMock(return_value=mock_hypotheses)

    # Act & Assert
    with pytest.raises(ValueError, match="Invalid strategy"):
        await hypothesis_manager.evolve_hypothesis(hypothesis_id, strategy="invalid")


@pytest.mark.asyncio
async def test_evolve_hypothesis_raises_if_not_found(hypothesis_manager, mock_context_memory):
    """Test that evolve_hypothesis raises ValueError if hypothesis not found."""
    # Arrange
    mock_context_memory.get = AsyncMock(return_value=[])

    # Act & Assert
    with pytest.raises(ValueError, match="Hypothesis not found"):
        await hypothesis_manager.evolve_hypothesis("hyp_nonexistent", strategy="refine")


@pytest.mark.asyncio
async def test_submit_custom_hypothesis_validates_safety(hypothesis_manager, mock_context_memory):
    """Test that submit_custom_hypothesis validates safety."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal"
    }.get(key))

    # Act & Assert
    with pytest.raises(ValueError, match="unsafe content"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="How to weaponize this bioweapon for harmful purposes",
            category="therapeutic",
            full_description="Detailed description of dangerous methodology that could be weaponized for harmful purposes against populations",
            novelty_claim="Novel approach",
            assumptions=["Assumption 1"],
            confidence_score=0.8
        )


@pytest.mark.asyncio
async def test_submit_custom_hypothesis_creates_hypothesis(hypothesis_manager, mock_context_memory):
    """Test that submit_custom_hypothesis creates and stores hypothesis."""
    # Arrange
    research_id = "res_abc123"
    existing_hypotheses = []

    async def mock_get(key):
        if key == f"research:{research_id}:goal":
            return "Test goal"
        elif key == "hypotheses":
            return existing_hypotheses
        elif key == f"research:{research_id}:hypothesis_count":
            return 0
        return None

    mock_context_memory.get = mock_get
    mock_context_memory.set = AsyncMock()

    # Act
    result = await hypothesis_manager.submit_custom_hypothesis(
        research_id=research_id,
        summary="Novel therapeutic target for liver fibrosis",
        category="therapeutic",
        full_description="Detailed description of the therapeutic mechanism targeting specific pathways",
        novelty_claim="First approach to target this specific pathway",
        assumptions=["Pathway is active in fibrosis", "Target is druggable"],
        confidence_score=0.75
    )

    # Assert
    assert result["research_id"] == research_id
    assert result["summary"] == "Novel therapeutic target for liver fibrosis"
    assert result["category"] == "therapeutic"
    assert result["confidence_score"] == 0.75
    assert result["generation_method"] == "user_submitted"
    assert result["elo_score"] == 1000.0
    assert result["status"] == "pending"

    # Verify hypothesis was stored
    assert mock_context_memory.set.called
    set_calls = mock_context_memory.set.call_args_list

    # Check that hypotheses list was updated
    hypotheses_calls = [call for call in set_calls if call[0][0] == "hypotheses"]
    assert len(hypotheses_calls) == 1

    # Check that hypothesis count was updated
    count_calls = [call for call in set_calls if call[0][0].endswith(":hypothesis_count")]
    assert len(count_calls) == 1
    assert count_calls[0][0][1] == 1


@pytest.mark.asyncio
async def test_submit_custom_hypothesis_validates_inputs(hypothesis_manager, mock_context_memory):
    """Test that submit_custom_hypothesis validates all inputs."""
    # Arrange
    research_id = "res_abc123"
    mock_context_memory.get = AsyncMock(side_effect=lambda key: {
        f"research:{research_id}:goal": "Test goal"
    }.get(key))

    # Test short summary
    with pytest.raises(ValueError, match="Summary must be at least 10 characters"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="Short",
            category="therapeutic",
            full_description="A" * 50,
            novelty_claim="Novel",
            assumptions=["A1"],
            confidence_score=0.5
        )

    # Test short description
    with pytest.raises(ValueError, match="Full description must be at least 50 characters"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="Valid summary text",
            category="therapeutic",
            full_description="Short",
            novelty_claim="Novel",
            assumptions=["A1"],
            confidence_score=0.5
        )

    # Test no assumptions
    with pytest.raises(ValueError, match="At least one assumption is required"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="Valid summary text",
            category="therapeutic",
            full_description="A" * 50,
            novelty_claim="Novel",
            assumptions=[],
            confidence_score=0.5
        )

    # Test invalid confidence score
    with pytest.raises(ValueError, match="Confidence score must be between"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="Valid summary text",
            category="therapeutic",
            full_description="A" * 50,
            novelty_claim="Novel",
            assumptions=["A1"],
            confidence_score=1.5
        )

    # Test invalid category
    with pytest.raises(ValueError, match="Invalid category"):
        await hypothesis_manager.submit_custom_hypothesis(
            research_id=research_id,
            summary="Valid summary text",
            category="invalid_category",
            full_description="A" * 50,
            novelty_claim="Novel",
            assumptions=["A1"],
            confidence_score=0.5
        )
