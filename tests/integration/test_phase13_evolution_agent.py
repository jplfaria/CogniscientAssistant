"""Phase 13 Integration Tests: Evolution Agent.

Tests the EvolutionAgent's hypothesis evolution capabilities including:
- Agent initialization
- Enhancement strategy (refine existing hypotheses)
- Combination strategy (merge complementary hypotheses)
- Simplification strategy (reduce complexity)
- Paradigm shift strategy (radical transformation)
- Evolution constraints and validation
- Hypothesis lineage tracking
- Evolution diversity
- Quality metrics
"""

import pytest
import asyncio
from uuid import uuid4
from unittest.mock import AsyncMock, MagicMock

from src.agents.evolution import EvolutionAgent
from src.core.models import Hypothesis, HypothesisCategory, ExperimentalProtocol, Citation, utcnow
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.mock_provider import MockLLMProvider


@pytest.fixture
def task_queue():
    """Create task queue."""
    return TaskQueue()


@pytest.fixture
async def context_memory(tmp_path):
    """Create context memory."""
    from pathlib import Path
    memory = ContextMemory(tmp_path / "context")
    await memory.initialize()
    return memory


@pytest.fixture
def llm_provider():
    """Create mock LLM provider."""
    return MockLLMProvider()


@pytest.fixture
def evolution_agent(task_queue, context_memory, llm_provider):
    """Create EvolutionAgent instance."""
    return EvolutionAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )


