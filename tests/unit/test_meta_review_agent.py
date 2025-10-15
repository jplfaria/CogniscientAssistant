"""Unit tests for MetaReviewAgent."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime
from uuid import uuid4

from src.agents.meta_review import MetaReviewAgent
from src.core.models import (
    Hypothesis,
    HypothesisCategory,
    Review,
    ReviewType,
    ReviewDecision,
    ReviewScores,
    ResearchGoal,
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
    provider = MagicMock(spec=LLMProvider)
    return provider


@pytest.fixture
def mock_task_queue():
    """Create mock task queue."""
    queue = MagicMock(spec=TaskQueue)
    return queue


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = MagicMock(spec=ContextMemory)
    memory.get = AsyncMock(return_value=None)
    memory.set = AsyncMock()
    return memory


@pytest.fixture
def meta_review_agent(mock_task_queue, mock_context_memory, mock_llm_provider):
    """Create MetaReviewAgent instance."""
    return MetaReviewAgent(
        task_queue=mock_task_queue,
        context_memory=mock_context_memory,
        llm_provider=mock_llm_provider
    )


@pytest.fixture
def sample_hypothesis():
    """Create sample hypothesis."""
    return Hypothesis(
        id=uuid4(),
        summary="Test hypothesis summary",
        category=HypothesisCategory.THERAPEUTIC,
        full_description="Detailed description of the hypothesis",
        novelty_claim="This is a novel approach",
        assumptions=["Assumption 1", "Assumption 2"],
        experimental_protocol=ExperimentalProtocol(
            objective="Test objective",
            methodology="Test methodology",
            required_resources=["Resource 1"],
            timeline="6 months",
            success_metrics=["Metric 1"],
            potential_challenges=["Challenge 1"],
            safety_considerations=["Safety 1"]
        ),
        supporting_evidence=[
            Citation(
                authors=["Author A", "Author B"],
                title="Test Paper",
                year=2023,
                doi="10.1234/test"
            )
        ],
        confidence_score=0.8,
        generation_method="test",
        reasoning="Test reasoning",
        created_at=utcnow()
    )


@pytest.fixture
def sample_review(sample_hypothesis):
    """Create sample review."""
    return Review(
        id=uuid4(),
        hypothesis_id=sample_hypothesis.id,
        reviewer_agent_id="test_agent",
        review_type=ReviewType.FULL,
        decision=ReviewDecision.ACCEPT,
        scores=ReviewScores(
            correctness=0.8,
            quality=0.7,
            novelty=0.9,
            safety=1.0,
            feasibility=0.75
        ),
        narrative_feedback="Test narrative feedback",
        key_strengths=['Well-grounded', 'Novel approach'],
        key_weaknesses=['Needs more evidence'],
        improvement_suggestions=['Add more citations'],
        confidence_level="high",
        created_at=utcnow()
    )


@pytest.fixture
def sample_research_goal():
    """Create sample research goal."""
    return ResearchGoal(
        description="Find novel therapeutic targets for cancer",
        constraints=["No unsafe approaches"],
        created_at=utcnow()
    )


class TestMetaReviewAgentInitialization:
    """Test MetaReviewAgent initialization."""

    def test_initialization_with_defaults(
        self,
        mock_task_queue,
        mock_context_memory,
        mock_llm_provider
    ):
        """Test agent initializes with default configuration."""
        agent = MetaReviewAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider
        )

        assert agent.task_queue == mock_task_queue
        assert agent.context_memory == mock_context_memory
        assert agent.llm_provider == mock_llm_provider
        assert agent.focus_areas == MetaReviewAgent.DEFAULT_FOCUS_AREAS
        assert agent.top_k_hypotheses == 20
        assert agent._meta_review_count == 0
        assert agent._pattern_cache == {}

    def test_initialization_with_custom_config(
        self,
        mock_task_queue,
        mock_context_memory,
        mock_llm_provider
    ):
        """Test agent initializes with custom configuration."""
        config = {
            'focus_areas': ['methodology', 'evidence'],
            'top_k_hypotheses': 10
        }

        agent = MetaReviewAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider,
            config=config
        )

        assert agent.focus_areas == ['methodology', 'evidence']
        assert agent.top_k_hypotheses == 10

    def test_baml_wrapper_initialization(self, meta_review_agent):
        """Test BAML wrapper is initialized."""
        assert meta_review_agent.baml_wrapper is not None
        assert meta_review_agent.baml_wrapper.provider == meta_review_agent.llm_provider


class TestPatternExtraction:
    """Test pattern extraction functionality."""

    @pytest.mark.asyncio
    async def test_extract_patterns_with_valid_data(
        self,
        meta_review_agent,
        sample_hypothesis,
        sample_review,
        sample_research_goal
    ):
        """Test pattern extraction with valid data."""
        hypotheses = [sample_hypothesis]
        reviews = [sample_review]
        tournament_results = {str(sample_hypothesis.id): 1250.0}

        # Mock BAML function
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Test synthesis"
        mock_critique.common_patterns = []
        mock_critique.agent_specific_feedback = MagicMock()
        mock_critique.agent_specific_feedback.generation_agent = MagicMock()
        mock_critique.agent_specific_feedback.generation_agent.strengths = []
        mock_critique.agent_specific_feedback.generation_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.generation_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.reflection_agent = MagicMock()
        mock_critique.agent_specific_feedback.reflection_agent.strengths = []
        mock_critique.agent_specific_feedback.reflection_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.reflection_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.ranking_agent = MagicMock()
        mock_critique.agent_specific_feedback.ranking_agent.strengths = []
        mock_critique.agent_specific_feedback.ranking_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.ranking_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.evolution_agent = MagicMock()
        mock_critique.agent_specific_feedback.evolution_agent.strengths = []
        mock_critique.agent_specific_feedback.evolution_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.evolution_agent.specific_recommendations = []
        mock_critique.iteration_improvements = MagicMock()
        mock_critique.iteration_improvements.metrics_comparison = MagicMock()
        mock_critique.iteration_improvements.metrics_comparison.previous_iteration_metrics = {}
        mock_critique.iteration_improvements.metrics_comparison.current_iteration_metrics = {}
        mock_critique.iteration_improvements.metrics_comparison.improvements = []
        mock_critique.iteration_improvements.metrics_comparison.regressions = []
        mock_critique.iteration_improvements.progress_indicators = []
        mock_critique.iteration_improvements.next_iteration_priorities = []

        meta_review_agent.baml_wrapper.extract_patterns = AsyncMock(
            return_value=mock_critique
        )

        result = await meta_review_agent.extract_patterns(
            hypotheses=hypotheses,
            reviews=reviews,
            tournament_results=tournament_results,
            research_goal=sample_research_goal
        )

        assert result is not None
        assert 'synthesis_summary' in result
        assert result['synthesis_summary'] == "Test synthesis"
        assert 'common_patterns' in result
        assert 'agent_specific_feedback' in result

        # Verify BAML function was called
        meta_review_agent.baml_wrapper.extract_patterns.assert_called_once()

    @pytest.mark.asyncio
    async def test_extract_patterns_with_no_data(
        self,
        meta_review_agent,
        sample_research_goal
    ):
        """Test pattern extraction with no data returns empty critique."""
        result = await meta_review_agent.extract_patterns(
            hypotheses=[],
            reviews=[],
            tournament_results={},
            research_goal=sample_research_goal
        )

        assert result is not None
        assert result['synthesis_summary'] == 'Insufficient data for pattern extraction'
        assert result['common_patterns'] == []

    @pytest.mark.asyncio
    async def test_extract_patterns_caches_results(
        self,
        meta_review_agent,
        sample_hypothesis,
        sample_review,
        sample_research_goal
    ):
        """Test pattern extraction caches results."""
        hypotheses = [sample_hypothesis]
        reviews = [sample_review]
        tournament_results = {str(sample_hypothesis.id): 1250.0}

        # Mock BAML function
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Test synthesis"
        mock_critique.common_patterns = []
        mock_critique.agent_specific_feedback = MagicMock()
        mock_critique.agent_specific_feedback.generation_agent = MagicMock()
        mock_critique.agent_specific_feedback.generation_agent.strengths = []
        mock_critique.agent_specific_feedback.generation_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.generation_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.reflection_agent = MagicMock()
        mock_critique.agent_specific_feedback.reflection_agent.strengths = []
        mock_critique.agent_specific_feedback.reflection_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.reflection_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.ranking_agent = MagicMock()
        mock_critique.agent_specific_feedback.ranking_agent.strengths = []
        mock_critique.agent_specific_feedback.ranking_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.ranking_agent.specific_recommendations = []
        mock_critique.agent_specific_feedback.evolution_agent = MagicMock()
        mock_critique.agent_specific_feedback.evolution_agent.strengths = []
        mock_critique.agent_specific_feedback.evolution_agent.improvement_areas = []
        mock_critique.agent_specific_feedback.evolution_agent.specific_recommendations = []
        mock_critique.iteration_improvements = MagicMock()
        mock_critique.iteration_improvements.metrics_comparison = MagicMock()
        mock_critique.iteration_improvements.metrics_comparison.previous_iteration_metrics = {}
        mock_critique.iteration_improvements.metrics_comparison.current_iteration_metrics = {}
        mock_critique.iteration_improvements.metrics_comparison.improvements = []
        mock_critique.iteration_improvements.metrics_comparison.regressions = []
        mock_critique.iteration_improvements.progress_indicators = []
        mock_critique.iteration_improvements.next_iteration_priorities = []

        meta_review_agent.baml_wrapper.extract_patterns = AsyncMock(
            return_value=mock_critique
        )

        await meta_review_agent.extract_patterns(
            hypotheses=hypotheses,
            reviews=reviews,
            tournament_results=tournament_results,
            research_goal=sample_research_goal
        )

        assert meta_review_agent._pattern_cache is not None
        assert meta_review_agent._pattern_cache['synthesis_summary'] == "Test synthesis"


class TestFeedbackGeneration:
    """Test feedback generation functionality."""

    @pytest.mark.asyncio
    async def test_generate_feedback_with_patterns(
        self,
        meta_review_agent,
        sample_research_goal
    ):
        """Test feedback generation with valid patterns."""
        patterns = [
            {
                'pattern_type': 'methodology',
                'frequency': 5,
                'description': 'Recurring methodology issue',
                'impact_on_quality': 'high',
                'examples': ['hyp1', 'hyp2']
            }
        ]
        synthesis_summary = "Test synthesis"

        # Mock BAML function
        mock_insights = MagicMock()
        mock_insights.identified_patterns = ['Pattern 1']
        mock_insights.common_strengths = ['Strength 1']
        mock_insights.common_weaknesses = ['Weakness 1']
        mock_insights.emerging_themes = ['Theme 1']
        mock_insights.recommendations = ['Recommendation 1']
        mock_insights.synthesis_summary = synthesis_summary

        meta_review_agent.baml_wrapper.generate_insights = AsyncMock(
            return_value=mock_insights
        )

        result = await meta_review_agent.generate_feedback(
            patterns=patterns,
            synthesis_summary=synthesis_summary,
            research_goal=sample_research_goal,
            iteration_number=1
        )

        assert result is not None
        assert 'identified_patterns' in result
        assert 'recommendations' in result
        assert result['synthesis_summary'] == synthesis_summary

        # Verify BAML function was called
        meta_review_agent.baml_wrapper.generate_insights.assert_called_once()

    @pytest.mark.asyncio
    async def test_generate_feedback_with_no_patterns(
        self,
        meta_review_agent,
        sample_research_goal
    ):
        """Test feedback generation with no patterns returns empty feedback."""
        result = await meta_review_agent.generate_feedback(
            patterns=[],
            synthesis_summary="",
            research_goal=sample_research_goal,
            iteration_number=1
        )

        assert result is not None
        assert result['recommendations'] == []
        assert 'No patterns available' in result['synthesis_summary']


class TestResearchOverviewSynthesis:
    """Test research overview synthesis functionality."""

    @pytest.mark.asyncio
    async def test_synthesize_overview_with_hypotheses(
        self,
        meta_review_agent,
        sample_hypothesis,
        sample_research_goal
    ):
        """Test research overview synthesis with valid hypotheses."""
        hypotheses = [sample_hypothesis]

        # Mock BAML function
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Test executive summary"
        mock_overview.research_areas = []
        mock_overview.cross_cutting_themes = ['Theme 1']
        mock_overview.innovation_highlights = ['Innovation 1']
        mock_overview.risk_assessment = "Low risk"
        mock_overview.recommended_next_steps = ['Step 1']

        meta_review_agent.baml_wrapper.synthesize_findings = AsyncMock(
            return_value=mock_overview
        )

        result = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=hypotheses,
            research_goal=sample_research_goal,
            iteration_number=1
        )

        assert result is not None
        assert 'executive_summary' in result
        assert result['executive_summary'] == "Test executive summary"
        assert 'research_areas' in result
        assert 'cross_cutting_themes' in result

        # Verify BAML function was called
        meta_review_agent.baml_wrapper.synthesize_findings.assert_called_once()

        # Verify meta-review count incremented
        assert meta_review_agent._meta_review_count == 1

    @pytest.mark.asyncio
    async def test_synthesize_overview_with_no_hypotheses(
        self,
        meta_review_agent,
        sample_research_goal
    ):
        """Test research overview synthesis with no hypotheses returns empty overview."""
        result = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=[],
            research_goal=sample_research_goal,
            iteration_number=1
        )

        assert result is not None
        assert 'No hypotheses available' in result['executive_summary']
        assert result['research_areas'] == []

    @pytest.mark.asyncio
    async def test_synthesize_overview_with_target_format(
        self,
        meta_review_agent,
        sample_hypothesis,
        sample_research_goal
    ):
        """Test research overview synthesis with target format."""
        hypotheses = [sample_hypothesis]

        # Mock BAML function
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Test executive summary"
        mock_overview.research_areas = []
        mock_overview.cross_cutting_themes = []
        mock_overview.innovation_highlights = []
        mock_overview.risk_assessment = "Low risk"
        mock_overview.recommended_next_steps = []

        meta_review_agent.baml_wrapper.synthesize_findings = AsyncMock(
            return_value=mock_overview
        )

        result = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=hypotheses,
            research_goal=sample_research_goal,
            iteration_number=1,
            target_format="NIH_specific_aims"
        )

        assert result is not None
        assert result['format'] == "NIH_specific_aims"


class TestResearchContactIdentification:
    """Test research contact identification functionality."""

    @pytest.mark.asyncio
    async def test_identify_contacts_with_citations(
        self,
        meta_review_agent,
        sample_hypothesis
    ):
        """Test contact identification with valid citations."""
        overview = {'research_areas': []}
        hypotheses = [sample_hypothesis]

        result = await meta_review_agent.identify_research_contacts(
            research_overview=overview,
            hypotheses=hypotheses
        )

        assert result is not None
        assert len(result) > 0
        assert all('name' in contact for contact in result)
        assert all('contact_priority' in contact for contact in result)

    @pytest.mark.asyncio
    async def test_identify_contacts_without_citations(
        self,
        meta_review_agent
    ):
        """Test contact identification with no citations returns empty list."""
        overview = {'research_areas': []}
        hyp = Hypothesis(
            id=uuid4(),
            summary="Test",
            category=HypothesisCategory.THERAPEUTIC,
            full_description="Description",
            novelty_claim="Novel",
            assumptions=["Assumption 1"],
            experimental_protocol=ExperimentalProtocol(
                objective="Test",
                methodology="Test",
                required_resources=["Resource 1"],
                timeline="6 months",
                success_metrics=["Metric 1"],
                potential_challenges=["Challenge 1"],
                safety_considerations=["Safety 1"]
            ),
            supporting_evidence=[],  # No citations
            confidence_score=0.8,
            generation_method="test",
            reasoning="Test",
            created_at=utcnow()
        )

        result = await meta_review_agent.identify_research_contacts(
            research_overview=overview,
            hypotheses=[hyp]
        )

        assert result == []


class TestStatistics:
    """Test statistics functionality."""

    def test_get_statistics(self, meta_review_agent):
        """Test getting agent statistics."""
        stats = meta_review_agent.get_statistics()

        assert 'meta_review_count' in stats
        assert 'patterns_cached' in stats
        assert 'focus_areas' in stats
        assert stats['meta_review_count'] == 0
        assert stats['patterns_cached'] == 0
