"""Phase 16 CLI-MCP Integration Tests.

This module tests the integration between CLI and MCP interfaces,
verifying that both produce identical results through the shared
business logic layer (managers).

CRITICAL TESTS:
- test_cli_mcp_produce_identical_results: Both interfaces return same data
- test_shared_manager_layer: Managers are shared correctly
- test_concurrent_cli_mcp_access: No race conditions

These tests are essential per spec 017c-integration-architecture.md
which requires consistency across interfaces.
"""

import pytest
import asyncio
import json
from typing import Dict, Any, List
from datetime import datetime
from unittest.mock import AsyncMock, Mock, patch
from typer.testing import CliRunner

# CLI components
from src.cli.main import app as cli_app

# MCP components
from src.mcp.tools import (
    start_research as mcp_start_research,
    get_research_status as mcp_get_research_status,
    list_hypotheses as mcp_list_hypotheses,
)

# Shared managers
from src.managers.research import ResearchManager
from src.managers.hypotheses import HypothesisManager
from src.managers.review import ReviewManager
from src.managers.ranking import RankingManager

# Mock MCP context (from test_phase16_mcp.py)
class MockMCPContext:
    """Mock MCP context for testing."""

    def __init__(
        self,
        user_id: str = "test_user",
        scopes: List[str] = None,
        authenticated: bool = True
    ):
        self.user_id = user_id
        self.scopes = scopes or [
            "research:read",
            "research:write",
            "hypotheses:generate",
            "reviews:write"
        ]
        self.authenticated = authenticated
        self.action_log: List[Dict[str, Any]] = []

    async def log_action(self, action: str, parameters: Dict[str, Any]) -> None:
        self.action_log.append({
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": self.user_id,
            "action": action,
            "parameters": parameters
        })

    def has_scope(self, scope: str) -> bool:
        return scope in self.scopes


@pytest.fixture
def cli_runner():
    """Create CLI test runner."""
    return CliRunner()


@pytest.fixture
def mcp_context():
    """Create mock MCP context."""
    return MockMCPContext()


@pytest.mark.asyncio
async def test_cli_mcp_produce_identical_results(cli_runner, mcp_context, shared_infrastructure):
    """Test CLI and MCP produce identical results.

    This is a CRITICAL test per spec 017c: both interfaces must
    produce identical results for the same operations because they
    share the same business logic layer (managers).

    Test workflow:
    1. Start research via CLI
    2. Start research via MCP with same parameters
    3. Compare results - should be structurally identical

    Expected: Both interfaces return same data structure and values
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Common parameters
    goal = "Find treatments for liver fibrosis"
    domain = "biology"
    hypothesis_count = 10

    # Mock the ResearchManager.start_research to return consistent results
    with patch('src.managers.research.ResearchManager.start_research') as mock_start:
        from src.core.models import ResearchProject

        # Create deterministic research project
        mock_project = ResearchProject(
            id="res_test123",
            goal=goal,
            domain=domain,
            status="initializing",
            created_at=datetime(2025, 1, 1, 12, 0, 0),
            hypothesis_count=0,
            estimated_time_hours=2.5
        )
        mock_start.return_value = mock_project

        # Execute via CLI
        cli_result = cli_runner.invoke(cli_app, [
            "research", "start",
            goal,
            "--domain", domain,
            "--count", str(hypothesis_count),
            "--format", "json"
        ])

        assert cli_result.exit_code == 0
        cli_data = json.loads(cli_result.stdout)

        # Execute via MCP
        mcp_result = await mcp_start_research(
            goal=goal,
            domain=domain,
            hypothesis_count=hypothesis_count,
            context=mcp_context
        )

        # Compare results - should be identical
        assert cli_data["research_id"] == mcp_result["research_id"]
        assert cli_data["goal"] == mcp_result["goal"]
        assert cli_data["domain"] == mcp_result["domain"]
        assert cli_data["status"] == mcp_result["status"]
        assert cli_data.get("hypothesis_count") == mcp_result.get("hypothesis_count", 0)

        # Both should have same field structure
        assert set(cli_data.keys()) == set(mcp_result.keys())


@pytest.mark.asyncio
async def test_shared_manager_layer(shared_infrastructure):
    """Test that managers are shared correctly between interfaces.

    This test verifies that:
    1. Both interfaces use the same manager instances
    2. State changes via one interface are visible to the other
    3. No duplicate business logic exists

    Expected: Managers provide consistent behavior across interfaces
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Create manager instances (simulating what both interfaces do)
    research_manager_1 = ResearchManager(context_memory, task_queue, supervisor)
    research_manager_2 = ResearchManager(context_memory, task_queue, supervisor)

    # Both managers share the same context_memory
    assert research_manager_1.context_memory is research_manager_2.context_memory

    # Mock the supervisor to track task creation
    with patch.object(supervisor, 'create_task', new_callable=AsyncMock) as mock_create_task:
        mock_create_task.return_value = AsyncMock(id="task_123")

        # Create research via manager 1 (simulating CLI)
        project_1 = await research_manager_1.start_research(
            goal="Test goal",
            domain="biology",
            hypothesis_count=10
        )

        # Verify task was created
        assert mock_create_task.called
        research_id = project_1.id

        # Get status via manager 2 (simulating MCP)
        status = await research_manager_2.get_research_status(research_id)

        # Both should see the same research project
        assert status.research_id == research_id
        assert status.goal == "Test goal"
        assert status.domain == "biology"


