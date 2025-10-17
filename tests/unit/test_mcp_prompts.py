"""Unit tests for MCP Prompt Templates.

Tests prompt template implementations including:
- Research workflow prompt generation
- Hypothesis analysis prompt generation
- Research strategy prompt generation
- Template content validation
- Resource integration
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from src.mcp.prompts import (
    research_workflow_prompt,
    hypothesis_analysis_prompt,
    research_strategy_prompt
)


class TestResearchWorkflowPrompt:
    """Tests for research_workflow_prompt function."""

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_returns_markdown(self):
        """Test that research workflow prompt returns markdown formatted text."""
        result = await research_workflow_prompt()

        # Verify markdown formatting
        assert "# AI Co-Scientist Research Workflow" in result
        assert "## 1. Start Research Project" in result
        assert "## 2. Generate Initial Hypotheses" in result
        assert "## 3. Monitor Progress" in result
        assert "## 4. Review Hypotheses" in result
        assert "## 5. Rank Hypotheses" in result
        assert "## 6. Evolve Top Hypotheses" in result
        assert "## 7. Iterate" in result
        assert "## 8. Export Results" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_includes_examples(self):
        """Test that workflow prompt includes usage examples."""
        result = await research_workflow_prompt()

        # Verify examples are present
        assert "start_research(" in result
        assert "generate_hypotheses(" in result
        assert "get_research_status(" in result
        assert "review_hypothesis(" in result
        assert "evolve_hypothesis(" in result
        assert "get_results(" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_includes_tips(self):
        """Test that workflow prompt includes practical tips."""
        result = await research_workflow_prompt()

        # Verify tips section
        assert "## Tips for Best Results" in result
        assert "Generate in batches" in result
        assert "Review before ranking" in result
        assert "Evolve only top candidates" in result
        assert "Monitor ELO scores" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_includes_advanced_workflow(self):
        """Test that workflow prompt includes advanced workflow guidance."""
        result = await research_workflow_prompt()

        # Verify advanced workflow section
        assert "## Advanced Workflow" in result
        assert "iterative improvement" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_includes_troubleshooting(self):
        """Test that workflow prompt includes common issues."""
        result = await research_workflow_prompt()

        # Verify common issues section
        assert "## Common Issues" in result
        assert "Slow generation" in result
        assert "Low ELO scores" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_accepts_context(self):
        """Test that workflow prompt accepts optional context parameter."""
        mock_context = MagicMock()
        result = await research_workflow_prompt(context=mock_context)

        # Should still return valid prompt even with context
        assert "# AI Co-Scientist Research Workflow" in result

    @pytest.mark.asyncio
    async def test_research_workflow_prompt_returns_stripped_text(self):
        """Test that workflow prompt returns stripped text without extra whitespace."""
        result = await research_workflow_prompt()

        # Verify no leading/trailing whitespace
        assert result == result.strip()
        # Verify not empty
        assert len(result) > 100


class TestHypothesisAnalysisPrompt:
    """Tests for hypothesis_analysis_prompt function."""

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_requires_hypothesis_id(self):
        """Test that hypothesis analysis prompt requires hypothesis_id."""
        # This should work without error
        result = await hypothesis_analysis_prompt("hyp_abc123")
        assert "hyp_abc123" in result

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_includes_analysis_tasks(self):
        """Test that analysis prompt includes structured analysis tasks."""
        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify analysis sections
        assert "## Analysis Tasks" in result
        assert "### 1. Testability Assessment" in result
        assert "### 2. Literature Review" in result
        assert "### 3. Mechanism Analysis" in result
        assert "### 4. Impact Assessment" in result
        assert "### 5. Comparison with Alternatives" in result
        assert "### 6. Experimental Design" in result

    @pytest.mark.asyncio
    @patch('src.mcp.resources.get_hypothesis_resource')
    async def test_hypothesis_analysis_prompt_includes_questions(self, mock_get_resource):
        """Test that analysis prompt includes guiding questions."""
        # Mock hypothesis resource to avoid loading issues
        mock_get_resource.return_value = "# Hypothesis: Test\n\nMocked content"

        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify questions are present
        assert "Questions to answer:" in result
        assert "Are the predictions specific enough to test?" in result
        assert "What existing research supports this hypothesis?" in result
        assert "Is the proposed mechanism plausible given current knowledge?" in result

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_includes_actions(self):
        """Test that analysis prompt includes recommended actions."""
        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify action recommendations
        assert "**Action:**" in result
        assert "review_hypothesis" in result
        assert "evolve_hypothesis" in result
        assert "list_hypotheses" in result

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_includes_next_steps(self):
        """Test that analysis prompt includes next steps section."""
        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify next steps guidance
        assert "## Recommended Next Steps" in result
        assert "If hypothesis looks very promising:" in result
        assert "If hypothesis needs improvement:" in result
        assert "If hypothesis should be combined with others:" in result
        assert "If hypothesis is not promising:" in result

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_includes_deliverables(self):
        """Test that analysis prompt includes deliverables section."""
        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify deliverables section
        assert "## Analysis Deliverables" in result
        assert "Testability score" in result
        assert "Key literature references" in result
        assert "Mechanism diagram" in result

    @pytest.mark.asyncio
    @patch('src.mcp.resources.get_hypothesis_resource')
    async def test_hypothesis_analysis_prompt_integrates_resource(self, mock_get_resource):
        """Test that analysis prompt integrates hypothesis resource content."""
        # Mock hypothesis resource
        mock_resource_content = """# Hypothesis: Test Hypothesis