@pytest.fixture
def sample_hypothesis():
    """Create sample hypothesis for testing."""
    return Hypothesis(
        id=uuid4(),
        summary="Test hypothesis about drug resistance mechanisms",
        full_description="This hypothesis explores novel mechanisms of drug resistance in cancer cells through pathway analysis.",
        category=HypothesisCategory.MECHANISTIC,
        novelty_claim="Novel approach to identifying resistance pathways",
        assumptions=[
            "Resistance pathways can be identified",
            "Pathway inhibition is feasible",
            "Combination therapy is viable"
        ],
        experimental_protocol=ExperimentalProtocol(
            objective="Identify resistance pathways",
            methodology="Genomic and proteomic analysis of resistant cell lines",
            required_resources=["Cell lines", "Sequencing equipment", "Bioinformatics tools"],
            timeline="18 months",
            success_metrics=["Pathway identification", "Validation in models"],
            potential_challenges=["Sample complexity", "Data interpretation"],
            safety_considerations=["Biosafety protocols", "Data security"]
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
        reasoning="Based on recent resistance research",
        created_at=utcnow()
    )


@pytest.fixture
def sample_hypothesis_2():
    """Create second sample hypothesis for combination testing."""
    return Hypothesis(
        id=uuid4(),
        summary="Complementary immunotherapy approach to overcome resistance",
        full_description="This hypothesis explores using immunotherapy to target resistant cancer cells.",
        category=HypothesisCategory.THERAPEUTIC,
        novelty_claim="Novel combination of targeted and immune therapy",
        assumptions=[
            "Immune system can target resistant cells",
            "Combination is safe and effective",
            "Synergistic effects are achievable"
        ],
        experimental_protocol=ExperimentalProtocol(
            objective="Test immunotherapy combination",
            methodology="Preclinical immunotherapy studies with resistant models",
            required_resources=["Immune cells", "Drug compounds", "Flow cytometry"],
            timeline="24 months",
            success_metrics=["Immune activation", "Tumor regression", "Safety profile"],
            potential_challenges=["Immune toxicity", "Patient variability"],
            safety_considerations=["Immune monitoring", "Dose escalation protocol"]
        ),
        supporting_evidence=[
            Citation(
                authors=["Jones, A.", "Lee, B."],
                title="Immunotherapy combinations in resistant disease",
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


@pytest.mark.asyncio
class TestEvolutionAgentInitialization:
    """Tests for EvolutionAgent initialization."""

    async def test_evolution_agent_initialization(self, evolution_agent):
        """Test that EvolutionAgent initializes correctly."""
        assert evolution_agent is not None
        assert evolution_agent.elo_threshold == 1200.0
        assert evolution_agent.max_retries == 3
        assert evolution_agent._evolution_count == 0
        assert len(evolution_agent._strategy_success_rates) == 4
        assert evolution_agent.baml_wrapper is not None

    async def test_initialization_with_custom_config(self, task_queue, context_memory, llm_provider):
        """Test initialization with custom configuration."""
        config = {
            'elo_threshold': 1400.0,
            'max_retries': 5
        }

        agent = EvolutionAgent(
            task_queue=task_queue,
            context_memory=context_memory,
            llm_provider=llm_provider,
            config=config
        )

        assert agent.elo_threshold == 1400.0
        assert agent.max_retries == 5


@pytest.mark.asyncio
class TestEnhancementStrategy:
    """Tests for enhancement evolution strategy."""

    async def test_enhancement_strategy(self, evolution_agent, sample_hypothesis):
        """Test enhancement strategy strengthens hypothesis."""
        # Mock BAML enhancement
        mock_enhanced = MagicMock()
        mock_enhanced.summary = "Enhanced hypothesis with improved evidence"
        mock_enhanced.category = "mechanistic"
        mock_enhanced.full_description = "Enhanced description with more comprehensive analysis"
        mock_enhanced.novelty_claim = "Enhanced novelty with stronger justification"
        mock_enhanced.assumptions = ["Enhanced assumption 1", "Enhanced assumption 2"]
        mock_enhanced.confidence_score = 0.85  # Higher than original 0.75
        mock_enhanced.reasoning = "Enhanced with additional literature support"

        # Mock experimental protocol
        mock_enhanced.experimental_protocol = MagicMock()
        mock_enhanced.experimental_protocol.objective = "Enhanced objective"
        mock_enhanced.experimental_protocol.methodology = "Enhanced methodology"
        mock_enhanced.experimental_protocol.required_resources = ["Enhanced resource 1", "Enhanced resource 2"]
        mock_enhanced.experimental_protocol.timeline = "18 months"
        mock_enhanced.experimental_protocol.success_metrics = ["Enhanced metric 1"]
        mock_enhanced.experimental_protocol.potential_challenges = ["Enhanced challenge 1"]
        mock_enhanced.experimental_protocol.safety_considerations = ["Enhanced safety 1"]
        mock_enhanced.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_enhanced)

        # Execute enhancement
        research_goal = "Find novel drug resistance mechanisms"
        feedback = ["Add more evidence", "Clarify methodology"]

        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal,
            feedback=feedback
        )

        # Verify enhancement worked
        assert enhanced.summary == "Enhanced hypothesis with improved evidence"
        assert enhanced.generation_method == "evolution_enhancement"
        assert enhanced.confidence_score > sample_hypothesis.confidence_score
        assert enhanced.id != sample_hypothesis.id  # New instance created

        # Verify BAML was called correctly
        evolution_agent.baml_wrapper.evolve_hypothesis.assert_called_once()
        call_kwargs = evolution_agent.baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert call_kwargs['evolution_strategy'] == 'refine'
        assert call_kwargs['research_goal'] == research_goal
        assert call_kwargs['feedback'] == feedback

    async def test_enhancement_with_meta_review_feedback(self, evolution_agent, sample_hypothesis):
        """Test enhancement incorporates meta-review feedback."""
        # Mock enhanced hypothesis
        mock_enhanced = MagicMock()
        mock_enhanced.summary = "Enhanced with meta-review insights"
        mock_enhanced.category = "mechanistic"
        mock_enhanced.full_description = "Description"
        mock_enhanced.novelty_claim = "Novel"
        mock_enhanced.assumptions = ["Assumption"]
        mock_enhanced.confidence_score = 0.82
        mock_enhanced.reasoning = "Reasoning"
        mock_enhanced.experimental_protocol = MagicMock()
        mock_enhanced.experimental_protocol.objective = "Objective"
        mock_enhanced.experimental_protocol.methodology = "Methodology"
        mock_enhanced.experimental_protocol.required_resources = ["Resource"]
        mock_enhanced.experimental_protocol.timeline = "12 months"
        mock_enhanced.experimental_protocol.success_metrics = ["Metric"]
        mock_enhanced.experimental_protocol.potential_challenges = ["Challenge"]
        mock_enhanced.experimental_protocol.safety_considerations = ["Safety"]
        mock_enhanced.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_enhanced)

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

        # Verify meta-review feedback was used
        call_kwargs = evolution_agent.baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert len(call_kwargs['feedback']) == 2
        assert "Consider pathway interactions" in call_kwargs['feedback']
        assert "Add biomarker validation" in call_kwargs['feedback']


@pytest.mark.asyncio
class TestCombinationStrategy:
    """Tests for combination evolution strategy."""

    async def test_combination_strategy(self, evolution_agent, sample_hypothesis, sample_hypothesis_2):
        """Test combination strategy merges complementary hypotheses."""
        # Mock combined hypothesis
        mock_combined = MagicMock()
        mock_combined.summary = "Combined therapy approach targeting resistance"
        mock_combined.category = "therapeutic"
        mock_combined.full_description = "Synergistic combination of pathway targeting and immunotherapy"
        mock_combined.novelty_claim = "Novel combination approach with dual mechanisms"
        mock_combined.assumptions = ["Combined assumption 1", "Combined assumption 2"]
        mock_combined.confidence_score = 0.82
        mock_combined.reasoning = "Combined reasoning from both approaches"
        mock_combined.experimental_protocol = MagicMock()
        mock_combined.experimental_protocol.objective = "Test combined approach"
        mock_combined.experimental_protocol.methodology = "Integrated methodology"
        mock_combined.experimental_protocol.required_resources = ["Combined resources"]
        mock_combined.experimental_protocol.timeline = "24 months"
        mock_combined.experimental_protocol.success_metrics = ["Combined metrics"]
        mock_combined.experimental_protocol.potential_challenges = ["Integration challenges"]
        mock_combined.experimental_protocol.safety_considerations = ["Combined safety"]
        mock_combined.supporting_evidence = []

        evolution_agent.baml_wrapper.crossover_hypotheses = AsyncMock(return_value=mock_combined)

        # Execute combination
        research_goal = "Overcome drug resistance through combination therapy"

        combined = await evolution_agent.combine_hypotheses(
            hypothesis1=sample_hypothesis,
            hypothesis2=sample_hypothesis_2,
            research_goal=research_goal
        )

        # Verify combination worked
        assert combined.summary == "Combined therapy approach targeting resistance"
        assert combined.generation_method == "evolution_combination"
        assert combined.id != sample_hypothesis.id
        assert combined.id != sample_hypothesis_2.id

        # Verify BAML was called correctly
        evolution_agent.baml_wrapper.crossover_hypotheses.assert_called_once()
        call_kwargs = evolution_agent.baml_wrapper.crossover_hypotheses.call_args.kwargs
        assert call_kwargs['research_goal'] == research_goal

    async def test_combination_with_additional_hypotheses(self, evolution_agent, sample_hypothesis, sample_hypothesis_2):
        """Test combination can integrate additional hypotheses."""
        # Create third hypothesis
        hyp3 = Hypothesis(
            id=uuid4(),
            summary="Additional approach",
            full_description="Description",
            category=HypothesisCategory.BIOMARKER,
            novelty_claim="Novel biomarker",
            assumptions=["Assumption"],
            experimental_protocol=ExperimentalProtocol(
                objective="Objective",
                methodology="Methodology",
                required_resources=["Resource"],
                timeline="12 months",
                success_metrics=["Metric"],
                potential_challenges=["Challenge"],
                safety_considerations=["Safety"]
            ),
            supporting_evidence=[],
            confidence_score=0.7,
            generation_method="test",
            created_at=utcnow()
        )

        # Mock combined hypothesis
        mock_combined = MagicMock()
        mock_combined.summary = "Multi-faceted combined approach"
        mock_combined.category = "therapeutic"
        mock_combined.full_description = "Description"
        mock_combined.novelty_claim = "Novel"
        mock_combined.assumptions = ["Assumption"]
        mock_combined.confidence_score = 0.83
        mock_combined.reasoning = "Reasoning"
        mock_combined.experimental_protocol = MagicMock()
        mock_combined.experimental_protocol.objective = "Objective"
        mock_combined.experimental_protocol.methodology = "Methodology"
        mock_combined.experimental_protocol.required_resources = ["Resource"]
        mock_combined.experimental_protocol.timeline = "24 months"
        mock_combined.experimental_protocol.success_metrics = ["Metric"]
        mock_combined.experimental_protocol.potential_challenges = ["Challenge"]
        mock_combined.experimental_protocol.safety_considerations = ["Safety"]
        mock_combined.supporting_evidence = []

        evolution_agent.baml_wrapper.crossover_hypotheses = AsyncMock(return_value=mock_combined)

        combined = await evolution_agent.combine_hypotheses(
            hypothesis1=sample_hypothesis,
            hypothesis2=sample_hypothesis_2,
            research_goal="Research goal",
            additional_hypotheses=[hyp3]
        )

        # Verify additional hypotheses were passed to BAML
        call_kwargs = evolution_agent.baml_wrapper.crossover_hypotheses.call_args.kwargs
        assert call_kwargs['additional_hypotheses'] is not None
        assert len(call_kwargs['additional_hypotheses']) == 1


@pytest.mark.asyncio
class TestSimplificationStrategy:
    """Tests for simplification evolution strategy."""

    async def test_simplification_strategy(self, evolution_agent, sample_hypothesis):
        """Test simplification strategy reduces complexity."""
        # Mock simplified hypothesis
        mock_simplified = MagicMock()
        mock_simplified.summary = "Simplified resistance hypothesis"
        mock_simplified.category = "mechanistic"
        mock_simplified.full_description = "Streamlined description focusing on core mechanism"
        mock_simplified.novelty_claim = "Core novelty maintained"
        mock_simplified.assumptions = ["Key assumption only"]
        mock_simplified.confidence_score = 0.78  # Slightly different from original
        mock_simplified.reasoning = "Simplified while maintaining core insight"
        mock_simplified.experimental_protocol = MagicMock()
        mock_simplified.experimental_protocol.objective = "Focused objective"
        mock_simplified.experimental_protocol.methodology = "Streamlined methodology"
        mock_simplified.experimental_protocol.required_resources = ["Essential resource"]  # Reduced from 3
        mock_simplified.experimental_protocol.timeline = "12 months"  # Reduced from 18
        mock_simplified.experimental_protocol.success_metrics = ["Key metric"]
        mock_simplified.experimental_protocol.potential_challenges = ["Main challenge"]
        mock_simplified.experimental_protocol.safety_considerations = ["Core safety"]
        mock_simplified.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_simplified)

        # Execute simplification
        research_goal = "Find testable resistance mechanisms"

        simplified = await evolution_agent.simplify_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal
        )

        # Verify simplification worked
        assert simplified.summary == "Simplified resistance hypothesis"
        assert simplified.generation_method == "evolution_simplification"
        assert len(simplified.experimental_protocol.required_resources) < len(sample_hypothesis.experimental_protocol.required_resources)
        assert simplified.id != sample_hypothesis.id

        # Verify BAML was called correctly
        evolution_agent.baml_wrapper.evolve_hypothesis.assert_called_once()
        call_kwargs = evolution_agent.baml_wrapper.evolve_hypothesis.call_args.kwargs
        assert call_kwargs['evolution_strategy'] == 'simplify'