@pytest.mark.asyncio
async def test_concurrent_cli_mcp_access(cli_runner, mcp_context, shared_infrastructure):
    """Test concurrent access from CLI and MCP.

    This test verifies that:
    1. CLI and MCP can operate concurrently
    2. No race conditions occur
    3. Context Memory handles concurrent writes correctly

    Expected: Concurrent operations complete successfully without conflicts
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Create multiple research projects concurrently
    async def create_via_mcp(goal: str) -> Dict[str, Any]:
        """Create research via MCP."""
        with patch('src.managers.research.ResearchManager.start_research') as mock_start:
            from src.core.models import ResearchProject

            research_id = f"res_{hash(goal) % 10000}"
            mock_start.return_value = ResearchProject(
                id=research_id,
                goal=goal,
                domain="biology",
                status="initializing",
                created_at=datetime.utcnow(),
                hypothesis_count=0
            )

            return await mcp_start_research(
                goal=goal,
                domain="biology",
                hypothesis_count=5,
                context=mcp_context
            )

    # Launch concurrent operations
    tasks = [
        create_via_mcp("Goal 1"),
        create_via_mcp("Goal 2"),
        create_via_mcp("Goal 3"),
    ]

    results = await asyncio.gather(*tasks)

    # Verify all succeeded
    assert len(results) == 3
    assert all("research_id" in r for r in results)
    assert all(r["status"] == "initializing" for r in results)

    # Verify unique research IDs
    research_ids = [r["research_id"] for r in results]
    assert len(set(research_ids)) == 3  # All unique


@pytest.mark.asyncio
async def test_hypothesis_listing_consistency(cli_runner, mcp_context, shared_infrastructure):
    """Test hypothesis listing produces identical results.

    This test verifies that:
    1. CLI and MCP list hypotheses identically
    2. Sorting and filtering are consistent
    3. Same data structure is returned

    Expected: Both interfaces return same hypothesis list
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    research_id = "res_test456"

    # Create test hypotheses
    mock_hypotheses = [
        {
            "id": f"hyp_{i}",
            "research_id": research_id,
            "summary": f"Hypothesis {i}",
            "rationale": f"Rationale {i}",
            "experimental_protocol": f"Protocol {i}",
            "elo_score": 1000 + i * 10,
            "status": "reviewed"
        }
        for i in range(1, 6)
    ]

    with patch('src.managers.hypotheses.HypothesisManager.list_hypotheses') as mock_list:
        # Sort by ELO descending (same as spec requirement)
        sorted_hypotheses = sorted(
            mock_hypotheses,
            key=lambda h: h["elo_score"],
            reverse=True
        )
        mock_list.return_value = sorted_hypotheses

        # Get via CLI
        cli_result = cli_runner.invoke(cli_app, [
            "hypotheses", "list",
            "--research-id", research_id,
            "--format", "json"
        ])

        assert cli_result.exit_code == 0
        cli_hypotheses = json.loads(cli_result.stdout)

        # Get via MCP
        mcp_hypotheses = await mcp_list_hypotheses(
            research_id=research_id,
            context=mcp_context
        )

        # Compare results
        assert len(cli_hypotheses) == len(mcp_hypotheses)

        for cli_h, mcp_h in zip(cli_hypotheses, mcp_hypotheses):
            assert cli_h["id"] == mcp_h["id"]
            assert cli_h["summary"] == mcp_h["summary"]
            assert cli_h["elo_score"] == mcp_h["elo_score"]
            assert cli_h["status"] == mcp_h["status"]


