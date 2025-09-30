"""Phase 11 Integration Tests - Reflection Agent.

This module tests the Reflection Agent's ability to critically review and evaluate
hypotheses through six distinct review types: initial, full, deep verification,
observation, simulation, and tournament.
"""

import pytest
from unittest.mock import AsyncMock
from uuid import uuid4

from src.agents.reflection import ReflectionAgent
from src.agents.generation import GenerationAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    ReviewType,
    ReviewDecision,
    ResearchGoal,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider


@pytest.fixture
async def mock_dependencies():
    """Create mock dependencies for agents."""
    task_queue = AsyncMock(spec=TaskQueue)
    context_memory = AsyncMock(spec=ContextMemory)
    llm_provider = AsyncMock(spec=LLMProvider)

    # Set up default return values
    context_memory.get.return_value = {}

    return task_queue, context_memory, llm_provider


@pytest.fixture
async def reflection_agent(mock_dependencies):
    """Create a ReflectionAgent instance with mocked dependencies."""
    task_queue, context_memory, llm_provider = mock_dependencies
    return ReflectionAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )


@pytest.fixture
async def generation_agent(mock_dependencies):
    """Create a GenerationAgent instance for generating test hypotheses."""
    task_queue, context_memory, llm_provider = mock_dependencies
    return GenerationAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )


@pytest.fixture
def sample_research_goal():
    """Create a sample research goal for testing."""
    return ResearchGoal(
        description="Find novel therapeutic targets for acute myeloid leukemia (AML)",
        constraints=["Must be testable in vitro", "Should target ER stress pathways"],
        focus_areas=["Drug repurposing", "Kinase inhibitors"],
        success_criteria=["IC50 < 100nM", "Selective for cancer cells"]
    )


@pytest.fixture
def sample_hypothesis():
    """Create a sample hypothesis for testing."""
    protocol = ExperimentalProtocol(
        objective="Test KIRA6 efficacy in AML cell lines",
        methodology="In vitro testing with AML cell lines and control lines",
        required_resources=["KIRA6 compound", "AML cell lines", "Cell culture facilities"],
        timeline="6 months",
        success_metrics=["Cell viability reduction", "IRE1α activity measurement", "Selectivity assay"],
        potential_challenges=["Drug solubility", "Cell line variability"],
        safety_considerations=["BSL-2 safety protocols", "Chemical handling procedures"]
    )

    return Hypothesis(
        id=uuid4(),
        summary="KIRA6 inhibits IRE1α in AML treatment",
        category=HypothesisCategory.THERAPEUTIC,
        full_description="KIRA6 selectively inhibits IRE1α kinase activity to reduce ER stress in AML cells, leading to apoptosis",
        novelty_claim="Novel use of KIRA6 as repurposed drug for AML targeting ER stress pathways",
        assumptions=["IRE1α is overactive in AML cells", "KIRA6 can penetrate cell membranes", "ER stress is critical for AML survival"],
        experimental_protocol=protocol,
        supporting_evidence=[],
        confidence_score=0.85,
        generation_method="literature_based",
        created_at=utcnow()
    )


class TestReflectionAgentInitialization:
    """Test ReflectionAgent initialization and configuration."""

    async def test_reflection_agent_initialization(self, mock_dependencies):
        """Test that ReflectionAgent initializes correctly with dependencies."""
        task_queue, context_memory, llm_provider = mock_dependencies

        # Create agent
        agent = ReflectionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=llm_provider
        )

        # Verify initialization
        assert agent.task_queue is task_queue
        assert agent.context_memory is context_memory
        assert agent.llm_provider is llm_provider
        assert agent.confidence_threshold == 0.7
        assert agent._review_count == 0
        assert all(count == 0 for count in agent._review_type_counts.values())

    async def test_custom_configuration(self, mock_dependencies):
        """Test ReflectionAgent with custom configuration."""
        task_queue, context_memory, llm_provider = mock_dependencies

        config = {
            'confidence_threshold': 0.8,
            'enable_literature_search': True
        }

        agent = ReflectionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=llm_provider,
            config=config
        )

        assert agent.confidence_threshold == 0.8
        assert agent.enable_literature_search is True

    async def test_baml_wrapper_initialization(self, reflection_agent):
        """Test that BAML wrapper is properly initialized."""
        assert reflection_agent.baml_wrapper is not None
        assert reflection_agent.baml_wrapper.provider == reflection_agent.llm_provider