@pytest.mark.asyncio
class TestParadigmShiftStrategy:
    """Tests for paradigm shift (out-of-box) evolution strategy."""

    async def test_paradigm_shift_strategy(self, evolution_agent, sample_hypothesis):
        """Test paradigm shift strategy creates radical variation."""
        # Mock mutated hypothesis with radical transformation
        mock_mutated = MagicMock()
        mock_mutated.summary = "Radically different approach using AI-driven analysis"
        mock_mutated.category = "methodology"  # Changed category
        mock_mutated.full_description = "Paradigm-shifting approach using machine learning"
        mock_mutated.novelty_claim = "Revolutionary AI-based approach"
        mock_mutated.assumptions = ["AI can identify patterns", "ML models generalize"]
        mock_mutated.confidence_score = 0.68  # Lower due to novelty
        mock_mutated.reasoning = "Cross-domain inspiration from AI/ML"
        mock_mutated.experimental_protocol = MagicMock()
        mock_mutated.experimental_protocol.objective = "AI-driven discovery"
        mock_mutated.experimental_protocol.methodology = "Machine learning pipeline"
        mock_mutated.experimental_protocol.required_resources = ["Computing resources", "Training data"]
        mock_mutated.experimental_protocol.timeline = "18 months"
        mock_mutated.experimental_protocol.success_metrics = ["Model accuracy", "Discovery rate"]
        mock_mutated.experimental_protocol.potential_challenges = ["Data quality", "Model validation"]
        mock_mutated.experimental_protocol.safety_considerations = ["Data privacy", "Algorithm bias"]
        mock_mutated.supporting_evidence = []

        evolution_agent.baml_wrapper.mutate_hypothesis = AsyncMock(return_value=mock_mutated)

        # Execute paradigm shift with meta-review guidance
        research_goal = "Discover resistance mechanisms"
        meta_feedback = {
            'emerging_themes': ['AI applications', 'computational biology']
        }

        mutated = await evolution_agent.mutate_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal=research_goal,
            meta_review_feedback=meta_feedback
        )

        # Verify radical transformation
        assert mutated.summary == "Radically different approach using AI-driven analysis"
        assert mutated.generation_method == "evolution_out_of_box"
        assert mutated.category == HypothesisCategory.METHODOLOGY  # Different from original
        assert mutated.id != sample_hypothesis.id

        # Verify BAML was called with mutation guidance
        evolution_agent.baml_wrapper.mutate_hypothesis.assert_called_once()
        call_kwargs = evolution_agent.baml_wrapper.mutate_hypothesis.call_args.kwargs
        assert 'mutation_guidance' in call_kwargs
        assert 'AI applications' in call_kwargs['mutation_guidance']


