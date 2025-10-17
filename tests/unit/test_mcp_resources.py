"""Unit tests for MCP resources."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from src.mcp.resources import get_research_resource, get_hypothesis_resource


class TestGetResearchResource:
    """Tests for get_research_resource function."""

    @pytest.mark.asyncio
    async def test_research_resource_with_hypotheses(self):
        """Test research resource generation with hypotheses."""
        # Mock context with permissions
        context = MagicMock()
        context.scopes = ["research:read"]

        # Mock managers
        mock_research_manager = MagicMock()
        mock_hypothesis_manager = MagicMock()

        # Mock status
        mock_status = MagicMock()
        mock_status.goal = "Find treatments for liver fibrosis"
        mock_status.status = "active"
        mock_status.progress = 0.67
        mock_status.hypotheses_generated = 47
        mock_status.hypotheses_reviewed = 35
        mock_status.last_update = "2025-10-15T14:23:00Z"

        mock_research_manager.get_research_status = AsyncMock(return_value=mock_status)

        # Mock hypotheses
        mock_hypotheses = [
            {
                "id": "hyp_abc",
                "summary": "Target KDM4A demethylase",
                "elo_score": 1432,
                "rationale": "Based on literature showing KDM4A upregulation in fibrotic tissue"
            },
            {
                "id": "hyp_def",
                "summary": "Inhibit DNMT3B methylation",
                "elo_score": 1398,
                "rationale": "Novel connection between DNA methylation and cellular phenotype"
            }
        ]

        mock_hypothesis_manager.list_hypotheses = AsyncMock(return_value=mock_hypotheses)

        # Patch manager creation
        with patch("src.mcp.resources._get_research_manager", return_value=mock_research_manager), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            # Call resource function
            result = await get_research_resource("res_abc123", context)

            # Verify markdown format
            assert "# Research Project: res_abc123" in result
            assert "## Goal" in result
            assert "Find treatments for liver fibrosis" in result
            assert "## Status" in result
            assert "active (67% complete)" in result
            assert "## Statistics" in result
            assert "Hypotheses Generated: 47" in result
            assert "Hypotheses Reviewed: 35" in result
            assert "## Top Hypotheses" in result
            assert "Target KDM4A demethylase" in result
            assert "(ELO: 1432)" in result
            assert "Inhibit DNMT3B methylation" in result
            assert "(ELO: 1398)" in result

    @pytest.mark.asyncio
    async def test_research_resource_not_found(self):
        """Test research resource when project not found."""
        context = MagicMock()
        context.scopes = ["research:read"]

        # Mock managers
        mock_research_manager = MagicMock()
        mock_research_manager.get_research_status = AsyncMock(
            side_effect=ValueError("Research project not found")
        )

        with patch("src.mcp.resources._get_research_manager", return_value=mock_research_manager), \
             patch("src.mcp.resources._get_hypothesis_manager"):

            result = await get_research_resource("invalid_id", context)

            assert "# Research Project Not Found" in result
            assert "invalid_id" in result
            assert "Research project not found" in result

    @pytest.mark.asyncio
    async def test_research_resource_permission_denied(self):
        """Test research resource without required scope."""
        context = MagicMock()
        context.scopes = []  # No research:read scope

        with pytest.raises(PermissionError, match="research:read scope required"):
            await get_research_resource("res_abc123", context)

    @pytest.mark.asyncio
    async def test_research_resource_without_context(self):
        """Test research resource without context (no auth check)."""
        # Mock managers
        mock_research_manager = MagicMock()
        mock_hypothesis_manager = MagicMock()

        mock_status = MagicMock()
        mock_status.goal = "Test goal"
        mock_status.status = "active"
        mock_status.progress = 0.5
        mock_status.hypotheses_generated = 10
        mock_status.hypotheses_reviewed = 5
        mock_status.last_update = "2025-10-15T14:23:00Z"

        mock_research_manager.get_research_status = AsyncMock(return_value=mock_status)
        mock_hypothesis_manager.list_hypotheses = AsyncMock(return_value=[])

        with patch("src.mcp.resources._get_research_manager", return_value=mock_research_manager), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            result = await get_research_resource("res_abc123", context=None)

            assert "# Research Project: res_abc123" in result
            assert "Test goal" in result


class TestGetHypothesisResource:
    """Tests for get_hypothesis_resource function."""

    @pytest.mark.asyncio
    async def test_hypothesis_resource_complete(self):
        """Test hypothesis resource with complete data."""
        context = MagicMock()
        context.scopes = ["hypotheses:generate"]

        # Mock hypothesis data
        mock_hypothesis = {
            "id": "hyp_abc",
            "summary": "Target KDM4A demethylase to reverse stellate cell activation",
            "elo_score": 1432,
            "status": "reviewed",
            "rationale": "Based on literature showing KDM4A upregulation in fibrotic tissue and role in histone demethylation",
            "experimental_protocol": "Screen small molecule inhibitors of KDM4A using in vitro assays",
            "predictions": [
                "KDM4A inhibition will reduce stellate cell activation markers",
                "Treatment will decrease fibrotic gene expression"
            ],
            "citations": [
                "Smith et al. (2023) J Hepatology 78:123-134",
                "Jones et al. (2022) Nature Medicine 28:456-467"
            ]
        }

        # Mock context memory
        mock_context_memory = MagicMock()
        mock_context_memory.get = AsyncMock(return_value=[mock_hypothesis])

        # Patch the manager getter and context memory
        mock_hypothesis_manager = MagicMock()
        with patch("src.core.context_memory.ContextMemory", return_value=mock_context_memory), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            result = await get_hypothesis_resource("hyp_abc", context)

            # Verify markdown format
            assert "# Hypothesis: Target KDM4A demethylase" in result
            assert "**ID**: hyp_abc" in result
            assert "**ELO Score**: 1432" in result
            assert "**Status**: reviewed" in result
            assert "## Rationale" in result
            assert "KDM4A upregulation" in result
            assert "## Experimental Protocol" in result
            assert "Screen small molecule inhibitors" in result
            assert "## Predictions" in result
            assert "1. KDM4A inhibition will reduce" in result
            assert "2. Treatment will decrease" in result
            assert "## Literature Grounding" in result
            assert "Smith et al. (2023)" in result
            assert "Jones et al. (2022)" in result

    @pytest.mark.asyncio
    async def test_hypothesis_resource_minimal(self):
        """Test hypothesis resource with minimal data."""
        context = MagicMock()
        context.scopes = ["hypotheses:generate"]

        # Mock hypothesis with minimal data
        mock_hypothesis = {
            "id": "hyp_def",
            "summary": "Test hypothesis",
            "elo_score": 1200,
            "status": "pending"
        }

        mock_context_memory = MagicMock()
        mock_context_memory.get = AsyncMock(return_value=[mock_hypothesis])

        mock_hypothesis_manager = MagicMock()
        with patch("src.core.context_memory.ContextMemory", return_value=mock_context_memory), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            result = await get_hypothesis_resource("hyp_def", context)

            assert "# Hypothesis: Test hypothesis" in result
            assert "**ID**: hyp_def" in result
            assert "**ELO Score**: 1200" in result
            assert "**Status**: pending" in result
            # Should include sections even if empty
            assert "## Rationale" in result
            assert "N/A" in result

    @pytest.mark.asyncio
    async def test_hypothesis_resource_not_found(self):
        """Test hypothesis resource when hypothesis not found."""
        context = MagicMock()
        context.scopes = ["hypotheses:generate"]

        # Mock empty hypotheses list
        mock_context_memory = MagicMock()
        mock_context_memory.get = AsyncMock(return_value=[])

        mock_hypothesis_manager = MagicMock()
        with patch("src.core.context_memory.ContextMemory", return_value=mock_context_memory), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            result = await get_hypothesis_resource("invalid_id", context)

            assert "# Hypothesis Not Found" in result
            assert "invalid_id" in result

    @pytest.mark.asyncio
    async def test_hypothesis_resource_permission_denied(self):
        """Test hypothesis resource without required scope."""
        context = MagicMock()
        context.scopes = []  # No hypotheses:generate scope

        with pytest.raises(PermissionError, match="hypotheses:generate scope required"):
            await get_hypothesis_resource("hyp_abc", context)

    @pytest.mark.asyncio
    async def test_hypothesis_resource_without_context(self):
        """Test hypothesis resource without context (no auth check)."""
        # Mock hypothesis
        mock_hypothesis = {
            "id": "hyp_abc",
            "summary": "Test hypothesis",
            "elo_score": 1300,
            "status": "pending",
            "rationale": "Test rationale",
            "experimental_protocol": "Test protocol"
        }

        mock_context_memory = MagicMock()
        mock_context_memory.get = AsyncMock(return_value=[mock_hypothesis])

        mock_hypothesis_manager = MagicMock()
        with patch("src.core.context_memory.ContextMemory", return_value=mock_context_memory), \
             patch("src.mcp.resources._get_hypothesis_manager", return_value=mock_hypothesis_manager):

            result = await get_hypothesis_resource("hyp_abc", context=None)

            assert "# Hypothesis: Test hypothesis" in result
            assert "**ELO Score**: 1300" in result


class TestResourceHelpers:
    """Tests for resource helper functions."""

    def test_has_scope_with_scope(self):
        """Test _has_scope when scope is present."""
        from src.mcp.resources import _has_scope

        context = MagicMock()
        context.scopes = ["research:read", "hypotheses:generate"]

        assert _has_scope(context, "research:read") is True
        assert _has_scope(context, "hypotheses:generate") is True

    def test_has_scope_without_scope(self):
        """Test _has_scope when scope is absent."""
        from src.mcp.resources import _has_scope

        context = MagicMock()
        context.scopes = ["research:read"]

        assert _has_scope(context, "admin") is False

    def test_has_scope_no_scopes_attribute(self):
        """Test _has_scope when context has no scopes attribute."""
        from src.mcp.resources import _has_scope

        context = MagicMock(spec=[])  # No attributes

        assert _has_scope(context, "research:read") is False
