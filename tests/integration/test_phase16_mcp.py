"""Phase 16 MCP Integration Tests.

This module tests the MCP (Model Context Protocol) server integration,
verifying that MCP tools, resources, and authentication work correctly.

Tests in this module:
- test_mcp_full_research_workflow: Complete research workflow via MCP tools
- test_mcp_resources_accessible: Resources can be accessed and formatted correctly
- test_mcp_authentication_flow: OAuth 2.1 authentication flow with PKCE
"""

import pytest
from typing import Any, Dict, List, Optional
from datetime import datetime
from unittest.mock import AsyncMock, Mock, MagicMock, patch

# MCP tools, resources, and authentication
from src.mcp.tools import (
    start_research,
    get_research_status,
    generate_hypotheses,
    list_hypotheses,
    evolve_hypothesis,
    review_hypothesis,
    get_results
)
from src.mcp.resources import (
    get_research_resource,
    get_hypothesis_resource
)
from src.mcp.auth import MCPAuthenticator

# Managers (shared business logic)
from src.managers.research import ResearchManager
from src.managers.hypotheses import HypothesisManager
from src.managers.review import ReviewManager


class MockMCPContext:
    """Mock MCP context for testing.

    Simulates the FastMCP Context object that would be provided
    by the MCP server during tool execution.
    """

    def __init__(
        self,
        user_id: str = "test_user",
        scopes: Optional[List[str]] = None,
        authenticated: bool = True
    ):
        """Initialize mock context.

        Args:
            user_id: User identifier
            scopes: List of OAuth scopes
            authenticated: Whether user is authenticated
        """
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
        """Log an action for audit trail.

        Args:
            action: Action name
            parameters: Action parameters
        """
        self.action_log.append({
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": self.user_id,
            "action": action,
            "parameters": parameters
        })

    def has_scope(self, scope: str) -> bool:
        """Check if context has a specific scope.

        Args:
            scope: Scope to check

        Returns:
            bool: True if scope is present
        """
        return scope in self.scopes


@pytest.fixture
def mcp_context():
    """Create mock MCP context with full permissions."""
    return MockMCPContext()


@pytest.fixture
def limited_mcp_context():
    """Create mock MCP context with limited permissions (read-only)."""
    return MockMCPContext(scopes=["research:read", "hypotheses:generate"])