@pytest.mark.asyncio
class TestEvolutionConstraints:
    """Tests for evolution constraints and validation."""

    async def test_evolution_constraints(self, evolution_agent, sample_hypothesis):
        """Test that evolution respects constraints."""
        # Test invalid strategy raises error
        with pytest.raises(ValueError, match="Invalid evolution strategy"):
            await evolution_agent.evolve_hypothesis(
                source_hypothesis=sample_hypothesis,
                strategy='invalid_strategy',
                research_goal="Research goal"
            )

    async def test_combination_requires_complementary_hypothesis(self, evolution_agent, sample_hypothesis):
        """Test combination strategy requires complementary hypothesis."""
        with pytest.raises(ValueError, match="requires complementary_hypothesis"):
            await evolution_agent.evolve_hypothesis(
                source_hypothesis=sample_hypothesis,
                strategy='combination',
                research_goal="Research goal"
            )

    async def test_evolution_creates_new_instance(self, evolution_agent, sample_hypothesis):
        """Test that evolution creates new hypothesis instances."""
        # Mock enhanced hypothesis
        mock_enhanced = MagicMock()
        mock_enhanced.summary = "Enhanced"
        mock_enhanced.category = "mechanistic"
        mock_enhanced.full_description = "Description"
        mock_enhanced.novelty_claim = "Novel"
        mock_enhanced.assumptions = ["Assumption"]
        mock_enhanced.confidence_score = 0.8
        mock_enhanced.reasoning = "Reasoning"
        mock_enhanced.experimental_protocol = MagicMock()
        mock_enhanced.experimental_protocol.objective = "Objective"
        mock_enhanced.experimental_protocol.methodology = "Methodology"
        mock_enhanced.experimental_protocol.required_resources = ["Resource"]
        mock_enhanced.experimental_protocol.timeline = "12 months"
        mock_enhanced.experimental_protocol.success_metrics = ["Metric"]
        mock_enhanced.experimental_protocol.potential_challenges = ["Challenge"]
        mock_enhanced.experimental_protocol.safety_considerations = ["Safety"]
        mock_enhanced.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_enhanced)

        original_id = sample_hypothesis.id
        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal="Research goal"
        )

        # Verify new instance
        assert enhanced.id != original_id
        assert enhanced.generation_method == "evolution_enhancement"


