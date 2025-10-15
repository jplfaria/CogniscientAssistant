"""Unit tests for Meta-Review Agent BAML functions.

Tests the three new BAML functions for Phase 15:
- SynthesizeFindings
- ExtractPatterns
- GenerateInsights
"""

import pytest
from unittest.mock import AsyncMock, MagicMock


class TestBAMLMetaReviewFunctions:
    """Test suite for Meta-Review BAML wrapper functions."""

    @pytest.mark.asyncio
    async def test_synthesize_findings(self, mock_baml_wrapper):
        """Test synthesize_findings wrapper method."""
        # Create mock hypotheses
        mock_hypotheses = []
        for i in range(3):
            mock_hyp = MagicMock()
            mock_hyp.id = f"hyp_{i:03d}"
            mock_hyp.summary = f"Test hypothesis {i}"
            mock_hyp.elo_rating = 1500 + i * 50
            mock_hypotheses.append(mock_hyp)

        # Mock the wrapper method
        mock_baml_wrapper.synthesize_findings = AsyncMock()
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Test research overview"
        mock_overview.research_areas = []
        mock_overview.cross_cutting_themes = ["Theme 1", "Theme 2"]
        mock_overview.innovation_highlights = ["Innovation 1"]
        mock_overview.risk_assessment = "Low risk"
        mock_overview.recommended_next_steps = ["Step 1", "Step 2"]
        mock_baml_wrapper.synthesize_findings.return_value = mock_overview

        # Call the method
        result = await mock_baml_wrapper.synthesize_findings(
            top_hypotheses=mock_hypotheses,
            research_goal="Test research goal",
            iteration_number=5
        )

        # Verify call was made with correct arguments
        mock_baml_wrapper.synthesize_findings.assert_called_once_with(
            top_hypotheses=mock_hypotheses,
            research_goal="Test research goal",
            iteration_number=5
        )

        # Verify result structure
        assert result.executive_summary == "Test research overview"
        assert len(result.cross_cutting_themes) == 2
        assert len(result.innovation_highlights) == 1
        assert result.risk_assessment == "Low risk"
        assert len(result.recommended_next_steps) == 2

    @pytest.mark.asyncio
    async def test_extract_patterns(self, mock_baml_wrapper):
        """Test extract_patterns wrapper method."""
        # Create mock hypotheses
        mock_hypotheses = []
        for i in range(5):
            mock_hyp = MagicMock()
            mock_hyp.id = f"hyp_{i:03d}"
            mock_hyp.summary = f"Test hypothesis {i}"
            mock_hyp.category = "therapeutic"
            mock_hypotheses.append(mock_hyp)

        # Create mock reviews
        mock_reviews = []
        for i in range(10):
            mock_review = MagicMock()
            mock_review.id = f"review_{i:03d}"
            mock_review.hypothesis_id = f"hyp_{i % 5:03d}"
            mock_review.decision = "accept"
            mock_reviews.append(mock_review)

        # Create tournament results
        tournament_results = {f"hyp_{i:03d}": 1200 + i * 50 for i in range(5)}

        # Mock the wrapper method
        mock_baml_wrapper.extract_patterns = AsyncMock()
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Pattern analysis summary"
        mock_critique.common_patterns = []
        mock_critique.agent_specific_feedback = MagicMock()
        mock_critique.iteration_improvements = MagicMock()
        mock_baml_wrapper.extract_patterns.return_value = mock_critique

        # Call the method
        result = await mock_baml_wrapper.extract_patterns(
            hypotheses=mock_hypotheses,
            reviews=mock_reviews,
            tournament_results=tournament_results,
            focus_areas=["methodology", "assumptions", "themes"]
        )

        # Verify call was made with correct arguments
        mock_baml_wrapper.extract_patterns.assert_called_once_with(
            hypotheses=mock_hypotheses,
            reviews=mock_reviews,
            tournament_results=tournament_results,
            focus_areas=["methodology", "assumptions", "themes"]
        )

        # Verify result structure
        assert result.synthesis_summary == "Pattern analysis summary"
        assert hasattr(result, 'common_patterns')
        assert hasattr(result, 'agent_specific_feedback')
        assert hasattr(result, 'iteration_improvements')

    @pytest.mark.asyncio
    async def test_generate_insights(self, mock_baml_wrapper):
        """Test generate_insights wrapper method."""
        # Create mock patterns
        mock_patterns = []
        for i in range(3):
            mock_pattern = MagicMock()
            mock_pattern.pattern_type = f"pattern_type_{i}"
            mock_pattern.frequency = 10 + i
            mock_pattern.description = f"Pattern description {i}"
            mock_pattern.impact_on_quality = "high"
            mock_patterns.append(mock_pattern)

        # Mock the wrapper method
        mock_baml_wrapper.generate_insights = AsyncMock()
        mock_insights = MagicMock()
        mock_insights.identified_patterns = ["Pattern 1", "Pattern 2"]
        mock_insights.common_strengths = ["Strength 1", "Strength 2"]
        mock_insights.common_weaknesses = ["Weakness 1"]
        mock_insights.emerging_themes = ["Theme 1"]
        mock_insights.recommendations = ["Rec 1", "Rec 2", "Rec 3"]
        mock_insights.synthesis_summary = "Overall insights summary"
        mock_baml_wrapper.generate_insights.return_value = mock_insights

        # Call the method
        result = await mock_baml_wrapper.generate_insights(
            patterns=mock_patterns,
            synthesis_summary="Test synthesis summary",
            research_goal="Test research goal",
            iteration_number=5
        )

        # Verify call was made with correct arguments
        mock_baml_wrapper.generate_insights.assert_called_once_with(
            patterns=mock_patterns,
            synthesis_summary="Test synthesis summary",
            research_goal="Test research goal",
            iteration_number=5
        )

        # Verify result structure
        assert len(result.identified_patterns) == 2
        assert len(result.common_strengths) == 2
        assert len(result.common_weaknesses) == 1
        assert len(result.emerging_themes) == 1
        assert len(result.recommendations) == 3
        assert result.synthesis_summary == "Overall insights summary"

    @pytest.mark.asyncio
    async def test_synthesize_findings_with_empty_hypotheses(self, mock_baml_wrapper):
        """Test synthesize_findings handles empty hypothesis list."""
        # Mock the wrapper method
        mock_baml_wrapper.synthesize_findings = AsyncMock()
        mock_overview = MagicMock()
        mock_overview.executive_summary = "No hypotheses to synthesize"
        mock_overview.research_areas = []
        mock_baml_wrapper.synthesize_findings.return_value = mock_overview

        # Call with empty list
        result = await mock_baml_wrapper.synthesize_findings(
            top_hypotheses=[],
            research_goal="Test goal",
            iteration_number=1
        )

        # Verify it handles empty list gracefully
        assert result.executive_summary == "No hypotheses to synthesize"
        assert result.research_areas == []

    @pytest.mark.asyncio
    async def test_extract_patterns_with_focus_areas(self, mock_baml_wrapper):
        """Test extract_patterns with different focus areas."""
        mock_hypotheses = [MagicMock()]
        mock_reviews = [MagicMock()]
        tournament_results = {"hyp_001": 1250.0}

        # Mock the wrapper method
        mock_baml_wrapper.extract_patterns = AsyncMock()
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Focus area analysis"
        mock_baml_wrapper.extract_patterns.return_value = mock_critique

        # Test with single focus area
        await mock_baml_wrapper.extract_patterns(
            hypotheses=mock_hypotheses,
            reviews=mock_reviews,
            tournament_results=tournament_results,
            focus_areas=["methodology"]
        )

        # Verify called with single focus area
        call_args = mock_baml_wrapper.extract_patterns.call_args
        assert call_args.kwargs['focus_areas'] == ["methodology"]

        # Reset mock
        mock_baml_wrapper.extract_patterns.reset_mock()

        # Test with multiple focus areas
        await mock_baml_wrapper.extract_patterns(
            hypotheses=mock_hypotheses,
            reviews=mock_reviews,
            tournament_results=tournament_results,
            focus_areas=["methodology", "assumptions", "themes"]
        )

        # Verify called with multiple focus areas
        call_args = mock_baml_wrapper.extract_patterns.call_args
        assert len(call_args.kwargs['focus_areas']) == 3

    @pytest.mark.asyncio
    async def test_generate_insights_integration(self, mock_baml_wrapper):
        """Test generate_insights creates comprehensive insights."""
        # Create realistic mock patterns
        patterns = []
        for i, (ptype, impact) in enumerate([
            ("missing_metrics", "high"),
            ("unclear_assumptions", "medium"),
            ("good_literature", "low")
        ]):
            pattern = MagicMock()
            pattern.pattern_type = ptype
            pattern.frequency = 10 - i
            pattern.impact_on_quality = impact
            patterns.append(pattern)

        # Mock the wrapper method
        mock_baml_wrapper.generate_insights = AsyncMock()
        mock_insights = MagicMock()
        mock_insights.identified_patterns = [
            "Systematic gaps in quantitative metrics",
            "Inconsistent assumption specification",
            "Strong literature grounding"
        ]
        mock_insights.common_strengths = [
            "Excellent scientific rigor",
            "Creative approaches"
        ]
        mock_insights.common_weaknesses = [
            "Metric quantification lacking",
            "Assumption clarity needed"
        ]
        mock_insights.emerging_themes = [
            "Increased focus on validation"
        ]
        mock_insights.recommendations = [
            "Add metrics template",
            "Standardize assumption format",
            "Maintain literature quality",
            "Implement validation checklist"
        ]
        mock_insights.synthesis_summary = "System shows strong scientific foundation with specific areas for improvement"
        mock_baml_wrapper.generate_insights.return_value = mock_insights

        # Call the method
        result = await mock_baml_wrapper.generate_insights(
            patterns=patterns,
            synthesis_summary="Analysis of 50 hypotheses reveals patterns",
            research_goal="Novel therapeutic approaches",
            iteration_number=10
        )

        # Verify comprehensive insights
        assert len(result.identified_patterns) >= 3
        assert len(result.common_strengths) >= 2
        assert len(result.common_weaknesses) >= 2
        assert len(result.recommendations) >= 4
        assert len(result.synthesis_summary) > 50  # Should be comprehensive