**ID**: hyp_abc123
**ELO Score**: 1450
**Status**: reviewed

## Rationale
This is a test rationale.

## Experimental Protocol
This is a test protocol."""

        mock_get_resource.return_value = mock_resource_content

        result = await hypothesis_analysis_prompt("hyp_abc123")

        # Verify resource content is included
        assert "# Hypothesis: Test Hypothesis" in result
        assert "**ELO Score**: 1450" in result
        assert "This is a test rationale" in result

        # Verify resource function was called
        mock_get_resource.assert_called_once()

    @pytest.mark.asyncio
    @patch('src.mcp.resources.get_hypothesis_resource')
    async def test_hypothesis_analysis_prompt_handles_resource_error(self, mock_get_resource):
        """Test that analysis prompt handles resource loading errors gracefully."""
        # Mock resource loading failure
        mock_get_resource.side_effect = ValueError("Hypothesis not found")

        result = await hypothesis_analysis_prompt("hyp_invalid")

        # Should still return valid prompt with placeholder
        assert "# Deep Hypothesis Analysis: hyp_invalid" in result
        assert "Failed to load hypothesis details" in result
        # Should still include analysis tasks
        assert "## Analysis Tasks" in result

    @pytest.mark.asyncio
    async def test_hypothesis_analysis_prompt_accepts_context(self):
        """Test that analysis prompt accepts optional context parameter."""
        mock_context = MagicMock()
        result = await hypothesis_analysis_prompt("hyp_abc123", context=mock_context)

        # Should still return valid prompt
        assert "# Deep Hypothesis Analysis: hyp_abc123" in result


class TestResearchStrategyPrompt:
    """Tests for research_strategy_prompt function."""

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_requires_research_id(self):
        """Test that research strategy prompt requires research_id."""
        result = await research_strategy_prompt("res_abc123")
        assert "res_abc123" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_planning_tasks(self):
        """Test that strategy prompt includes strategic planning tasks."""
        result = await research_strategy_prompt("res_abc123")

        # Verify strategic planning sections
        assert "## Strategic Planning Tasks" in result
        assert "### 1. Current State Assessment" in result
        assert "### 2. Hypothesis Portfolio Analysis" in result
        assert "### 3. Prioritization Strategy" in result
        assert "### 4. Resource Allocation" in result
        assert "### 5. Iteration Planning" in result
        assert "### 6. Risk Assessment" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_metrics(self):
        """Test that strategy prompt includes key metrics."""
        result = await research_strategy_prompt("res_abc123")

        # Verify metrics section
        assert "Key metrics to review:" in result
        assert "Number of hypotheses generated" in result
        assert "ELO score distribution" in result
        assert "Progress toward completion" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_phase_guidance(self):
        """Test that strategy prompt includes phase-specific guidance."""
        result = await research_strategy_prompt("res_abc123")

        # Verify phase guidance
        assert "**If early stage" in result
        assert "**If mid-stage" in result
        assert "**If late stage" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_risk_assessment(self):
        """Test that strategy prompt includes risk assessment."""
        result = await research_strategy_prompt("res_abc123")

        # Verify risk section
        assert "Potential risks:" in result
        assert "Hypothesis convergence" in result
        assert "Low ELO scores" in result
        assert "Resource exhaustion" in result
        assert "Mitigation strategies:" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_strategic_metrics(self):
        """Test that strategy prompt includes strategic metrics."""
        result = await research_strategy_prompt("res_abc123")

        # Verify strategic metrics section
        assert "## Strategic Metrics" in result
        assert "ELO convergence" in result
        assert "Diversity" in result
        assert "Review coverage" in result
        assert "Evolution effectiveness" in result

    @pytest.mark.asyncio
    @patch('src.mcp.resources.get_research_resource')
    async def test_research_strategy_prompt_integrates_resource(self, mock_get_resource):
        """Test that strategy prompt integrates research resource content."""
        # Mock research resource
        mock_resource_content = """# Research Project: res_abc123

## Goal
Find novel treatments for liver fibrosis

## Status
active (67% complete)