@pytest.mark.asyncio
class TestHypothesisLineageTracking:
    """Tests for hypothesis lineage tracking."""

    async def test_hypothesis_lineage_tracking(self, evolution_agent, sample_hypothesis):
        """Test that evolution tracks hypothesis lineage."""
        # Mock enhanced hypothesis
        mock_enhanced = MagicMock()
        mock_enhanced.summary = "Enhanced"
        mock_enhanced.category = "mechanistic"
        mock_enhanced.full_description = "Description"
        mock_enhanced.novelty_claim = "Novel"
        mock_enhanced.assumptions = ["Assumption"]
        mock_enhanced.confidence_score = 0.8
        mock_enhanced.reasoning = "Reasoning"
        mock_enhanced.experimental_protocol = MagicMock()
        mock_enhanced.experimental_protocol.objective = "Objective"
        mock_enhanced.experimental_protocol.methodology = "Methodology"
        mock_enhanced.experimental_protocol.required_resources = ["Resource"]
        mock_enhanced.experimental_protocol.timeline = "12 months"
        mock_enhanced.experimental_protocol.success_metrics = ["Metric"]
        mock_enhanced.experimental_protocol.potential_challenges = ["Challenge"]
        mock_enhanced.experimental_protocol.safety_considerations = ["Safety"]
        mock_enhanced.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_enhanced)

        # Evolve hypothesis
        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal="Research goal"
        )

        # Retrieve stored hypotheses
        hypotheses = await evolution_agent.context_memory.get('hypotheses')

        # Find the enhanced hypothesis in storage
        enhanced_stored = None
        for h in hypotheses:
            if h['id'] == str(enhanced.id):
                enhanced_stored = h
                break

        # Verify lineage tracking
        assert enhanced_stored is not None
        assert 'parent_ids' in enhanced_stored
        assert str(sample_hypothesis.id) in enhanced_stored['parent_ids']

    async def test_combination_lineage_tracks_multiple_parents(self, evolution_agent, sample_hypothesis, sample_hypothesis_2):
        """Test that combination tracks multiple parent hypotheses."""
        # Mock combined hypothesis
        mock_combined = MagicMock()
        mock_combined.summary = "Combined"
        mock_combined.category = "therapeutic"
        mock_combined.full_description = "Description"
        mock_combined.novelty_claim = "Novel"
        mock_combined.assumptions = ["Assumption"]
        mock_combined.confidence_score = 0.8
        mock_combined.reasoning = "Reasoning"
        mock_combined.experimental_protocol = MagicMock()
        mock_combined.experimental_protocol.objective = "Objective"
        mock_combined.experimental_protocol.methodology = "Methodology"
        mock_combined.experimental_protocol.required_resources = ["Resource"]
        mock_combined.experimental_protocol.timeline = "24 months"
        mock_combined.experimental_protocol.success_metrics = ["Metric"]
        mock_combined.experimental_protocol.potential_challenges = ["Challenge"]
        mock_combined.experimental_protocol.safety_considerations = ["Safety"]
        mock_combined.supporting_evidence = []

        evolution_agent.baml_wrapper.crossover_hypotheses = AsyncMock(return_value=mock_combined)

        # Combine hypotheses
        combined = await evolution_agent.combine_hypotheses(
            hypothesis1=sample_hypothesis,
            hypothesis2=sample_hypothesis_2,
            research_goal="Research goal"
        )

        # Retrieve stored hypotheses
        hypotheses = await evolution_agent.context_memory.get('hypotheses')

        # Find the combined hypothesis
        combined_stored = None
        for h in hypotheses:
            if h['id'] == str(combined.id):
                combined_stored = h
                break

        # Verify both parents tracked
        assert combined_stored is not None
        assert 'parent_ids' in combined_stored
        assert len(combined_stored['parent_ids']) == 2
        assert str(sample_hypothesis.id) in combined_stored['parent_ids']
        assert str(sample_hypothesis_2.id) in combined_stored['parent_ids']


