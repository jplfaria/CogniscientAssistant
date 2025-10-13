"""Unit tests for EvolutionAgent."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4

from src.agents.evolution import EvolutionAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    ExperimentalProtocol,
    Citation,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider


@pytest.fixture
def mock_llm_provider():
    """Create mock LLM provider."""
    return MagicMock(spec=LLMProvider)


@pytest.fixture
def mock_task_queue():
    """Create mock task queue."""
    return MagicMock(spec=TaskQueue)


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = MagicMock(spec=ContextMemory)
    memory.get = AsyncMock(return_value=[])
    memory.set = AsyncMock()
    return memory


@pytest.fixture
def evolution_agent(mock_task_queue, mock_context_memory, mock_llm_provider):
    """Create EvolutionAgent for testing."""
    return EvolutionAgent(
        task_queue=mock_task_queue,
        context_memory=mock_context_memory,
        llm_provider=mock_llm_provider
    )


@pytest.fixture
def sample_hypothesis():
    """Create sample hypothesis for testing."""
    return Hypothesis(
        id=uuid4(),
        summary="Test hypothesis about drug resistance",
        category=HypothesisCategory.THERAPEUTIC,
        full_description="This hypothesis explores mechanisms of drug resistance in cancer cells.",
        novelty_claim="Novel approach to targeting resistance mechanisms",
        assumptions=[
            "Resistance is mediated by specific pathways",
            "Pathway inhibition is feasible",
            "Combination therapy improves outcomes"
        ],
        experimental_protocol=ExperimentalProtocol(
            objective="Test resistance mechanisms",
            methodology="In vitro cell studies followed by animal models",
            required_resources=["Cell lines", "Drug compounds", "Laboratory equipment"],
            timeline="18 months",
            success_metrics=["50% reduction in resistance", "p < 0.05 significance"],
            potential_challenges=["High costs", "Complex protocols"],
            safety_considerations=["Biosafety level 2", "Animal welfare protocols"]
        ),
        supporting_evidence=[
            Citation(
                authors=["Smith, J.", "Doe, J."],
                title="Mechanisms of drug resistance",
                journal="Nature Medicine",
                year=2024,
                doi="10.1234/test.2024.001"
            )
        ],
        confidence_score=0.75,
        generation_method="literature_based",
        reasoning="Based on recent findings in resistance research",
        created_at=utcnow()
    )


@pytest.fixture
def sample_hypothesis_2():
    """Create second sample hypothesis for combination testing."""
    return Hypothesis(
        id=uuid4(),
        summary="Complementary approach using immunotherapy",
        category=HypothesisCategory.THERAPEUTIC,
        full_description="This hypothesis explores immunotherapy to overcome resistance.",
        novelty_claim="Novel combination of targeted and immune therapy",
        assumptions=[
            "Immune system can target resistant cells",
            "Combination is safe",
            "Synergistic effects exist"
        ],
        experimental_protocol=ExperimentalProtocol(
            objective="Test immunotherapy combination",
            methodology="Preclinical immunotherapy studies",
            required_resources=["Immune cells", "Drug compounds", "Flow cytometry"],
            timeline="24 months",
            success_metrics=["Immune activation", "Tumor regression"],
            potential_challenges=["Immune complications", "Patient variability"],
            safety_considerations=["Immune monitoring", "Dose escalation"]
        ),
        supporting_evidence=[
            Citation(
                authors=["Jones, A.", "Lee, B."],
                title="Immunotherapy combinations",
                journal="Science",
                year=2024,
                doi="10.1234/test.2024.002"
            )
        ],
        confidence_score=0.80,
        generation_method="debate",
        reasoning="Based on immunotherapy success in similar contexts",
        created_at=utcnow()
    )


class TestEvolutionAgentInitialization:
    """Test EvolutionAgent initialization."""

    def test_initialization_with_defaults(
        self,
        mock_task_queue,
        mock_context_memory,
        mock_llm_provider
    ):
        """Test agent initializes with default configuration."""
        agent = EvolutionAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider
        )

        assert agent.task_queue == mock_task_queue
        assert agent.context_memory == mock_context_memory
        assert agent.llm_provider == mock_llm_provider
        assert agent.elo_threshold == 1200.0
        assert agent._evolution_count == 0
        assert len(agent._strategy_success_rates) == 4

    def test_initialization_with_custom_config(
        self,
        mock_task_queue,
        mock_context_memory,
        mock_llm_provider
    ):
        """Test agent initializes with custom configuration."""
        config = {
            'elo_threshold': 1400.0,
            'max_retries': 5
        }

        agent = EvolutionAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider,
            config=config
        )

        assert agent.elo_threshold == 1400.0
        assert agent.max_retries == 5


class TestEnhanceHypothesis:
    """Test hypothesis enhancement."""

    @pytest.mark.asyncio
    async def test_enhance_hypothesis_basic(
        self,
        evolution_agent,
        sample_hypothesis,
        mock_baml_wrapper
    ):
        """Test basic hypothesis enhancement."""
        # Setup mock BAML wrapper
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock enhanced hypothesis
        enhanced_baml = MagicMock()
        enhanced_baml.summary = "Enhanced hypothesis about drug resistance"
        enhanced_baml.category = "therapeutic"
        enhanced_baml.full_description = "Enhanced description with more detail"
        enhanced_baml.novelty_claim = "Enhanced novelty claim"
        enhanced_baml.assumptions = ["Enhanced assumption 1", "Enhanced assumption 2"]
        enhanced_baml.confidence_score = 0.85
        enhanced_baml.reasoning = "Enhanced reasoning"

        # Mock experimental protocol
        enhanced_baml.experimental_protocol = MagicMock()
        enhanced_baml.experimental_protocol.objective = "Enhanced objective"
        enhanced_baml.experimental_protocol.methodology = "Enhanced methodology"
        enhanced_baml.experimental_protocol.required_resources = ["Resource 1"]
        enhanced_baml.experimental_protocol.timeline = "12 months"
        enhanced_baml.experimental_protocol.success_metrics = ["Metric 1"]
        enhanced_baml.experimental_protocol.potential_challenges = ["Challenge 1"]
        enhanced_baml.experimental_protocol.safety_considerations = ["Safety 1"]

        # Mock supporting evidence
        enhanced_baml.supporting_evidence = []

        mock_baml_wrapper.evolve_hypothesis.return_value = enhanced_baml

        # Execute enhancement
        research_goal = "Find novel drug resistance mechanisms"
        feedback = ["Add more evidence", "Clarify methodology"]

        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal,
            feedback=feedback
        )

        # Verify BAML call
        mock_baml_wrapper.evolve_hypothesis.assert_called_once()
        call_kwargs = mock_baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert call_kwargs['evolution_strategy'] == 'refine'
        assert call_kwargs['research_goal'] == research_goal
        assert call_kwargs['feedback'] == feedback

        # Verify enhanced hypothesis
        assert enhanced.summary == "Enhanced hypothesis about drug resistance"
        assert enhanced.category == HypothesisCategory.THERAPEUTIC
        assert enhanced.generation_method == "evolution_enhancement"
        assert enhanced.confidence_score == 0.85

        # Verify storage
        evolution_agent.context_memory.set.assert_called()

    @pytest.mark.asyncio
    async def test_enhance_with_meta_review_feedback(
        self,
        evolution_agent,
        sample_hypothesis,
        mock_baml_wrapper
    ):
        """Test enhancement with meta-review feedback."""
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock enhanced hypothesis
        enhanced_baml = MagicMock()
        enhanced_baml.summary = "Enhanced with meta-review"
        enhanced_baml.category = "therapeutic"
        enhanced_baml.full_description = "Description"
        enhanced_baml.novelty_claim = "Novel"
        enhanced_baml.assumptions = ["Assumption"]
        enhanced_baml.confidence_score = 0.8
        enhanced_baml.reasoning = "Reasoning"
        enhanced_baml.experimental_protocol = MagicMock()
        enhanced_baml.experimental_protocol.objective = "Objective"
        enhanced_baml.experimental_protocol.methodology = "Methodology"
        enhanced_baml.experimental_protocol.required_resources = ["Resource"]
        enhanced_baml.experimental_protocol.timeline = "12 months"
        enhanced_baml.experimental_protocol.success_metrics = ["Metric"]
        enhanced_baml.experimental_protocol.potential_challenges = ["Challenge"]
        enhanced_baml.experimental_protocol.safety_considerations = ["Safety"]
        enhanced_baml.supporting_evidence = []

        mock_baml_wrapper.evolve_hypothesis.return_value = enhanced_baml

        # Add meta-review feedback
        meta_feedback = {
            'improvement_suggestions': [
                "Consider pathway interactions",
                "Add biomarker validation"
            ]
        }

        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal="Research goal",
            meta_review_feedback=meta_feedback
        )

        # Verify feedback was merged
        call_kwargs = mock_baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert len(call_kwargs['feedback']) == 2
        assert "Consider pathway interactions" in call_kwargs['feedback']


class TestCombineHypotheses:
    """Test hypothesis combination."""

    @pytest.mark.asyncio
    async def test_combine_two_hypotheses(
        self,
        evolution_agent,
        sample_hypothesis,
        sample_hypothesis_2,
        mock_baml_wrapper
    ):
        """Test combining two hypotheses."""
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock combined hypothesis
        combined_baml = MagicMock()
        combined_baml.summary = "Combined therapy approach"
        combined_baml.category = "therapeutic"
        combined_baml.full_description = "Combined description"
        combined_baml.novelty_claim = "Synergistic combination"
        combined_baml.assumptions = ["Combined assumption"]
        combined_baml.confidence_score = 0.82
        combined_baml.reasoning = "Combined reasoning"
        combined_baml.experimental_protocol = MagicMock()
        combined_baml.experimental_protocol.objective = "Combined objective"
        combined_baml.experimental_protocol.methodology = "Combined methodology"
        combined_baml.experimental_protocol.required_resources = ["Resource"]
        combined_baml.experimental_protocol.timeline = "20 months"
        combined_baml.experimental_protocol.success_metrics = ["Metric"]
        combined_baml.experimental_protocol.potential_challenges = ["Challenge"]
        combined_baml.experimental_protocol.safety_considerations = ["Safety"]
        combined_baml.supporting_evidence = []

        mock_baml_wrapper.crossover_hypotheses.return_value = combined_baml

        # Execute combination
        research_goal = "Overcome drug resistance"

        combined = await evolution_agent.combine_hypotheses(
            hypothesis1=sample_hypothesis,
            hypothesis2=sample_hypothesis_2,
            research_goal=research_goal
        )

        # Verify BAML call
        mock_baml_wrapper.crossover_hypotheses.assert_called_once()
        call_kwargs = mock_baml_wrapper.crossover_hypotheses.call_args.kwargs
        assert call_kwargs['research_goal'] == research_goal

        # Verify combined hypothesis
        assert combined.summary == "Combined therapy approach"
        assert combined.generation_method == "evolution_combination"

        # Verify storage with lineage
        evolution_agent.context_memory.set.assert_called()


class TestSimplifyHypothesis:
    """Test hypothesis simplification."""

    @pytest.mark.asyncio
    async def test_simplify_hypothesis(
        self,
        evolution_agent,
        sample_hypothesis,
        mock_baml_wrapper
    ):
        """Test simplifying a complex hypothesis."""
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock simplified hypothesis
        simplified_baml = MagicMock()
        simplified_baml.summary = "Simplified resistance hypothesis"
        simplified_baml.category = "therapeutic"
        simplified_baml.full_description = "Streamlined description"
        simplified_baml.novelty_claim = "Core novelty maintained"
        simplified_baml.assumptions = ["Key assumption only"]
        simplified_baml.confidence_score = 0.75
        simplified_baml.reasoning = "Simplified reasoning"
        simplified_baml.experimental_protocol = MagicMock()
        simplified_baml.experimental_protocol.objective = "Simplified objective"
        simplified_baml.experimental_protocol.methodology = "Streamlined methodology"
        simplified_baml.experimental_protocol.required_resources = ["Essential resource"]
        simplified_baml.experimental_protocol.timeline = "12 months"
        simplified_baml.experimental_protocol.success_metrics = ["Key metric"]
        simplified_baml.experimental_protocol.potential_challenges = ["Main challenge"]
        simplified_baml.experimental_protocol.safety_considerations = ["Core safety"]
        simplified_baml.supporting_evidence = []

        mock_baml_wrapper.evolve_hypothesis.return_value = simplified_baml

        # Execute simplification
        research_goal = "Research goal"

        simplified = await evolution_agent.simplify_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal
        )

        # Verify BAML call
        mock_baml_wrapper.evolve_hypothesis.assert_called_once()
        call_kwargs = mock_baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert call_kwargs['evolution_strategy'] == 'simplify'

        # Verify simplified hypothesis
        assert simplified.summary == "Simplified resistance hypothesis"
        assert simplified.generation_method == "evolution_simplification"


class TestMutateHypothesis:
    """Test hypothesis mutation (out-of-box thinking)."""

    @pytest.mark.asyncio
    async def test_mutate_hypothesis(
        self,
        evolution_agent,
        sample_hypothesis,
        mock_baml_wrapper
    ):
        """Test mutating hypothesis with radical transformation."""
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock mutated hypothesis
        mutated_baml = MagicMock()
        mutated_baml.summary = "Radically different approach"
        mutated_baml.category = "methodology"
        mutated_baml.full_description = "Paradigm-shifting description"
        mutated_baml.novelty_claim = "Revolutionary approach"
        mutated_baml.assumptions = ["New paradigm assumption"]
        mutated_baml.confidence_score = 0.65
        mutated_baml.reasoning = "Cross-domain inspiration"
        mutated_baml.experimental_protocol = MagicMock()
        mutated_baml.experimental_protocol.objective = "Novel objective"
        mutated_baml.experimental_protocol.methodology = "Unconventional methodology"
        mutated_baml.experimental_protocol.required_resources = ["New resource"]
        mutated_baml.experimental_protocol.timeline = "18 months"
        mutated_baml.experimental_protocol.success_metrics = ["Novel metric"]
        mutated_baml.experimental_protocol.potential_challenges = ["Unknown challenge"]
        mutated_baml.experimental_protocol.safety_considerations = ["New safety"]
        mutated_baml.supporting_evidence = []

        mock_baml_wrapper.mutate_hypothesis.return_value = mutated_baml

        # Execute mutation
        research_goal = "Research goal"
        meta_feedback = {
            'emerging_themes': ['AI applications', 'nanotechnology']
        }

        mutated = await evolution_agent.mutate_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal,
            meta_review_feedback=meta_feedback
        )

        # Verify BAML call
        mock_baml_wrapper.mutate_hypothesis.assert_called_once()
        call_kwargs = mock_baml_wrapper.mutate_hypothesis.call_args.kwargs
        assert call_kwargs['research_goal'] == research_goal
        assert 'AI applications' in call_kwargs['mutation_guidance']

        # Verify mutated hypothesis
        assert mutated.summary == "Radically different approach"
        assert mutated.generation_method == "evolution_out_of_box"
        assert mutated.category == HypothesisCategory.METHODOLOGY


class TestStrategySelection:
    """Test evolution strategy selection."""

    def test_select_enhancement_for_high_elo(self, evolution_agent, sample_hypothesis):
        """Test enhancement selected for high Elo hypotheses."""
        strategy = evolution_agent.select_evolution_strategy(
            hypothesis=sample_hypothesis,
            elo_rating=1500.0
        )
        assert strategy == 'enhancement'

    def test_select_simplification_for_complex(self, evolution_agent):
        """Test simplification selected for complex hypotheses."""
        # Create complex hypothesis with many resources
        complex_hyp = Hypothesis(
            id=uuid4(),
            summary="Complex hypothesis",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="Description",
            novelty_claim="Novel",
            assumptions=["Assumption"],
            experimental_protocol=ExperimentalProtocol(
                objective="Objective",
                methodology="Methodology",
                required_resources=[f"Resource {i}" for i in range(15)],
                timeline="24 months",
                success_metrics=["Metric"],
                potential_challenges=["Challenge"],
                safety_considerations=["Safety"]
            ),
            supporting_evidence=[],
            confidence_score=0.7,
            generation_method="test",
            created_at=utcnow()
        )

        strategy = evolution_agent.select_evolution_strategy(
            hypothesis=complex_hyp,
            elo_rating=1300.0
        )
        assert strategy == 'simplification'

    def test_select_combination_for_close_matches(
        self,
        evolution_agent,
        sample_hypothesis
    ):
        """Test combination selected when close matches exist."""
        tournament_history = {
            'close_matches': [{'h1': 'id1', 'h2': 'id2', 'margin': 0.05}]
        }

        strategy = evolution_agent.select_evolution_strategy(
            hypothesis=sample_hypothesis,
            elo_rating=1250.0,
            tournament_history=tournament_history
        )
        assert strategy == 'combination'


class TestEvolveHypothesis:
    """Test main evolve_hypothesis interface."""

    @pytest.mark.asyncio
    async def test_evolve_routes_to_enhancement(
        self,
        evolution_agent,
        sample_hypothesis,
        mock_baml_wrapper
    ):
        """Test evolve_hypothesis routes to enhancement strategy."""
        evolution_agent.baml_wrapper = mock_baml_wrapper

        # Create mock result
        enhanced_baml = MagicMock()
        enhanced_baml.summary = "Enhanced"
        enhanced_baml.category = "therapeutic"
        enhanced_baml.full_description = "Description"
        enhanced_baml.novelty_claim = "Novel"
        enhanced_baml.assumptions = ["Assumption"]
        enhanced_baml.confidence_score = 0.8
        enhanced_baml.reasoning = "Reasoning"
        enhanced_baml.experimental_protocol = MagicMock()
        enhanced_baml.experimental_protocol.objective = "Objective"
        enhanced_baml.experimental_protocol.methodology = "Methodology"
        enhanced_baml.experimental_protocol.required_resources = ["Resource"]
        enhanced_baml.experimental_protocol.timeline = "12 months"
        enhanced_baml.experimental_protocol.success_metrics = ["Metric"]
        enhanced_baml.experimental_protocol.potential_challenges = ["Challenge"]
        enhanced_baml.experimental_protocol.safety_considerations = ["Safety"]
        enhanced_baml.supporting_evidence = []

        mock_baml_wrapper.evolve_hypothesis.return_value = enhanced_baml

        result = await evolution_agent.evolve_hypothesis(
            source_hypothesis=sample_hypothesis,
            strategy='enhancement',
            research_goal="Research goal"
        )

        assert result.generation_method == "evolution_enhancement"
        mock_baml_wrapper.evolve_hypothesis.assert_called_once()

    @pytest.mark.asyncio
    async def test_evolve_raises_on_invalid_strategy(
        self,
        evolution_agent,
        sample_hypothesis
    ):
        """Test evolve_hypothesis raises error for invalid strategy."""
        with pytest.raises(ValueError, match="Invalid evolution strategy"):
            await evolution_agent.evolve_hypothesis(
                source_hypothesis=sample_hypothesis,
                strategy='invalid_strategy',
                research_goal="Research goal"
            )

    @pytest.mark.asyncio
    async def test_evolve_combination_requires_complementary(
        self,
        evolution_agent,
        sample_hypothesis
    ):
        """Test combination strategy requires complementary hypothesis."""
        with pytest.raises(ValueError, match="requires complementary_hypothesis"):
            await evolution_agent.evolve_hypothesis(
                source_hypothesis=sample_hypothesis,
                strategy='combination',
                research_goal="Research goal"
            )


class TestEvolutionStats:
    """Test evolution statistics tracking."""

    def test_get_evolution_stats(self, evolution_agent):
        """Test retrieving evolution statistics."""
        stats = evolution_agent.get_evolution_stats()

        assert 'total_evolutions' in stats
        assert 'strategy_success_rates' in stats
        assert stats['total_evolutions'] == 0
        assert len(stats['strategy_success_rates']) == 4