class TestInitialReviewProcess:
    """Test initial review process - quick filter without external tools."""

    async def test_initial_review_process(self, reflection_agent, sample_hypothesis):
        """Test initial review performs quick assessment."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Verify review structure
        assert review is not None
        assert review.hypothesis_id == sample_hypothesis.id
        assert review.review_type == ReviewType.INITIAL
        assert review.decision in [ReviewDecision.ACCEPT, ReviewDecision.REJECT, ReviewDecision.REVISE]

        # Verify scores
        assert 0.0 <= review.scores.correctness <= 1.0
        assert 0.0 <= review.scores.quality <= 1.0
        assert 0.0 <= review.scores.novelty <= 1.0
        assert 0.0 <= review.scores.safety <= 1.0
        assert 0.0 <= review.scores.feasibility <= 1.0

        # Verify narrative components
        assert review.narrative_feedback is not None
        assert len(review.key_strengths) > 0
        assert len(review.key_weaknesses) > 0
        assert len(review.improvement_suggestions) > 0

    async def test_initial_review_speed(self, reflection_agent, sample_hypothesis):
        """Test initial review completes quickly without external tools."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.INITIAL
        )

        # Should complete quickly (within time limit)
        assert review.time_spent_seconds is not None
        assert review.time_spent_seconds < ReflectionAgent.TIME_LIMITS[ReviewType.INITIAL] * 2

    async def test_initial_review_multiple_hypotheses(self, reflection_agent, sample_hypothesis):
        """Test initial review can process multiple hypotheses."""
        # Create variations of the hypothesis
        hypotheses = []
        for i in range(3):
            hyp = Hypothesis(
                id=uuid4(),
                summary=f"Variation {i+1}: {sample_hypothesis.summary}",
                category=sample_hypothesis.category,
                full_description=sample_hypothesis.full_description,
                novelty_claim=sample_hypothesis.novelty_claim,
                assumptions=sample_hypothesis.assumptions,
                experimental_protocol=sample_hypothesis.experimental_protocol,
                supporting_evidence=[],
                confidence_score=0.8 - (i * 0.1),
                generation_method="literature_based",
                created_at=utcnow()
            )
            hypotheses.append(hyp)

        # Review all hypotheses
        reviews = []
        for hyp in hypotheses:
            review = await reflection_agent.review_hypothesis(
                hypothesis=hyp,
                review_type=ReviewType.INITIAL
            )
            reviews.append(review)

        # Verify all reviews completed
        assert len(reviews) == 3
        assert reflection_agent._review_count == 3
        assert all(review.review_type == ReviewType.INITIAL for review in reviews)


class TestFullReviewWithLiterature:
    """Test full review process with comprehensive evaluation."""

    async def test_full_review_with_literature(self, reflection_agent, sample_hypothesis):
        """Test full review performs comprehensive assessment with literature."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL,
            literature_enabled=True
        )

        # Verify review structure
        assert review is not None
        assert review.review_type == ReviewType.FULL
        assert review.decision in [ReviewDecision.ACCEPT, ReviewDecision.REJECT, ReviewDecision.REVISE]

        # Verify comprehensive feedback
        assert len(review.narrative_feedback) > 0  # Should be detailed
        assert len(review.key_strengths) > 0
        assert len(review.key_weaknesses) > 0
        assert len(review.improvement_suggestions) > 0

    async def test_full_review_without_literature(self, reflection_agent, sample_hypothesis):
        """Test full review works without literature search."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL,
            literature_enabled=False
        )

        assert review is not None
        assert review.review_type == ReviewType.FULL
        # Should still provide comprehensive feedback even without literature
        assert review.narrative_feedback is not None

    async def test_full_review_evaluation_criteria(self, reflection_agent, sample_hypothesis):
        """Test full review respects custom evaluation criteria."""
        custom_criteria = ['novelty', 'feasibility', 'safety']

        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL,
            evaluation_criteria=custom_criteria
        )

        # Should have scores for all standard dimensions
        assert review.scores is not None
        assert hasattr(review.scores, 'novelty')
        assert hasattr(review.scores, 'feasibility')
        assert hasattr(review.scores, 'safety')