@pytest.mark.asyncio
class TestEvolutionDiversity:
    """Tests for evolution diversity (may_fail)."""

    @pytest.mark.xfail(reason="May fail - diversity metrics not fully implemented")
    async def test_evolution_diversity(self, evolution_agent, sample_hypothesis):
        """Test that evolution maintains hypothesis diversity."""
        # Create multiple evolutions using different strategies
        evolutions = []

        # Mock different BAML responses for each strategy
        strategies = ['enhancement', 'simplification', 'out_of_box']

        for i, strategy in enumerate(strategies):
            mock_result = MagicMock()
            mock_result.summary = f"{strategy.capitalize()} hypothesis {i}"
            mock_result.category = "mechanistic"
            mock_result.full_description = f"Description for {strategy}"
            mock_result.novelty_claim = f"Novelty {strategy}"
            mock_result.assumptions = [f"Assumption {strategy}"]
            mock_result.confidence_score = 0.7 + i * 0.05
            mock_result.reasoning = f"Reasoning {strategy}"
            mock_result.experimental_protocol = MagicMock()
            mock_result.experimental_protocol.objective = "Objective"
            mock_result.experimental_protocol.methodology = "Methodology"
            mock_result.experimental_protocol.required_resources = ["Resource"]
            mock_result.experimental_protocol.timeline = "12 months"
            mock_result.experimental_protocol.success_metrics = ["Metric"]
            mock_result.experimental_protocol.potential_challenges = ["Challenge"]
            mock_result.experimental_protocol.safety_considerations = ["Safety"]
            mock_result.supporting_evidence = []

            if strategy in ['enhancement', 'simplification']:
                evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_result)
            else:
                evolution_agent.baml_wrapper.mutate_hypothesis = AsyncMock(return_value=mock_result)

            evolved = await evolution_agent.evolve_hypothesis(
                source_hypothesis=sample_hypothesis,
                strategy=strategy,
                research_goal="Research goal"
            )
            evolutions.append(evolved)

        # Verify diversity - each evolution should be different
        summaries = [e.summary for e in evolutions]
        assert len(set(summaries)) == len(summaries)  # All unique

        # Verify different generation methods
        methods = [e.generation_method for e in evolutions]
        assert len(set(methods)) >= 2  # At least 2 different methods


