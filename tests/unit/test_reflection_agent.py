"""Unit tests for Reflection Agent."""

import pytest
from datetime import datetime, timezone
from uuid import uuid4
from unittest.mock import AsyncMock, MagicMock

from src.agents.reflection import ReflectionAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    Citation,
    ReviewType,
    ReviewDecision,
    ReviewScores,
    AssumptionDecomposition,
    SimulationResults,
    FailurePoint,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider


@pytest.fixture
def mock_task_queue():
    """Create mock task queue."""
    return MagicMock(spec=TaskQueue)


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = AsyncMock(spec=ContextMemory)
    memory.get = AsyncMock(return_value=None)
    memory.set = AsyncMock(return_value=None)
    return memory


@pytest.fixture
def mock_llm_provider():
    """Create mock LLM provider."""
    return AsyncMock(spec=LLMProvider)


@pytest.fixture
def reflection_agent(mock_task_queue, mock_context_memory, mock_llm_provider):
    """Create ReflectionAgent instance."""
    return ReflectionAgent(
        task_queue=mock_task_queue,
        context_memory=mock_context_memory,
        llm_provider=mock_llm_provider
    )


@pytest.fixture
def sample_hypothesis():
    """Create sample hypothesis for testing."""
    protocol = ExperimentalProtocol(
        objective="Test KIRA6 efficacy in AML",
        methodology="In vitro testing with cell lines",
        required_resources=["KIRA6 compound", "AML cell lines"],
        timeline="6 months",
        success_metrics=["Cell viability reduction", "IRE1α activity"],
        potential_challenges=["Drug solubility", "Cell variability"],
        safety_considerations=["BSL-2 protocols", "Chemical handling"]
    )

    return Hypothesis(
        id=uuid4(),
        summary="KIRA6 inhibits IRE1α in AML treatment",
        category=HypothesisCategory.THERAPEUTIC,
        full_description="KIRA6 selectively inhibits IRE1α kinase activity to reduce ER stress in AML cells",
        novelty_claim="Novel use of KIRA6 as repurposed drug for AML",
        assumptions=["IRE1α is overactive in AML", "KIRA6 can penetrate membranes"],
        experimental_protocol=protocol,
        supporting_evidence=[],
        confidence_score=0.85,
        generation_method="literature_based",
        created_at=utcnow()
    )


class TestReflectionAgentInitialization:
    """Tests for ReflectionAgent initialization."""

    def test_initialization_with_defaults(self, mock_task_queue, mock_context_memory, mock_llm_provider):
        """Test agent initializes with default configuration."""
        agent = ReflectionAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider
        )

        assert agent.task_queue == mock_task_queue
        assert agent.context_memory == mock_context_memory
        assert agent.llm_provider == mock_llm_provider
        assert agent.confidence_threshold == 0.7
        assert agent._review_count == 0

    def test_initialization_with_config(self, mock_task_queue, mock_context_memory, mock_llm_provider):
        """Test agent initializes with custom configuration."""
        config = {
            'confidence_threshold': 0.8,
            'enable_literature_search': True
        }

        agent = ReflectionAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider,
            config=config
        )

        assert agent.confidence_threshold == 0.8
        assert agent.enable_literature_search is True

    def test_baml_wrapper_initialized(self, reflection_agent):
        """Test BAML wrapper is properly initialized."""
        assert reflection_agent.baml_wrapper is not None
        assert reflection_agent.baml_wrapper.provider == reflection_agent.llm_provider