@pytest.mark.asyncio
async def test_mcp_full_research_workflow(mcp_context, shared_infrastructure):
    """Test complete research workflow via MCP tools.

    This test verifies that a complete research workflow can be executed
    using only MCP tools, simulating how an AI assistant would interact
    with the system.

    Workflow:
    1. Start research project
    2. Generate hypotheses
    3. Review hypotheses
    4. Get research status
    5. Export results

    Expected: All operations succeed and produce consistent results
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Step 1: Start research project
    research_result = await start_research(
        goal="Find novel treatments for liver fibrosis",
        domain="biology",
        hypothesis_count=5,
        context=mcp_context
    )

    assert "research_id" in research_result
    assert research_result["goal"] == "Find novel treatments for liver fibrosis"
    assert research_result["domain"] == "biology"
    assert research_result["status"] == "initializing"

    research_id = research_result["research_id"]

    # Verify action was logged
    assert len(mcp_context.action_log) > 0
    assert mcp_context.action_log[-1]["action"] == "start_research"

    # Step 2: Generate hypotheses (with mocked generation)
    with patch('src.managers.hypotheses.HypothesisManager.generate_hypotheses') as mock_gen:
        # Mock hypothesis generation
        mock_hypotheses = [
            {
                "id": f"hyp_{i}",
                "research_id": research_id,
                "summary": f"Hypothesis {i}: Test hypothesis",
                "rationale": f"Rationale for hypothesis {i}",
                "experimental_protocol": f"Protocol {i}",
                "elo_score": 1000.0,
                "status": "pending",
                "predictions": [f"Prediction {i}.1", f"Prediction {i}.2"],
                "citations": [f"Citation {i}.1", f"Citation {i}.2"]
            }
            for i in range(1, 6)
        ]
        mock_gen.return_value = mock_hypotheses

        hypotheses = await generate_hypotheses(
            research_id=research_id,
            count=5,
            method="literature_based",
            context=mcp_context
        )

        assert len(hypotheses) == 5
        assert all(h["research_id"] == research_id for h in hypotheses)
        assert all(h["elo_score"] == 1000.0 for h in hypotheses)

    # Step 3: Review a hypothesis (with mocked review)
    with patch('src.managers.review.ReviewManager.create_review') as mock_review:
        # Mock review creation
        mock_review.return_value = {
            "id": "review_1",
            "hypothesis_id": "hyp_1",
            "review_type": "initial",
            "scores": {
                "plausibility": 0.8,
                "novelty": 0.7,
                "testability": 0.9,
                "safety": 1.0,
                "overall": 0.85
            },
            "strengths": ["Well-grounded", "Testable"],
            "weaknesses": ["Needs more detail"],
            "recommendations": ["Expand protocol"],
            "citations": ["Citation 1"],
            "created_at": datetime.utcnow().isoformat()
        }

        review = await review_hypothesis(
            hypothesis_id="hyp_1",
            review_type="initial",
            context=mcp_context
        )

        assert review["hypothesis_id"] == "hyp_1"
        assert review["scores"]["overall"] == 0.85
        assert "strengths" in review
        assert "weaknesses" in review

    # Step 4: Get research status
    with patch('src.managers.research.ResearchManager.get_research_status') as mock_status:
        from src.core.models import ResearchStatus

        # Mock research status
        mock_status.return_value = ResearchStatus(
            research_id=research_id,
            goal="Find novel treatments for liver fibrosis",
            status="active",
            progress=0.6,
            hypotheses_generated=5,
            hypotheses_reviewed=1,
            top_hypothesis={
                "id": "hyp_1",
                "summary": "Hypothesis 1: Test hypothesis",
                "elo_score": 1050.0
            },
            last_update=datetime.utcnow().isoformat()
        )

        status = await get_research_status(
            research_id=research_id,
            context=mcp_context
        )

        assert status["research_id"] == research_id
        assert status["progress"] == 0.6
        assert status["hypotheses_generated"] == 5
        assert status["hypotheses_reviewed"] == 1
        assert status["top_hypothesis"]["id"] == "hyp_1"

    # Step 5: Export results
    with patch('src.managers.research.ResearchManager.get_research_status') as mock_status, \
         patch('src.managers.hypotheses.HypothesisManager.list_hypotheses') as mock_list:

        from src.core.models import ResearchStatus

        # Mock status and hypotheses for export
        mock_status.return_value = ResearchStatus(
            research_id=research_id,
            goal="Find novel treatments for liver fibrosis",
            status="completed",
            progress=1.0,
            hypotheses_generated=5,
            hypotheses_reviewed=5,
            top_hypothesis=mock_hypotheses[0],
            last_update=datetime.utcnow().isoformat()
        )
        mock_list.return_value = mock_hypotheses

        results = await get_results(
            research_id=research_id,
            format="summary",
            top_n=3,
            context=mcp_context
        )

        assert results["research_id"] == research_id
        assert "executive_summary" in results
        assert len(results["top_hypotheses"]) == 5  # All hypotheses returned
        assert "liver fibrosis" in results["executive_summary"]


@pytest.mark.asyncio
async def test_mcp_resources_accessible(mcp_context, shared_infrastructure):
    """Test MCP resources can be accessed and formatted correctly.

    This test verifies that:
    1. Research project resources return markdown
    2. Hypothesis resources return markdown
    3. Resources respect authentication/scopes
    4. Resource formatting is correct

    Expected: Resources return well-formatted markdown
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Create test research project
    research_id = "res_test123"
    await context_memory.set(f"research:{research_id}:goal", "Test research goal")
    await context_memory.set(f"research:{research_id}:domain", "biology")
    await context_memory.set(f"research:{research_id}:status", "active")
    await context_memory.set(f"research:{research_id}:created_at", datetime.utcnow().isoformat())

    # Create test hypotheses
    hypotheses = [
        {
            "id": f"hyp_{i}",
            "research_id": research_id,
            "summary": f"Test hypothesis {i}",
            "rationale": f"This is the rationale for hypothesis {i}. " * 10,
            "experimental_protocol": f"Protocol for hypothesis {i}",
            "elo_score": 1000 + i * 10,
            "status": "reviewed",
            "predictions": [f"Prediction {i}.1", f"Prediction {i}.2"],
            "citations": [f"Citation {i}.1", f"Citation {i}.2"]
        }
        for i in range(1, 6)
    ]
    await context_memory.set("hypotheses", hypotheses)

    # Test research project resource
    with patch('src.managers.research.ResearchManager.get_research_status') as mock_status, \
         patch('src.managers.hypotheses.HypothesisManager.list_hypotheses') as mock_list:

        from src.core.models import ResearchStatus

        mock_status.return_value = ResearchStatus(
            research_id=research_id,
            goal="Test research goal",
            status="active",
            progress=0.8,
            hypotheses_generated=5,
            hypotheses_reviewed=4,
            last_update=datetime.utcnow().isoformat()
        )
        mock_list.return_value = hypotheses

        resource_md = await get_research_resource(
            project_id=research_id,
            context=mcp_context
        )

        # Verify markdown formatting
        assert resource_md.startswith("# Research Project:")
        assert research_id in resource_md
        assert "Test research goal" in resource_md
        assert "## Status" in resource_md
        assert "## Statistics" in resource_md
        assert "## Top Hypotheses" in resource_md
        assert "80%" in resource_md  # Progress
        assert "ELO:" in resource_md  # Hypothesis scores

    # Test hypothesis resource
    hypothesis_md = await get_hypothesis_resource(
        hypothesis_id="hyp_1",
        context=mcp_context
    )

    # Verify markdown formatting
    assert hypothesis_md.startswith("# Hypothesis:")
    assert "Test hypothesis 1" in hypothesis_md
    assert "**ID**: hyp_1" in hypothesis_md
    assert "**ELO Score**:" in hypothesis_md
    assert "## Rationale" in hypothesis_md
    assert "## Experimental Protocol" in hypothesis_md
    assert "## Predictions" in hypothesis_md
    assert "## Literature Grounding" in hypothesis_md

    # Test resource with insufficient permissions
    limited_context = MockMCPContext(scopes=["hypotheses:generate"])  # Missing research:read

    with pytest.raises(PermissionError, match="research:read scope required"):
        await get_research_resource(
            project_id=research_id,
            context=limited_context
        )


