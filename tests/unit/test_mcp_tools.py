"""Unit tests for MCP Tools.

Tests tool implementations including:
- Parameter validation
- Scope enforcement
- Business logic integration
- Error handling
"""

import pytest
from datetime import datetime
from typing import Dict, Any, List, Optional
from unittest.mock import AsyncMock, Mock, patch

from src.mcp.tools import (
    start_research,
    get_research_status,
    list_research_projects,
    generate_hypotheses,
    list_hypotheses,
    evolve_hypothesis,
    review_hypothesis,
    get_results,
    _has_scope,
    _generate_executive_summary,
    _generate_nih_aims
)


# Mock context class for testing
class MockContext:
    """Mock MCP context for testing."""

    def __init__(self, scopes: List[str] = None):
        self.scopes = scopes or []
        self.logged_actions = []

    async def log_action(self, action: str, parameters: Dict[str, Any]):
        """Record logged actions for verification."""
        self.logged_actions.append({"action": action, "parameters": parameters})


# Test _has_scope helper

def test_has_scope_returns_true_when_scope_present():
    """Test _has_scope returns True when scope is present."""
    context = MockContext(scopes=["research:read", "research:write"])
    assert _has_scope(context, "research:read") is True
    assert _has_scope(context, "research:write") is True


def test_has_scope_returns_false_when_scope_missing():
    """Test _has_scope returns False when scope is missing."""
    context = MockContext(scopes=["research:read"])
    assert _has_scope(context, "research:write") is False
    assert _has_scope(context, "admin") is False


def test_has_scope_returns_false_when_no_scopes_attribute():
    """Test _has_scope returns False when context has no scopes."""
    context = Mock(spec=[])  # No scopes attribute
    assert _has_scope(context, "research:read") is False


# Test start_research tool

@pytest.mark.asyncio
async def test_start_research_validates_hypothesis_count():
    """Test start_research validates maximum hypothesis count."""
    context = MockContext(scopes=["research:write"])

    with pytest.raises(ValueError, match="Maximum 100 hypotheses"):
        await start_research(
            goal="Test research goal",
            hypothesis_count=101,
            context=context
        )