class TestInitialReview:
    """Tests for initial review (quick filter)."""

    @pytest.mark.asyncio
    async def test_perform_initial_review(self, reflection_agent, sample_hypothesis):
        """Test initial review performs quick assessment."""
        review = await reflection_agent.perform_initial_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness', 'novelty']
        )

        assert review is not None
        assert review.hypothesis_id == sample_hypothesis.id
        assert review.review_type == ReviewType.INITIAL
        assert review.decision in [ReviewDecision.ACCEPT, ReviewDecision.REJECT, ReviewDecision.REVISE]
        assert review.scores.correctness >= 0.0
        assert review.scores.correctness <= 1.0

    @pytest.mark.asyncio
    async def test_initial_review_no_external_tools(self, reflection_agent, sample_hypothesis):
        """Test initial review doesn't use external tools."""
        review = await reflection_agent.perform_initial_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=reflection_agent.DEFAULT_CRITERIA
        )

        # Should complete quickly without literature
        assert review.time_spent_seconds < 120  # Should be under 2 minutes

    @pytest.mark.asyncio
    async def test_initial_review_stores_in_memory(self, reflection_agent, sample_hypothesis, mock_context_memory):
        """Test initial review is stored in context memory."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Should have called set to store review
        mock_context_memory.set.assert_called()
        # Check that one of the calls was for 'reviews' key
        call_list = mock_context_memory.set.call_args_list
        reviews_calls = [call for call in call_list if call[0][0] == 'reviews']
        assert len(reviews_calls) > 0, "Should have stored reviews in context memory"


class TestFullReview:
    """Tests for full review with comprehensive evaluation."""

    @pytest.mark.asyncio
    async def test_perform_full_review(self, reflection_agent, sample_hypothesis):
        """Test full review performs comprehensive assessment."""
        review = await reflection_agent.perform_full_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=reflection_agent.DEFAULT_CRITERIA,
            literature_enabled=True
        )

        assert review is not None
        assert review.review_type == ReviewType.FULL
        assert len(review.key_strengths) > 0
        assert len(review.key_weaknesses) > 0
        assert len(review.improvement_suggestions) > 0

    @pytest.mark.asyncio
    async def test_full_review_with_literature(self, reflection_agent, sample_hypothesis):
        """Test full review can use literature search."""
        review = await reflection_agent.perform_full_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness', 'novelty'],
            literature_enabled=True
        )

        assert review is not None
        # Literature citations may be present
        assert hasattr(review, 'literature_citations')

    @pytest.mark.asyncio
    async def test_full_review_without_literature(self, reflection_agent, sample_hypothesis):
        """Test full review works without literature."""
        review = await reflection_agent.perform_full_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness'],
            literature_enabled=False
        )

        assert review is not None
        assert review.narrative_feedback is not None


class TestDeepVerification:
    """Tests for deep verification review."""

    @pytest.mark.asyncio
    async def test_perform_deep_verification(self, reflection_agent, sample_hypothesis):
        """Test deep verification decomposes assumptions."""
        review = await reflection_agent.perform_deep_verification(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness', 'feasibility']
        )

        assert review is not None
        assert review.review_type == ReviewType.DEEP_VERIFICATION
        assert review.assumption_decomposition is not None
        assert len(review.assumption_decomposition) > 0

    @pytest.mark.asyncio
    async def test_assumption_decomposition_structure(self, reflection_agent, sample_hypothesis):
        """Test assumption decomposition has correct structure."""
        review = await reflection_agent.perform_deep_verification(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness']
        )

        for decomp in review.assumption_decomposition:
            assert isinstance(decomp, AssumptionDecomposition)
            assert decomp.assumption is not None
            assert decomp.validity in ['valid', 'questionable', 'invalid']
            assert decomp.criticality in ['fundamental', 'peripheral']
            assert decomp.evidence is not None

    @pytest.mark.asyncio
    async def test_deep_verification_evaluates_all_assumptions(self, reflection_agent, sample_hypothesis):
        """Test deep verification covers hypothesis assumptions."""
        review = await reflection_agent.perform_deep_verification(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness']
        )

        # Should have at least some assumption analysis
        assert len(review.assumption_decomposition) >= min(len(sample_hypothesis.assumptions), 1)


class TestObservationReview:
    """Tests for observation review."""

    @pytest.mark.asyncio
    async def test_perform_observation_review(self, reflection_agent, sample_hypothesis):
        """Test observation review assesses explanatory power."""
        review = await reflection_agent.perform_observation_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['correctness', 'quality']
        )

        assert review is not None
        assert review.review_type == ReviewType.OBSERVATION
        assert review.narrative_feedback is not None

    @pytest.mark.asyncio
    async def test_observation_review_focus(self, reflection_agent, sample_hypothesis):
        """Test observation review focuses on existing phenomena."""
        review = await reflection_agent.perform_observation_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=reflection_agent.DEFAULT_CRITERIA
        )

        # Should provide assessment of explanatory power
        assert review.scores is not None
        assert review.narrative_feedback is not None


class TestSimulationReview:
    """Tests for simulation review."""

    @pytest.mark.asyncio
    async def test_perform_simulation_review(self, reflection_agent, sample_hypothesis):
        """Test simulation review validates mechanism."""
        review = await reflection_agent.perform_simulation_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['feasibility', 'correctness']
        )

        assert review is not None
        assert review.review_type == ReviewType.SIMULATION
        assert review.simulation_results is not None

    @pytest.mark.asyncio
    async def test_simulation_results_structure(self, reflection_agent, sample_hypothesis):
        """Test simulation results have correct structure."""
        review = await reflection_agent.perform_simulation_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['feasibility']
        )

        sim = review.simulation_results
        assert isinstance(sim, SimulationResults)
        assert len(sim.mechanism_steps) > 0
        assert len(sim.failure_points) >= 0
        assert len(sim.predicted_outcomes) > 0

    @pytest.mark.asyncio
    async def test_simulation_identifies_failure_points(self, reflection_agent, sample_hypothesis):
        """Test simulation review identifies potential failures."""
        review = await reflection_agent.perform_simulation_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['feasibility']
        )

        # Should identify at least some failure points
        assert len(review.simulation_results.failure_points) > 0

        for fp in review.simulation_results.failure_points:
            assert isinstance(fp, FailurePoint)
            assert 0.0 <= fp.probability <= 1.0
            assert fp.step is not None
            assert fp.impact is not None


class TestTournamentReview:
    """Tests for tournament review."""

    @pytest.mark.asyncio
    async def test_perform_tournament_review(self, reflection_agent, sample_hypothesis):
        """Test tournament review with adaptive refinement."""
        review = await reflection_agent.perform_tournament_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['novelty', 'quality'],
            tournament_context="Previous tournaments showed emphasis on novelty"
        )

        assert review is not None
        assert review.review_type == ReviewType.TOURNAMENT

    @pytest.mark.asyncio
    async def test_tournament_review_without_context(self, reflection_agent, sample_hypothesis):
        """Test tournament review works without context."""
        review = await reflection_agent.perform_tournament_review(
            hypothesis=sample_hypothesis,
            evaluation_criteria=['quality'],
            tournament_context=None
        )

        assert review is not None
        assert review.narrative_feedback is not None


class TestReviewHypothesisRouter:
    """Tests for main review_hypothesis method routing."""

    @pytest.mark.asyncio
    async def test_routes_to_initial_review(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to initial review."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        assert review.review_type == ReviewType.INITIAL

    @pytest.mark.asyncio
    async def test_routes_to_full_review(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to full review."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL
        )

        assert review.review_type == ReviewType.FULL

    @pytest.mark.asyncio
    async def test_routes_to_deep_verification(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to deep verification."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.DEEP_VERIFICATION
        )

        assert review.review_type == ReviewType.DEEP_VERIFICATION

    @pytest.mark.asyncio
    async def test_routes_to_observation(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to observation review."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.OBSERVATION
        )

        assert review.review_type == ReviewType.OBSERVATION

    @pytest.mark.asyncio
    async def test_routes_to_simulation(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to simulation review."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.SIMULATION
        )

        assert review.review_type == ReviewType.SIMULATION

    @pytest.mark.asyncio
    async def test_routes_to_tournament(self, reflection_agent, sample_hypothesis):
        """Test review_hypothesis routes to tournament review."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.TOURNAMENT
        )

        assert review.review_type == ReviewType.TOURNAMENT

    @pytest.mark.asyncio
    async def test_uses_default_criteria_when_none(self, reflection_agent, sample_hypothesis):
        """Test review uses default criteria when none provided."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL,
            evaluation_criteria=None
        )

        # Should complete without error using defaults
        assert review is not None

    @pytest.mark.asyncio
    async def test_increments_review_count(self, reflection_agent, sample_hypothesis):
        """Test review count is incremented."""
        initial_count = reflection_agent._review_count

        await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        assert reflection_agent._review_count == initial_count + 1

    @pytest.mark.asyncio
    async def test_increments_review_type_count(self, reflection_agent, sample_hypothesis):
        """Test review type counter is incremented."""
        initial_count = reflection_agent._review_type_counts[ReviewType.FULL]

        await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL
        )

        assert reflection_agent._review_type_counts[ReviewType.FULL] == initial_count + 1


class TestReviewScores:
    """Tests for review scoring."""

    @pytest.mark.asyncio
    async def test_all_scores_in_valid_range(self, reflection_agent, sample_hypothesis):
        """Test all review scores are between 0 and 1."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        assert 0.0 <= review.scores.correctness <= 1.0
        assert 0.0 <= review.scores.quality <= 1.0
        assert 0.0 <= review.scores.novelty <= 1.0
        assert 0.0 <= review.scores.safety <= 1.0
        assert 0.0 <= review.scores.feasibility <= 1.0

    @pytest.mark.asyncio
    async def test_scores_reflect_evaluation_criteria(self, reflection_agent, sample_hypothesis):
        """Test scores are generated for requested criteria."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL,
            evaluation_criteria=['correctness', 'novelty']
        )

        # Should have scores object with all fields
        assert review.scores is not None
        assert hasattr(review.scores, 'correctness')
        assert hasattr(review.scores, 'novelty')


class TestReviewStorage:
    """Tests for review storage in context memory."""

    @pytest.mark.asyncio
    async def test_stores_review_in_memory(self, reflection_agent, sample_hypothesis, mock_context_memory):
        """Test review is stored in context memory."""
        await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Should have called set with 'reviews' key
        calls = [call for call in mock_context_memory.set.call_args_list if call[0][0] == 'reviews']
        assert len(calls) > 0

    @pytest.mark.asyncio
    async def test_updates_review_statistics(self, reflection_agent, sample_hypothesis, mock_context_memory):
        """Test review statistics are updated."""
        await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Should have called set with 'review_statistics' key
        calls = [call for call in mock_context_memory.set.call_args_list if call[0][0] == 'review_statistics']
        assert len(calls) > 0

    @pytest.mark.asyncio
    async def test_serializes_review_properly(self, reflection_agent, sample_hypothesis, mock_context_memory):
        """Test review is serialized correctly for storage."""
        await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Get the stored data
        review_calls = [call for call in mock_context_memory.set.call_args_list if call[0][0] == 'reviews']
        stored_reviews = review_calls[0][0][1]

        # Should be a list with at least one review
        assert isinstance(stored_reviews, list)
        assert len(stored_reviews) > 0

        # Check structure of stored review
        stored_review = stored_reviews[0]
        assert 'id' in stored_review
        assert 'hypothesis_id' in stored_review
        assert 'review_type' in stored_review
        assert 'scores' in stored_review


class TestErrorHandling:
    """Tests for error handling."""

    @pytest.mark.asyncio
    async def test_invalid_review_type_raises_error(self, reflection_agent, sample_hypothesis):
        """Test invalid review type raises ValueError."""
        # Create an invalid review type (not in enum)
        with pytest.raises(ValueError, match="Invalid review type"):
            await reflection_agent.review_hypothesis(
                hypothesis=sample_hypothesis,
                review_type="invalid_type"  # type: ignore
            )