@pytest.mark.asyncio
async def test_mcp_authentication_flow():
    """Test OAuth 2.1 authentication flow with PKCE.

    This test verifies that:
    1. Authorization URL is generated with PKCE parameters
    2. Code verifier and challenge are correctly generated
    3. State parameter is included for CSRF protection
    4. Code exchange validates PKCE

    Expected: Complete OAuth 2.1 flow with PKCE works correctly
    """
    # Create authenticator
    authenticator = MCPAuthenticator(
        auth_url="https://auth.test.com/authorize",
        token_url="https://auth.test.com/token",
        client_id="test_client",
        jwks_url="https://auth.test.com/.well-known/jwks.json",
        audience="https://api.test.com",
        issuer="https://auth.test.com"
    )

    # Step 1: Generate authorization URL
    auth_data = authenticator.create_authorization_url(
        redirect_uri="http://localhost:8080/callback",
        scopes=["research:read", "research:write"]
    )

    assert "authorization_url" in auth_data
    assert "state" in auth_data
    assert "code_verifier" in auth_data

    # Verify authorization URL contains required parameters
    auth_url = auth_data["authorization_url"]
    assert "https://auth.test.com/authorize?" in auth_url
    assert "client_id=test_client" in auth_url
    assert "redirect_uri=" in auth_url
    assert "response_type=code" in auth_url
    assert "code_challenge=" in auth_url
    assert "code_challenge_method=S256" in auth_url
    assert "state=" in auth_url
    assert "scope=research%3Aread+research%3Awrite" in auth_url or "scope=research:read+research:write" in auth_url

    # Step 2: Verify PKCE code verifier format
    code_verifier = auth_data["code_verifier"]
    assert len(code_verifier) >= 43  # Min length per OAuth 2.1 spec
    assert len(code_verifier) <= 128  # Max length per OAuth 2.1 spec

    # Step 3: Verify code challenge is derived from verifier
    import hashlib
    import base64

    expected_challenge = base64.urlsafe_b64encode(
        hashlib.sha256(code_verifier.encode()).digest()
    ).decode('utf-8').rstrip('=')

    # Extract code_challenge from URL
    import urllib.parse
    parsed_url = urllib.parse.urlparse(auth_url)
    query_params = urllib.parse.parse_qs(parsed_url.query)
    actual_challenge = query_params.get('code_challenge', [None])[0]

    assert actual_challenge == expected_challenge

    # Step 4: Simulate code exchange (with mocked HTTP request)
    with patch('httpx.AsyncClient.post') as mock_post:
        # Mock successful token response
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "test_access_token",
            "refresh_token": "test_refresh_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "scope": "research:read research:write"
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value.__aenter__.return_value = mock_response

        tokens = await authenticator.exchange_code_for_token(
            code="test_auth_code",
            code_verifier=code_verifier,
            redirect_uri="http://localhost:8080/callback"
        )

        assert tokens["access_token"] == "test_access_token"
        assert tokens["refresh_token"] == "test_refresh_token"
        assert tokens["token_type"] == "Bearer"

        # Verify request included PKCE verifier
        call_args = mock_post.call_args
        request_data = call_args[1]["data"]
        assert request_data["code_verifier"] == code_verifier
        assert request_data["grant_type"] == "authorization_code"
        assert request_data["code"] == "test_auth_code"