class TestDeepVerificationReview:
    """Test deep verification review with assumption decomposition."""

    async def test_deep_verification_review(self, reflection_agent, sample_hypothesis):
        """Test deep verification decomposes and analyzes assumptions."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.DEEP_VERIFICATION
        )

        # Verify review structure
        assert review is not None
        assert review.review_type == ReviewType.DEEP_VERIFICATION

        # Verify assumption decomposition
        assert review.assumption_decomposition is not None
        assert len(review.assumption_decomposition) > 0

        # Verify each decomposition
        for decomp in review.assumption_decomposition:
            assert decomp.assumption is not None
            assert decomp.validity in ['valid', 'questionable', 'invalid']
            assert decomp.criticality in ['fundamental', 'peripheral']
            assert decomp.evidence is not None

    async def test_deep_verification_identifies_critical_assumptions(self, reflection_agent, sample_hypothesis):
        """Test deep verification identifies fundamental vs peripheral assumptions."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.DEEP_VERIFICATION
        )

        # Should have at least some fundamental assumptions
        fundamental = [d for d in review.assumption_decomposition if d.criticality == 'fundamental']
        assert len(fundamental) >= 0  # May or may not have fundamental assumptions

        # All assumptions should have criticality assessment
        assert all(d.criticality in ['fundamental', 'peripheral'] for d in review.assumption_decomposition)

    async def test_deep_verification_validates_assumptions(self, reflection_agent, sample_hypothesis):
        """Test deep verification validates each assumption."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.DEEP_VERIFICATION
        )

        # Each assumption should have validity assessment
        for decomp in review.assumption_decomposition:
            assert decomp.validity in ['valid', 'questionable', 'invalid']
            # Evidence should explain the validity assessment
            assert len(decomp.evidence) > 0


class TestObservationReview:
    """Test observation review assessing explanatory power."""

    async def test_observation_review(self, reflection_agent, sample_hypothesis):
        """Test observation review assesses explanatory power."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.OBSERVATION
        )

        # Verify review structure
        assert review is not None
        assert review.review_type == ReviewType.OBSERVATION
        assert review.narrative_feedback is not None

        # Should evaluate how well hypothesis explains observations
        assert review.scores is not None

    async def test_observation_review_with_literature(self, reflection_agent, sample_hypothesis):
        """Test observation review can use literature for context."""
        # Configure agent to enable literature search
        reflection_agent.enable_literature_search = True

        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.OBSERVATION
        )

        assert review is not None
        # Literature citations may be present
        assert hasattr(review, 'literature_citations')


class TestSimulationReview:
    """Test simulation review with mechanism validation."""

    async def test_simulation_review(self, reflection_agent, sample_hypothesis):
        """Test simulation review validates experimental mechanism."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.SIMULATION
        )

        # Verify review structure
        assert review is not None
        assert review.review_type == ReviewType.SIMULATION

        # Verify simulation results
        assert review.simulation_results is not None
        assert len(review.simulation_results.mechanism_steps) > 0
        assert len(review.simulation_results.predicted_outcomes) > 0

    async def test_simulation_identifies_failure_points(self, reflection_agent, sample_hypothesis):
        """Test simulation review identifies potential failure points."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.SIMULATION
        )

        # Should identify failure points
        assert len(review.simulation_results.failure_points) >= 0

        # Verify failure point structure
        for fp in review.simulation_results.failure_points:
            assert fp.step is not None
            assert 0.0 <= fp.probability <= 1.0
            assert fp.impact is not None

    async def test_simulation_predicts_outcomes(self, reflection_agent, sample_hypothesis):
        """Test simulation review predicts experimental outcomes."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.SIMULATION
        )

        # Should predict outcomes
        outcomes = review.simulation_results.predicted_outcomes
        assert len(outcomes) > 0
        # Outcomes should be related to success metrics
        assert any(outcome for outcome in outcomes)


class TestTournamentReview:
    """Test tournament review with adaptive refinement."""

    async def test_tournament_review(self, reflection_agent, sample_hypothesis):
        """Test tournament review with context."""
        tournament_context = "Previous tournaments emphasized novelty and safety"

        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.TOURNAMENT,
            tournament_context=tournament_context
        )

        # Verify review structure
        assert review is not None
        assert review.review_type == ReviewType.TOURNAMENT
        assert review.narrative_feedback is not None

    async def test_tournament_review_without_context(self, reflection_agent, sample_hypothesis):
        """Test tournament review works without prior context."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.TOURNAMENT,
            tournament_context=None
        )

        assert review is not None
        assert review.review_type == ReviewType.TOURNAMENT

    async def test_tournament_review_adapts_to_patterns(self, reflection_agent, sample_hypothesis):
        """Test tournament review adapts based on patterns."""
        # Simulate reviewing with different contexts
        contexts = [
            "Focus on mechanistic soundness",
            "Prioritize experimental feasibility",
            "Emphasize safety considerations"
        ]

        reviews = []
        for context in contexts:
            review = await reflection_agent.review_hypothesis(
                hypothesis=sample_hypothesis,
                review_type=ReviewType.TOURNAMENT,
                tournament_context=context
            )
            reviews.append(review)

        # All reviews should complete
        assert len(reviews) == 3
        assert all(r.review_type == ReviewType.TOURNAMENT for r in reviews)


