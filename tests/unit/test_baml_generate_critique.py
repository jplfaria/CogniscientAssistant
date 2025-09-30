"""Unit tests for GenerateCritique BAML function."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from src.llm.baml_wrapper import BAMLWrapper


@pytest.fixture
def mock_hypothesis():
    """Create a mock hypothesis for testing."""
    hypothesis = MagicMock()
    hypothesis.id = "test-hyp-critique-123"
    hypothesis.summary = "Test hypothesis for critique"
    hypothesis.category = "mechanistic"
    hypothesis.full_description = "Detailed mechanistic hypothesis for testing critique"
    hypothesis.novelty_claim = "Novel mechanism approach"
    hypothesis.assumptions = [
        "Assumption 1: Protein X binds to target Y",
        "Assumption 2: Binding leads to conformational change",
        "Assumption 3: Change activates downstream pathway"
    ]
    hypothesis.reasoning = "Based on structural evidence"
    hypothesis.confidence_score = 0.75
    hypothesis.generation_method = "literature_based"
    hypothesis.created_at = "2024-01-01T00:00:00Z"

    # Mock experimental protocol
    mock_protocol = MagicMock()
    mock_protocol.objective = "Test mechanism validation"
    mock_protocol.methodology = "Structural and functional assays"
    mock_protocol.required_resources = ["Protein samples", "Assay kits", "Imaging equipment"]
    mock_protocol.timeline = "9 months"
    mock_protocol.success_metrics = ["Binding affinity", "Activity change"]
    mock_protocol.potential_challenges = ["Protein stability", "Assay sensitivity"]
    mock_protocol.safety_considerations = ["Lab safety protocols"]
    hypothesis.experimental_protocol = mock_protocol
    hypothesis.supporting_evidence = []

    return hypothesis


@pytest.mark.asyncio
async def test_generate_critique_deep_verification(mock_hypothesis):
    """Test deep verification critique generation."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["assumption_validity", "logical_consistency"],
    )

    assert critique is not None
    assert critique.hypothesis_id == mock_hypothesis.id
    assert critique.review_type == "deep_verification"
    assert hasattr(critique, "assumption_decomposition")
    assert critique.assumption_decomposition is not None


@pytest.mark.asyncio
async def test_generate_critique_simulation(mock_hypothesis):
    """Test simulation critique generation."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["mechanism_feasibility", "failure_points"],
    )

    assert critique is not None
    assert critique.hypothesis_id == mock_hypothesis.id
    assert critique.review_type == "simulation"
    assert hasattr(critique, "simulation_results")
    assert critique.simulation_results is not None


@pytest.mark.asyncio
async def test_critique_has_required_scores(mock_hypothesis):
    """Test that critique includes all required scores."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["comprehensive"],
    )

    assert critique.scores is not None
    assert hasattr(critique.scores, "correctness")
    assert hasattr(critique.scores, "quality")
    assert hasattr(critique.scores, "novelty")
    assert hasattr(critique.scores, "safety")
    assert hasattr(critique.scores, "feasibility")


@pytest.mark.asyncio
async def test_critique_has_decision(mock_hypothesis):
    """Test that critique includes a decision."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["assumption_validity"],
    )

    assert critique.decision is not None
    assert critique.decision in ["accept", "reject", "revise"]


@pytest.mark.asyncio
async def test_critique_feedback_components(mock_hypothesis):
    """Test that critique includes all feedback components."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["mechanism_analysis"],
    )

    assert critique.narrative_feedback is not None
    assert isinstance(critique.key_strengths, list)
    assert isinstance(critique.key_weaknesses, list)
    assert isinstance(critique.improvement_suggestions, list)
    assert critique.confidence_level is not None