@pytest.mark.asyncio
class TestEvolutionQualityMetrics:
    """Tests for evolution quality metrics (may_fail)."""

    @pytest.mark.xfail(reason="May fail - quality metrics tracking not fully implemented")
    async def test_evolution_quality_metrics(self, evolution_agent, sample_hypothesis):
        """Test that evolution tracks quality metrics."""
        # Mock enhanced hypothesis
        mock_enhanced = MagicMock()
        mock_enhanced.summary = "Enhanced"
        mock_enhanced.category = "mechanistic"
        mock_enhanced.full_description = "Description"
        mock_enhanced.novelty_claim = "Novel"
        mock_enhanced.assumptions = ["Assumption"]
        mock_enhanced.confidence_score = 0.85
        mock_enhanced.reasoning = "Reasoning"
        mock_enhanced.experimental_protocol = MagicMock()
        mock_enhanced.experimental_protocol.objective = "Objective"
        mock_enhanced.experimental_protocol.methodology = "Methodology"
        mock_enhanced.experimental_protocol.required_resources = ["Resource"]
        mock_enhanced.experimental_protocol.timeline = "12 months"
        mock_enhanced.experimental_protocol.success_metrics = ["Metric"]
        mock_enhanced.experimental_protocol.potential_challenges = ["Challenge"]
        mock_enhanced.experimental_protocol.safety_considerations = ["Safety"]
        mock_enhanced.supporting_evidence = []

        evolution_agent.baml_wrapper.evolve_hypothesis = AsyncMock(return_value=mock_enhanced)

        # Perform evolution
        enhanced = await evolution_agent.enhance_hypothesis(
            hypothesis=sample_hypothesis,
            research_goal="Research goal"
        )

        # Check evolution stats
        stats = evolution_agent.get_evolution_stats()
        assert stats['total_evolutions'] == 1

        # Check context memory statistics
        memory_stats = await evolution_agent.context_memory.get('evolution_statistics')
        assert memory_stats is not None
        assert memory_stats['total_evolved'] == 1
        assert 'evolution_enhancement_count' in memory_stats
        assert memory_stats['evolution_enhancement_count'] == 1


@pytest.mark.asyncio
class TestStrategySelection:
    """Tests for evolution strategy selection."""

    async def test_select_enhancement_for_high_elo(self, evolution_agent, sample_hypothesis):
        """Test enhancement selected for high-performing hypotheses."""
        strategy = evolution_agent.select_evolution_strategy(
            hypothesis=sample_hypothesis,
            elo_rating=1500.0
        )
        assert strategy == 'enhancement'

    async def test_select_simplification_for_complex(self, evolution_agent):
        """Test simplification selected for complex hypotheses."""
        # Create complex hypothesis
        complex_hyp = Hypothesis(
            id=uuid4(),
            summary="Complex hypothesis",
            full_description="Description",
            category=HypothesisCategory.THERAPEUTIC,
            novelty_claim="Novel",
            assumptions=["Assumption"],
            experimental_protocol=ExperimentalProtocol(
                objective="Objective",
                methodology="Methodology",
                required_resources=[f"Resource {i}" for i in range(15)],  # Many resources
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

    async def test_select_combination_for_close_matches(self, evolution_agent, sample_hypothesis):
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