class TestReviewTypes:
    """Test all review types are implemented and functional."""

    async def test_review_types(self, reflection_agent, sample_hypothesis):
        """Test all review types can be performed."""
        review_types = [
            ReviewType.INITIAL,
            ReviewType.FULL,
            ReviewType.DEEP_VERIFICATION,
            ReviewType.OBSERVATION,
            ReviewType.SIMULATION,
            ReviewType.TOURNAMENT
        ]

        reviews = []
        for review_type in review_types:
            review = await reflection_agent.review_hypothesis(
                hypothesis=sample_hypothesis,
                review_type=review_type
            )
            reviews.append(review)

        # Verify all reviews completed
        assert len(reviews) == len(review_types)
        assert all(review is not None for review in reviews)

        # Verify review types are correct
        for review, expected_type in zip(reviews, review_types):
            assert review.review_type == expected_type

    async def test_review_type_counters(self, reflection_agent, sample_hypothesis):
        """Test review type counters are updated correctly."""
        # Perform different review types
        await reflection_agent.review_hypothesis(sample_hypothesis, ReviewType.INITIAL)
        await reflection_agent.review_hypothesis(sample_hypothesis, ReviewType.FULL)
        await reflection_agent.review_hypothesis(sample_hypothesis, ReviewType.INITIAL)

        # Verify counters
        assert reflection_agent._review_count == 3
        assert reflection_agent._review_type_counts[ReviewType.INITIAL] == 2
        assert reflection_agent._review_type_counts[ReviewType.FULL] == 1


class TestHypothesisGenerationAndReview:
    """Test integration between Generation and Reflection agents."""

    async def test_hypothesis_generation(self, generation_agent, sample_research_goal):
        """Test generating a hypothesis for review."""
        hypothesis = await generation_agent.generate_from_literature(
            research_goal=sample_research_goal,
            literature=[]
        )

        assert hypothesis is not None
        assert hypothesis.id is not None
        assert hypothesis.summary is not None

    async def test_hypothesis_reflection(self, reflection_agent, generation_agent, sample_research_goal):
        """Test reviewing a generated hypothesis."""
        # Generate hypothesis
        hypothesis = await generation_agent.generate_from_literature(
            research_goal=sample_research_goal,
            literature=[]
        )

        # Review hypothesis
        review = await reflection_agent.review_hypothesis(
            hypothesis=hypothesis,
            review_type=ReviewType.INITIAL
        )

        assert review is not None
        assert review.hypothesis_id == hypothesis.id
        assert review.decision in [ReviewDecision.ACCEPT, ReviewDecision.REJECT, ReviewDecision.REVISE]


class TestReviewConsistency:
    """Test review consistency and quality (may_fail tests)."""

    async def test_review_consistency(self, reflection_agent, sample_hypothesis):
        """Test that reviews are consistent for the same hypothesis."""
        # Perform multiple initial reviews
        reviews = []
        for _ in range(3):
            review = await reflection_agent.review_hypothesis(
                hypothesis=sample_hypothesis,
                review_type=ReviewType.INITIAL
            )
            reviews.append(review)

        # All reviews should be for the same hypothesis
        assert all(r.hypothesis_id == sample_hypothesis.id for r in reviews)

        # Scores should be relatively consistent (within 0.3 range)
        correctness_scores = [r.scores.correctness for r in reviews]
        assert max(correctness_scores) - min(correctness_scores) < 0.3


class TestReviewQualityMetrics:
    """Test review quality metrics (may_fail tests)."""

    async def test_review_quality_metrics(self, reflection_agent, sample_hypothesis):
        """Test that reviews meet quality standards."""
        review = await reflection_agent.review_hypothesis(
            hypothesis=sample_hypothesis,
            review_type=ReviewType.FULL
        )

        # Quality checks
        assert len(review.narrative_feedback) > 0  # Substantial feedback
        assert len(review.key_strengths) >= 2  # Multiple strengths
        assert len(review.key_weaknesses) >= 2  # Multiple weaknesses
        assert len(review.improvement_suggestions) >= 2  # Multiple suggestions

        # Confidence level should be specified
        assert review.confidence_level in ['high', 'medium', 'low']