@pytest.mark.asyncio
async def test_deep_verification_assumption_structure(mock_hypothesis):
    """Test that deep verification includes properly structured assumption decomposition."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["assumption_validity", "criticality"],
    )

    assert critique.assumption_decomposition is not None
    assert len(critique.assumption_decomposition) > 0

    # Check structure of first assumption
    first_assumption = critique.assumption_decomposition[0]
    assert hasattr(first_assumption, "assumption")
    assert hasattr(first_assumption, "validity")
    assert hasattr(first_assumption, "evidence")
    assert hasattr(first_assumption, "criticality")


@pytest.mark.asyncio
async def test_simulation_results_structure(mock_hypothesis):
    """Test that simulation critique includes properly structured simulation results."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["mechanism_steps", "failure_analysis"],
    )

    assert critique.simulation_results is not None
    assert hasattr(critique.simulation_results, "mechanism_steps")
    assert hasattr(critique.simulation_results, "failure_points")
    assert hasattr(critique.simulation_results, "predicted_outcomes")

    # Check that mechanism steps is a list
    assert isinstance(critique.simulation_results.mechanism_steps, list)
    assert len(critique.simulation_results.mechanism_steps) > 0


@pytest.mark.asyncio
async def test_simulation_failure_points_structure(mock_hypothesis):
    """Test that simulation failure points have required fields."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["failure_point_analysis"],
    )

    assert critique.simulation_results is not None
    assert len(critique.simulation_results.failure_points) > 0

    # Check structure of first failure point
    first_failure = critique.simulation_results.failure_points[0]
    assert hasattr(first_failure, "step")
    assert hasattr(first_failure, "probability")
    assert hasattr(first_failure, "impact")

    # Probability should be between 0 and 1
    assert 0 <= first_failure.probability <= 1


@pytest.mark.asyncio
async def test_critique_with_error_handling(mock_hypothesis):
    """Test error handling in critique generation."""
    wrapper = BAMLWrapper()

    # Mock the client to raise an exception
    with patch.object(wrapper._client, 'GenerateCritique', AsyncMock(side_effect=Exception("Critique API Error"))):
        with pytest.raises(Exception) as exc_info:
            await wrapper.generate_critique(
                hypothesis=mock_hypothesis,
                critique_type="deep_verification",
                evaluation_criteria=["test"],
            )

        assert "Critique API Error" in str(exc_info.value)


@pytest.mark.asyncio
async def test_critique_multiple_evaluation_criteria(mock_hypothesis):
    """Test critique with multiple evaluation criteria."""
    wrapper = BAMLWrapper()

    criteria = [
        "assumption_validity",
        "logical_consistency",
        "evidence_support",
        "criticality_assessment",
        "failure_analysis"
    ]

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=criteria,
    )

    assert critique is not None
    assert critique.scores is not None


@pytest.mark.asyncio
async def test_deep_verification_no_simulation_results(mock_hypothesis):
    """Test that deep verification critique does not include simulation results."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["assumptions"],
    )

    # Deep verification should have assumption_decomposition but not simulation_results
    assert critique.assumption_decomposition is not None
    # simulation_results should be None for deep verification
    assert critique.simulation_results is None


@pytest.mark.asyncio
async def test_simulation_no_assumption_decomposition(mock_hypothesis):
    """Test that simulation critique does not include assumption decomposition."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["mechanism"],
    )

    # Simulation should have simulation_results but not assumption_decomposition
    assert critique.simulation_results is not None
    # assumption_decomposition should be None for simulation
    assert critique.assumption_decomposition is None


@pytest.mark.asyncio
async def test_critique_time_tracking(mock_hypothesis):
    """Test that critique includes time tracking."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="deep_verification",
        evaluation_criteria=["comprehensive"],
    )

    assert hasattr(critique, "time_spent_seconds")
    assert critique.time_spent_seconds is not None


@pytest.mark.asyncio
async def test_critique_reviewer_identification(mock_hypothesis):
    """Test that critique includes reviewer agent identification."""
    wrapper = BAMLWrapper()

    critique = await wrapper.generate_critique(
        hypothesis=mock_hypothesis,
        critique_type="simulation",
        evaluation_criteria=["analysis"],
    )

    assert hasattr(critique, "reviewer_agent_id")
    assert critique.reviewer_agent_id is not None