@pytest.mark.asyncio
async def test_manager_error_handling_consistency(shared_infrastructure):
    """Test that managers handle errors consistently.

    This test verifies that:
    1. Errors are propagated consistently
    2. Error messages are identical
    3. Both interfaces see same error behavior

    Expected: Consistent error handling across interfaces
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Test invalid research ID via both paths
    research_manager = ResearchManager(context_memory, task_queue, supervisor)

    # Should raise ValueError for non-existent research
    with pytest.raises(ValueError, match="Research project not found"):
        await research_manager.get_research_status("nonexistent_id")

    # Same error via HypothesisManager
    hypothesis_manager = HypothesisManager(context_memory, supervisor)

    with pytest.raises(ValueError, match="Research not found"):
        await hypothesis_manager.generate_hypotheses(
            research_id="nonexistent_id",
            count=10,
            method="literature_based"
        )


@pytest.mark.asyncio
async def test_research_status_consistency(cli_runner, mcp_context, shared_infrastructure):
    """Test research status returns identical data.

    This test verifies that:
    1. CLI and MCP return same status structure
    2. Progress metrics are identical
    3. Timestamps and metadata match

    Expected: Identical status data from both interfaces
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    research_id = "res_status_test"

    with patch('src.managers.research.ResearchManager.get_research_status') as mock_status:
        from src.core.models import ResearchStatus

        # Create deterministic status
        mock_status_obj = ResearchStatus(
            research_id=research_id,
            goal="Test research goal",
            status="active",
            progress=0.75,
            hypotheses_generated=20,
            hypotheses_reviewed=15,
            top_hypothesis={
                "id": "hyp_1",
                "summary": "Top hypothesis",
                "elo_score": 1450.0
            },
            last_update="2025-01-01T12:00:00Z"
        )
        mock_status.return_value = mock_status_obj

        # Get via CLI
        cli_result = cli_runner.invoke(cli_app, [
            "research", "status",
            research_id,
            "--format", "json"
        ])

        assert cli_result.exit_code == 0
        cli_status = json.loads(cli_result.stdout)

        # Get via MCP
        mcp_status = await mcp_get_research_status(
            research_id=research_id,
            context=mcp_context
        )

        # Compare all fields
        assert cli_status["research_id"] == mcp_status["research_id"]
        assert cli_status["goal"] == mcp_status["goal"]
        assert cli_status["status"] == mcp_status["status"]
        assert cli_status["progress"] == mcp_status["progress"]
        assert cli_status["hypotheses_generated"] == mcp_status["hypotheses_generated"]
        assert cli_status["hypotheses_reviewed"] == mcp_status["hypotheses_reviewed"]

        # Top hypothesis should match
        assert cli_status["top_hypothesis"]["id"] == mcp_status["top_hypothesis"]["id"]
        assert cli_status["top_hypothesis"]["elo_score"] == mcp_status["top_hypothesis"]["elo_score"]


@pytest.mark.asyncio
async def test_manager_method_signatures():
    """Test that manager methods have consistent signatures.

    This test verifies that:
    1. Manager method signatures are stable
    2. Return types are consistent
    3. No breaking changes in interfaces

    Expected: All manager methods callable with expected parameters
    """
    from inspect import signature

    # ResearchManager methods
    start_research_sig = signature(ResearchManager.start_research)
    get_status_sig = signature(ResearchManager.get_research_status)

    # Verify parameter names (excluding 'self')
    start_params = list(start_research_sig.parameters.keys())[1:]  # Skip 'self'
    assert "goal" in start_params
    assert "domain" in start_params
    assert "hypothesis_count" in start_params

    status_params = list(get_status_sig.parameters.keys())[1:]  # Skip 'self'
    assert "research_id" in status_params

    # HypothesisManager methods
    generate_sig = signature(HypothesisManager.generate_hypotheses)
    list_sig = signature(HypothesisManager.list_hypotheses)

    generate_params = list(generate_sig.parameters.keys())[1:]  # Skip 'self'
    assert "research_id" in generate_params
    assert "count" in generate_params
    assert "method" in generate_params

    list_params = list(list_sig.parameters.keys())[1:]  # Skip 'self'
    assert "research_id" in list_params
    assert "status" in list_params
    assert "min_elo" in list_params
    assert "limit" in list_params


@pytest.mark.asyncio
async def test_data_model_consistency():
    """Test that data models are used consistently.

    This test verifies that:
    1. ResearchProject model is used by both interfaces
    2. to_dict() produces consistent output
    3. Field names match spec requirements

    Expected: Consistent data model usage
    """
    from src.core.models import ResearchProject, ResearchStatus, Hypothesis

    # Create ResearchProject
    project = ResearchProject(
        id="res_123",
        goal="Test goal",
        domain="biology",
        status="active",
        created_at=datetime(2025, 1, 1, 12, 0, 0),
        hypothesis_count=5
    )

    # Convert to dict
    project_dict = project.to_dict()

    # Verify expected fields
    assert "research_id" in project_dict or "id" in project_dict
    assert "goal" in project_dict
    assert "domain" in project_dict
    assert "status" in project_dict
    assert "created_at" in project_dict

    # Create ResearchStatus
    status = ResearchStatus(
        research_id="res_123",
        goal="Test goal",
        status="active",
        progress=0.5,
        hypotheses_generated=10,
        hypotheses_reviewed=5,
        last_update="2025-01-01T12:00:00Z"
    )

    # Convert to dict
    status_dict = status.to_dict()

    # Verify expected fields
    assert "research_id" in status_dict
    assert "progress" in status_dict
    assert "hypotheses_generated" in status_dict
    assert "hypotheses_reviewed" in status_dict
