"""Unit tests for GenerateReview BAML function."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from src.llm.baml_wrapper import BAMLWrapper


@pytest.fixture
def mock_hypothesis():
    """Create a mock hypothesis for testing."""
    hypothesis = MagicMock()
    hypothesis.id = "test-hyp-123"
    hypothesis.summary = "Test hypothesis summary"
    hypothesis.category = "therapeutic"
    hypothesis.full_description = "Detailed test hypothesis"
    hypothesis.novelty_claim = "Novel approach"
    hypothesis.assumptions = ["Assumption 1", "Assumption 2"]
    hypothesis.reasoning = "Based on evidence"
    hypothesis.confidence_score = 0.85
    hypothesis.generation_method = "literature_based"
    hypothesis.created_at = "2024-01-01T00:00:00Z"

    # Mock experimental protocol
    mock_protocol = MagicMock()
    mock_protocol.objective = "Test objective"
    mock_protocol.methodology = "Test methodology"
    mock_protocol.required_resources = ["Resource 1", "Resource 2"]
    mock_protocol.timeline = "6 months"
    mock_protocol.success_metrics = ["Metric 1", "Metric 2"]
    mock_protocol.potential_challenges = ["Challenge 1"]
    mock_protocol.safety_considerations = ["Safety 1"]
    hypothesis.experimental_protocol = mock_protocol
    hypothesis.supporting_evidence = []

    return hypothesis


@pytest.mark.asyncio
async def test_generate_review_basic(mock_hypothesis):
    """Test basic review generation."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="initial",
        evaluation_criteria=["plausibility", "alignment"],
        literature_enabled=False,
    )

    assert review is not None
    assert review.hypothesis_id == mock_hypothesis.id
    assert review.review_type == "initial"
    assert hasattr(review, "scores")
    assert hasattr(review, "narrative_feedback")
    assert hasattr(review, "key_strengths")
    assert hasattr(review, "key_weaknesses")


@pytest.mark.asyncio
async def test_generate_review_with_literature(mock_hypothesis):
    """Test review generation with literature enabled."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="full",
        evaluation_criteria=["novelty", "testability", "safety"],
        literature_enabled=True,
    )

    assert review is not None
    assert review.hypothesis_id == mock_hypothesis.id
    assert review.review_type == "full"


@pytest.mark.asyncio
async def test_generate_review_with_tournament_context(mock_hypothesis):
    """Test review generation with tournament context."""
    wrapper = BAMLWrapper()
    tournament_context = "This hypothesis performed well in previous rounds"

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="tournament",
        evaluation_criteria=["comparative_strength"],
        literature_enabled=False,
        tournament_context=tournament_context,
    )

    assert review is not None
    assert review.hypothesis_id == mock_hypothesis.id
    assert review.review_type == "tournament"


@pytest.mark.asyncio
async def test_generate_review_observation_type(mock_hypothesis):
    """Test observation review type."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="observation",
        evaluation_criteria=["explanatory_power", "consistency"],
        literature_enabled=False,
    )

    assert review is not None
    assert review.review_type == "observation"


@pytest.mark.asyncio
async def test_generate_review_scores_present(mock_hypothesis):
    """Test that review includes all required scores."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="full",
        evaluation_criteria=["all_criteria"],
        literature_enabled=True,
    )

    assert review.scores is not None
    assert hasattr(review.scores, "correctness")
    assert hasattr(review.scores, "quality")
    assert hasattr(review.scores, "novelty")
    assert hasattr(review.scores, "safety")
    assert hasattr(review.scores, "feasibility")


@pytest.mark.asyncio
async def test_generate_review_decision_present(mock_hypothesis):
    """Test that review includes a decision."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="initial",
        evaluation_criteria=["basic_checks"],
        literature_enabled=False,
    )

    assert review.decision is not None
    assert review.decision in ["accept", "reject", "revise"]


@pytest.mark.asyncio
async def test_generate_review_feedback_components(mock_hypothesis):
    """Test that review includes all feedback components."""
    wrapper = BAMLWrapper()

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="full",
        evaluation_criteria=["comprehensive"],
        literature_enabled=True,
    )

    assert review.narrative_feedback is not None
    assert isinstance(review.key_strengths, list)
    assert isinstance(review.key_weaknesses, list)
    assert isinstance(review.improvement_suggestions, list)
    assert review.confidence_level is not None


@pytest.mark.asyncio
async def test_generate_review_with_error_handling(mock_hypothesis):
    """Test error handling in review generation."""
    wrapper = BAMLWrapper()

    # Mock the client to raise an exception
    with patch.object(wrapper._client, 'GenerateReview', AsyncMock(side_effect=Exception("API Error"))):
        with pytest.raises(Exception) as exc_info:
            await wrapper.generate_review(
                hypothesis=mock_hypothesis,
                review_type="initial",
                evaluation_criteria=["test"],
                literature_enabled=False,
            )

        assert "API Error" in str(exc_info.value)


@pytest.mark.asyncio
async def test_generate_review_multiple_criteria(mock_hypothesis):
    """Test review with multiple evaluation criteria."""
    wrapper = BAMLWrapper()

    criteria = [
        "scientific_validity",
        "novelty_assessment",
        "feasibility_analysis",
        "safety_evaluation",
        "impact_potential"
    ]

    review = await wrapper.generate_review(
        hypothesis=mock_hypothesis,
        review_type="full",
        evaluation_criteria=criteria,
        literature_enabled=True,
    )

    assert review is not None
    assert review.scores is not None