@pytest.mark.asyncio
async def test_mcp_tool_scope_enforcement(shared_infrastructure):
    """Test that MCP tools enforce scope requirements.

    This test verifies that:
    1. Tools reject requests without required scopes
    2. Tools allow requests with appropriate scopes
    3. Error messages are clear about missing scopes

    Expected: Proper scope enforcement for all tools
    """
    context_memory, task_queue, supervisor = shared_infrastructure

    # Create context without write permissions
    read_only_context = MockMCPContext(scopes=["research:read"])

    # Test start_research requires research:write
    with pytest.raises(PermissionError, match="research:write scope required"):
        await start_research(
            goal="Test goal",
            context=read_only_context
        )

    # Create context with write permissions
    write_context = MockMCPContext(scopes=["research:write", "research:read"])

    # Test start_research succeeds with correct scope
    with patch('src.managers.research.ResearchManager.start_research') as mock_start:
        from src.core.models import ResearchProject

        mock_start.return_value = ResearchProject(
            id="res_123",
            goal="Test goal",
            domain="biology",
            status="initializing",
            created_at=datetime.utcnow(),
            hypothesis_count=0
        )

        result = await start_research(
            goal="Test goal",
            context=write_context
        )

        assert result["research_id"] == "res_123"

    # Test generate_hypotheses requires hypotheses:generate
    no_gen_context = MockMCPContext(scopes=["research:read", "research:write"])

    with pytest.raises(PermissionError, match="hypotheses:generate scope required"):
        await generate_hypotheses(
            research_id="res_123",
            context=no_gen_context
        )

    # Test review_hypothesis requires reviews:write
    no_review_context = MockMCPContext(scopes=["research:read", "hypotheses:generate"])

    with pytest.raises(PermissionError, match="reviews:write scope required"):
        await review_hypothesis(
            hypothesis_id="hyp_1",
            context=no_review_context
        )


@pytest.mark.asyncio
async def test_mcp_error_handling(shared_infrastructure):
    """Test MCP tool error handling.

    This test verifies that:
    1. Invalid inputs are rejected with clear errors
    2. Not found resources return appropriate errors
    3. Errors are properly propagated to MCP layer

    Expected: Clear, actionable error messages
    """
    context_memory, task_queue, supervisor = shared_infrastructure
    context = MockMCPContext()

    # Test invalid hypothesis count
    with pytest.raises(ValueError, match="Maximum 100 hypotheses per generation"):
        await start_research(
            goal="Test goal",
            hypothesis_count=150,
            context=context
        )

    # Test invalid generation method
    with pytest.raises(ValueError, match="Invalid method"):
        await generate_hypotheses(
            research_id="res_123",
            count=10,
            method="invalid_method",
            context=context
        )

    # Test invalid evolution strategy
    with pytest.raises(ValueError, match="Invalid strategy"):
        await evolve_hypothesis(
            hypothesis_id="hyp_1",
            strategy="invalid_strategy",
            context=context
        )

    # Test invalid review type
    with pytest.raises(ValueError, match="Invalid review_type"):
        await review_hypothesis(
            hypothesis_id="hyp_1",
            review_type="invalid_type",
            context=context
        )

    # Test research not found
    with patch('src.managers.research.ResearchManager.get_research_status') as mock_status:
        mock_status.side_effect = ValueError("Research project not found: nonexistent")

        with pytest.raises(ValueError, match="Research project not found"):
            await get_research_status(
                research_id="nonexistent",
                context=context
            )