## Statistics
- Hypotheses Generated: 47
- Hypotheses Reviewed: 35"""

        mock_get_resource.return_value = mock_resource_content

        result = await research_strategy_prompt("res_abc123")

        # Verify resource content is included
        assert "# Research Project: res_abc123" in result
        assert "Find novel treatments for liver fibrosis" in result
        assert "active (67% complete)" in result

        # Verify resource function was called
        mock_get_resource.assert_called_once()

    @pytest.mark.asyncio
    @patch('src.mcp.resources.get_research_resource')
    async def test_research_strategy_prompt_handles_resource_error(self, mock_get_resource):
        """Test that strategy prompt handles resource loading errors gracefully."""
        # Mock resource loading failure
        mock_get_resource.side_effect = ValueError("Research not found")

        result = await research_strategy_prompt("res_invalid")

        # Should still return valid prompt with placeholder
        assert "# Research Strategy Planning: res_invalid" in result
        assert "Failed to load project details" in result
        # Should still include planning tasks
        assert "## Strategic Planning Tasks" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_accepts_context(self):
        """Test that strategy prompt accepts optional context parameter."""
        mock_context = MagicMock()
        result = await research_strategy_prompt("res_abc123", context=mock_context)

        # Should still return valid prompt
        assert "# Research Strategy Planning: res_abc123" in result

    @pytest.mark.asyncio
    async def test_research_strategy_prompt_includes_next_steps(self):
        """Test that strategy prompt includes next steps guidance."""
        result = await research_strategy_prompt("res_abc123")

        # Verify next steps section
        assert "## Next Steps" in result
        assert "Based on your strategic analysis:" in result
        assert "Decide on next action:" in result


class TestPromptQuality:
    """Tests for overall prompt quality and consistency."""

    @pytest.mark.asyncio
    async def test_all_prompts_are_non_empty(self):
        """Test that all prompts return non-empty content."""
        workflow = await research_workflow_prompt()
        analysis = await hypothesis_analysis_prompt("hyp_abc")
        strategy = await research_strategy_prompt("res_abc")

        assert len(workflow) > 100
        assert len(analysis) > 100
        assert len(strategy) > 100

    @pytest.mark.asyncio
    async def test_all_prompts_use_markdown_formatting(self):
        """Test that all prompts use consistent markdown formatting."""
        workflow = await research_workflow_prompt()
        analysis = await hypothesis_analysis_prompt("hyp_abc")
        strategy = await research_strategy_prompt("res_abc")

        # All should have markdown headers
        for prompt in [workflow, analysis, strategy]:
            assert prompt.count("#") > 0  # Has headers
            assert "##" in prompt  # Has subheaders

    @pytest.mark.asyncio
    async def test_all_prompts_include_tool_references(self):
        """Test that all prompts reference appropriate MCP tools."""
        workflow = await research_workflow_prompt()
        analysis = await hypothesis_analysis_prompt("hyp_abc")
        strategy = await research_strategy_prompt("res_abc")

        # Workflow should reference core tools
        assert "start_research" in workflow
        assert "generate_hypotheses" in workflow

        # Analysis should reference analysis tools
        assert "review_hypothesis" in analysis
        assert "evolve_hypothesis" in analysis

        # Strategy should reference monitoring tools
        assert "get_research_status" in strategy
        assert "list_hypotheses" in strategy

    @pytest.mark.asyncio
    async def test_prompts_are_stripped(self):
        """Test that all prompts return stripped text."""
        workflow = await research_workflow_prompt()
        analysis = await hypothesis_analysis_prompt("hyp_abc")
        strategy = await research_strategy_prompt("res_abc")

        # All should be stripped (no leading/trailing whitespace)
        assert workflow == workflow.strip()
        assert analysis == analysis.strip()
        assert strategy == strategy.strip()


class TestPromptModularity:
    """Tests for prompt modularity and reusability."""

    @pytest.mark.asyncio
    async def test_prompts_can_be_called_multiple_times(self):
        """Test that prompts can be called multiple times without issues."""
        # Call each prompt multiple times
        workflow1 = await research_workflow_prompt()
        workflow2 = await research_workflow_prompt()

        analysis1 = await hypothesis_analysis_prompt("hyp_1")
        analysis2 = await hypothesis_analysis_prompt("hyp_2")

        strategy1 = await research_strategy_prompt("res_1")
        strategy2 = await research_strategy_prompt("res_2")

        # Workflow should be identical (no state)
        assert workflow1 == workflow2

        # Analysis and strategy should differ by ID
        assert "hyp_1" in analysis1
        assert "hyp_2" in analysis2
        assert "res_1" in strategy1
        assert "res_2" in strategy2

    @pytest.mark.asyncio
    async def test_prompts_handle_none_context_gracefully(self):
        """Test that prompts handle None context gracefully."""
        # All should work with None context
        workflow = await research_workflow_prompt(context=None)
        analysis = await hypothesis_analysis_prompt("hyp_abc", context=None)
        strategy = await research_strategy_prompt("res_abc", context=None)

        assert len(workflow) > 0
        assert len(analysis) > 0
        assert len(strategy) > 0