@pytest.mark.asyncio
async def test_start_research_checks_scope():
    """Test start_research requires research:write scope."""
    context = MockContext(scopes=["research:read"])  # Missing write scope

    with pytest.raises(PermissionError, match="research:write scope required"):
        await start_research(
            goal="Test research goal",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_research_manager')
async def test_start_research_calls_manager(mock_get_manager):
    """Test start_research calls ResearchManager."""
    context = MockContext(scopes=["research:write"])

    # Mock manager and its response
    mock_manager = AsyncMock()
    mock_project = Mock()
    mock_project.to_dict.return_value = {
        "research_id": "res_abc123",
        "goal": "Test goal",
        "domain": "biology",
        "status": "initializing"
    }
    mock_manager.start_research.return_value = mock_project
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await start_research(
        goal="Test goal",
        domain="biology",
        hypothesis_count=20,
        context=context
    )

    # Verify manager was called correctly
    mock_manager.start_research.assert_called_once_with("Test goal", "biology", 20)

    # Verify result
    assert result["research_id"] == "res_abc123"
    assert result["goal"] == "Test goal"

    # Verify action was logged
    assert len(context.logged_actions) == 1
    assert context.logged_actions[0]["action"] == "start_research"


# Test get_research_status tool

@pytest.mark.asyncio
async def test_get_research_status_checks_scope():
    """Test get_research_status requires research:read scope."""
    context = MockContext(scopes=["research:write"])  # Missing read scope

    with pytest.raises(PermissionError, match="research:read scope required"):
        await get_research_status(
            research_id="res_abc123",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_research_manager')
async def test_get_research_status_calls_manager(mock_get_manager):
    """Test get_research_status calls ResearchManager."""
    context = MockContext(scopes=["research:read"])

    # Mock manager
    mock_manager = AsyncMock()
    mock_status = Mock()
    mock_status.to_dict.return_value = {
        "research_id": "res_abc123",
        "goal": "Test goal",
        "status": "active",
        "progress": 0.75
    }
    mock_manager.get_research_status.return_value = mock_status
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await get_research_status(
        research_id="res_abc123",
        context=context
    )

    # Verify manager was called
    mock_manager.get_research_status.assert_called_once_with("res_abc123")

    # Verify result
    assert result["research_id"] == "res_abc123"
    assert result["status"] == "active"
    assert result["progress"] == 0.75


# Test list_research_projects tool

@pytest.mark.asyncio
async def test_list_research_projects_validates_limit():
    """Test list_research_projects validates maximum limit."""
    context = MockContext(scopes=["research:read"])

    with pytest.raises(ValueError, match="Maximum 100 projects"):
        await list_research_projects(
            limit=101,
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_research_manager')
async def test_list_research_projects_calls_manager(mock_get_manager):
    """Test list_research_projects calls ResearchManager."""
    context = MockContext(scopes=["research:read"])

    # Mock manager
    mock_manager = AsyncMock()
    mock_project1 = Mock()
    mock_project1.to_dict.return_value = {"research_id": "res_1", "goal": "Goal 1"}
    mock_project2 = Mock()
    mock_project2.to_dict.return_value = {"research_id": "res_2", "goal": "Goal 2"}
    mock_manager.list_research_projects.return_value = [mock_project1, mock_project2]
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await list_research_projects(
        status="active",
        limit=20,
        context=context
    )

    # Verify manager was called
    mock_manager.list_research_projects.assert_called_once_with("active", 20)

    # Verify result
    assert len(result) == 2
    assert result[0]["research_id"] == "res_1"
    assert result[1]["research_id"] == "res_2"


# Test generate_hypotheses tool

@pytest.mark.asyncio
async def test_generate_hypotheses_checks_scope():
    """Test generate_hypotheses requires hypotheses:generate scope."""
    context = MockContext(scopes=["research:read"])

    with pytest.raises(PermissionError, match="hypotheses:generate scope required"):
        await generate_hypotheses(
            research_id="res_abc123",
            context=context
        )


@pytest.mark.asyncio
async def test_generate_hypotheses_validates_count():
    """Test generate_hypotheses validates maximum count."""
    context = MockContext(scopes=["hypotheses:generate"])

    with pytest.raises(ValueError, match="Maximum 50 hypotheses"):
        await generate_hypotheses(
            research_id="res_abc123",
            count=51,
            context=context
        )


@pytest.mark.asyncio
async def test_generate_hypotheses_validates_method():
    """Test generate_hypotheses validates method parameter."""
    context = MockContext(scopes=["hypotheses:generate"])

    with pytest.raises(ValueError, match="Invalid method"):
        await generate_hypotheses(
            research_id="res_abc123",
            method="invalid_method",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_hypothesis_manager')
async def test_generate_hypotheses_calls_manager(mock_get_manager):
    """Test generate_hypotheses calls HypothesisManager."""
    context = MockContext(scopes=["hypotheses:generate"])

    # Mock manager
    mock_manager = AsyncMock()
    mock_manager.generate_hypotheses.return_value = [
        {"id": "hyp_1", "summary": "Hypothesis 1"},
        {"id": "hyp_2", "summary": "Hypothesis 2"}
    ]
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await generate_hypotheses(
        research_id="res_abc123",
        count=10,
        method="literature_based",
        context=context
    )

    # Verify manager was called
    mock_manager.generate_hypotheses.assert_called_once_with(
        "res_abc123", 10, "literature_based"
    )

    # Verify result
    assert len(result) == 2
    assert result[0]["id"] == "hyp_1"

    # Verify action logged
    assert len(context.logged_actions) == 1
    assert context.logged_actions[0]["action"] == "generate_hypotheses"


# Test list_hypotheses tool

@pytest.mark.asyncio
async def test_list_hypotheses_checks_scope():
    """Test list_hypotheses requires appropriate scope."""
    context = MockContext(scopes=["reviews:write"])  # Wrong scope

    with pytest.raises(PermissionError):
        await list_hypotheses(
            research_id="res_abc123",
            context=context
        )


@pytest.mark.asyncio
async def test_list_hypotheses_accepts_multiple_scopes():
    """Test list_hypotheses accepts either hypotheses:generate or research:read."""
    # Test with hypotheses:generate
    context1 = MockContext(scopes=["hypotheses:generate"])
    with patch('src.mcp.tools._get_hypothesis_manager') as mock_get:
        mock_manager = AsyncMock()
        mock_manager.list_hypotheses.return_value = []
        mock_get.return_value = mock_manager
        await list_hypotheses(research_id="res_abc123", context=context1)

    # Test with research:read
    context2 = MockContext(scopes=["research:read"])
    with patch('src.mcp.tools._get_hypothesis_manager') as mock_get:
        mock_manager = AsyncMock()
        mock_manager.list_hypotheses.return_value = []
        mock_get.return_value = mock_manager
        await list_hypotheses(research_id="res_abc123", context=context2)


@pytest.mark.asyncio
async def test_list_hypotheses_validates_limit():
    """Test list_hypotheses validates maximum limit."""
    context = MockContext(scopes=["research:read"])

    with pytest.raises(ValueError, match="Maximum 200 hypotheses"):
        await list_hypotheses(
            research_id="res_abc123",
            limit=201,
            context=context
        )


# Test evolve_hypothesis tool

@pytest.mark.asyncio
async def test_evolve_hypothesis_checks_scope():
    """Test evolve_hypothesis requires hypotheses:generate scope."""
    context = MockContext(scopes=["research:read"])

    with pytest.raises(PermissionError, match="hypotheses:generate scope required"):
        await evolve_hypothesis(
            hypothesis_id="hyp_abc123",
            context=context
        )


@pytest.mark.asyncio
async def test_evolve_hypothesis_validates_strategy():
    """Test evolve_hypothesis validates strategy parameter."""
    context = MockContext(scopes=["hypotheses:generate"])

    with pytest.raises(ValueError, match="Invalid strategy"):
        await evolve_hypothesis(
            hypothesis_id="hyp_abc123",
            strategy="invalid_strategy",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_hypothesis_manager')
async def test_evolve_hypothesis_calls_manager(mock_get_manager):
    """Test evolve_hypothesis calls HypothesisManager."""
    context = MockContext(scopes=["hypotheses:generate"])

    # Mock manager
    mock_manager = AsyncMock()
    mock_manager.evolve_hypothesis.return_value = {
        "id": "hyp_evolved",
        "summary": "Evolved hypothesis",
        "parent_id": "hyp_abc123"
    }
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await evolve_hypothesis(
        hypothesis_id="hyp_abc123",
        strategy="refine",
        context=context
    )

    # Verify manager was called
    mock_manager.evolve_hypothesis.assert_called_once_with("hyp_abc123", "refine")

    # Verify result
    assert result["id"] == "hyp_evolved"
    assert result["parent_id"] == "hyp_abc123"

    # Verify action logged
    assert len(context.logged_actions) == 1
    assert context.logged_actions[0]["parameters"]["evolved_id"] == "hyp_evolved"


# Test review_hypothesis tool

@pytest.mark.asyncio
async def test_review_hypothesis_checks_scope():
    """Test review_hypothesis requires reviews:write scope."""
    context = MockContext(scopes=["reviews:read"])

    with pytest.raises(PermissionError, match="reviews:write scope required"):
        await review_hypothesis(
            hypothesis_id="hyp_abc123",
            context=context
        )


@pytest.mark.asyncio
async def test_review_hypothesis_validates_review_type():
    """Test review_hypothesis validates review_type parameter."""
    context = MockContext(scopes=["reviews:write"])

    with pytest.raises(ValueError, match="Invalid review_type"):
        await review_hypothesis(
            hypothesis_id="hyp_abc123",
            review_type="invalid_type",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_review_manager')
async def test_review_hypothesis_calls_manager(mock_get_manager):
    """Test review_hypothesis calls ReviewManager."""
    context = MockContext(scopes=["reviews:write"])

    # Mock manager
    mock_manager = AsyncMock()
    mock_manager.create_review.return_value = {
        "id": "rev_123",
        "hypothesis_id": "hyp_abc123",
        "scores": {"overall": 0.85}
    }
    mock_get_manager.return_value = mock_manager

    # Call tool
    result = await review_hypothesis(
        hypothesis_id="hyp_abc123",
        review_type="initial",
        context=context
    )

    # Verify manager was called
    mock_manager.create_review.assert_called_once_with("hyp_abc123", "initial")

    # Verify result
    assert result["id"] == "rev_123"
    assert result["hypothesis_id"] == "hyp_abc123"


# Test get_results tool

@pytest.mark.asyncio
async def test_get_results_checks_scopes():
    """Test get_results requires both research:read and hypotheses:generate scopes."""
    # Missing hypotheses:generate
    context1 = MockContext(scopes=["research:read"])
    with pytest.raises(PermissionError):
        await get_results(research_id="res_abc123", context=context1)

    # Missing research:read
    context2 = MockContext(scopes=["hypotheses:generate"])
    with pytest.raises(PermissionError):
        await get_results(research_id="res_abc123", context=context2)


@pytest.mark.asyncio
async def test_get_results_validates_format():
    """Test get_results validates format parameter."""
    context = MockContext(scopes=["research:read", "hypotheses:generate"])

    with pytest.raises(ValueError, match="Invalid format"):
        await get_results(
            research_id="res_abc123",
            format="invalid_format",
            context=context
        )


@pytest.mark.asyncio
@patch('src.mcp.tools._get_hypothesis_manager')
@patch('src.mcp.tools._get_research_manager')
async def test_get_results_summary_format(mock_get_research, mock_get_hypothesis):
    """Test get_results with summary format."""
    context = MockContext(scopes=["research:read", "hypotheses:generate"])

    # Mock managers
    mock_research_mgr = AsyncMock()
    mock_status = Mock()
    mock_status.goal = "Test goal"
    mock_status.status = "completed"
    mock_status.progress = 1.0
    mock_status.hypotheses_generated = 50
    mock_research_mgr.get_research_status.return_value = mock_status
    mock_get_research.return_value = mock_research_mgr

    mock_hypothesis_mgr = AsyncMock()
    mock_hypothesis_mgr.list_hypotheses.return_value = [
        {"id": "hyp_1", "summary": "Top hypothesis", "elo_score": 1500}
    ]
    mock_get_hypothesis.return_value = mock_hypothesis_mgr

    # Call tool
    result = await get_results(
        research_id="res_abc123",
        format="summary",
        top_n=10,
        context=context
    )

    # Verify result structure
    assert result["research_id"] == "res_abc123"
    assert result["goal"] == "Test goal"
    assert "executive_summary" in result
    assert "top_hypotheses" in result
    assert len(result["top_hypotheses"]) == 1


# Test helper functions

def test_generate_executive_summary():
    """Test _generate_executive_summary helper."""
    mock_status = Mock()
    mock_status.goal = "Test research goal"
    mock_status.hypotheses_generated = 50
    mock_status.progress = 0.85

    hypotheses = [
        {"id": "hyp_1", "summary": "Top hypothesis", "elo_score": 1500}
    ]

    summary = _generate_executive_summary(mock_status, hypotheses)

    assert "50 hypotheses" in summary
    assert "85% complete" in summary
    assert "Top hypothesis" in summary
    assert "1500" in summary


def test_generate_nih_aims():
    """Test _generate_nih_aims helper."""
    mock_status = Mock()
    mock_status.goal = "Novel liver fibrosis treatments"

    hypotheses = [
        {
            "summary": "Target KDM4A demethylase",
            "rationale": "KDM4A is upregulated in fibrotic tissue",
            "experimental_protocol": "Small molecule screen"
        },
        {
            "summary": "Inhibit DNMT3B methylation",
            "rationale": "DNA methylation drives stellate activation",
            "experimental_protocol": "CRISPR knockout study"
        }
    ]

    aims = _generate_nih_aims(mock_status, hypotheses)

    assert "Specific Aims" in aims
    assert "liver fibrosis" in aims
    assert "Aim 1" in aims
    assert "Aim 2" in aims
    assert "Target KDM4A demethylase" in aims
    assert "Inhibit DNMT3B methylation" in aims


# Test tools_require_authentication (per implementation plan)

@pytest.mark.asyncio
async def test_tools_require_authentication():
    """Test that all tools properly enforce authentication/scopes.

    This test verifies that:
    1. Tools check for required scopes
    2. Tools raise PermissionError when scopes are missing
    3. Scope enforcement is consistent across all tools
    """
    # Test start_research
    context_no_write = MockContext(scopes=["research:read"])
    with pytest.raises(PermissionError):
        await start_research(goal="Test", context=context_no_write)

    # Test get_research_status
    context_no_read = MockContext(scopes=["research:write"])
    with pytest.raises(PermissionError):
        await get_research_status(research_id="res_123", context=context_no_read)

    # Test generate_hypotheses
    context_no_generate = MockContext(scopes=["research:read"])
    with pytest.raises(PermissionError):
        await generate_hypotheses(research_id="res_123", context=context_no_generate)

    # Test evolve_hypothesis
    with pytest.raises(PermissionError):
        await evolve_hypothesis(hypothesis_id="hyp_123", context=context_no_generate)

    # Test review_hypothesis
    context_no_review = MockContext(scopes=["reviews:read"])
    with pytest.raises(PermissionError):
        await review_hypothesis(hypothesis_id="hyp_123", context=context_no_review)

    # Test get_results (requires multiple scopes)
    context_partial = MockContext(scopes=["research:read"])  # Missing hypotheses:generate
    with pytest.raises(PermissionError):
        await get_results(research_id="res_123", context=context_partial)

    # All tests passed - tools properly enforce authentication
    assert True
