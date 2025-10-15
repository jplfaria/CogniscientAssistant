"""Phase 15 Integration Tests: Meta-Review Agent.

Tests the MetaReviewAgent's synthesis and pattern extraction capabilities including:
- Meta-review synthesis
- Pattern extraction from reviews and hypotheses
- Research overview generation
- Research contact identification
- Agent-specific feedback generation
- Cross-hypothesis insights
"""

import pytest
import asyncio
from uuid import uuid4
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime

from src.agents.meta_review import MetaReviewAgent
from src.core.models import (
    Hypothesis, HypothesisCategory, ExperimentalProtocol,
    Review, ReviewType, ReviewScores, Citation, ResearchGoal, utcnow
)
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
    memory = ContextMemory(tmp_path / "context")
    await memory.initialize()
    return memory


@pytest.fixture
def llm_provider():
    """Create mock LLM provider."""
    return MockLLMProvider()


@pytest.fixture
def meta_review_agent(task_queue, context_memory, llm_provider):
    """Create MetaReviewAgent instance."""
    return MetaReviewAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )


@pytest.fixture
def research_goal():
    """Create sample research goal."""
    return ResearchGoal(
        description="Find novel therapeutic targets for liver fibrosis",
        constraints=["ethical", "feasible"]
    )


@pytest.fixture
def sample_hypotheses():
    """Create multiple sample hypotheses for testing."""
    hypotheses = []

    for i in range(5):
        hyp = Hypothesis(
            id=uuid4(),
            summary=f"Test hypothesis {i+1} about drug resistance mechanisms",
            full_description=f"This hypothesis explores mechanism {i+1} of drug resistance.",
            category=HypothesisCategory.MECHANISTIC,
            novelty_claim=f"Novel approach {i+1}",
            assumptions=[
                f"Assumption {i+1}.1",
                f"Assumption {i+1}.2"
            ],
            experimental_protocol=ExperimentalProtocol(
                objective=f"Identify mechanism {i+1}",
                methodology=f"Genomic analysis {i+1}",
                required_resources=["Equipment", "Data"],
                timeline="12 months",
                success_metrics=["Metric 1", "Metric 2"],
                potential_challenges=["Challenge 1"],
                safety_considerations=["Safety 1"]
            ),
            supporting_evidence=[
                Citation(
                    authors=["Smith, J.", f"Author{i}, A."],
                    title=f"Research paper {i+1}",
                    journal="Nature",
                    year=2024,
                    doi=f"10.1234/test.{i+1}"
                )
            ],
            confidence_score=0.7 + i * 0.05,
            generation_method="literature_based",
            reasoning=f"Based on research {i+1}",
            created_at=utcnow()
        )
        hypotheses.append(hyp)

    return hypotheses


@pytest.fixture
def sample_reviews(sample_hypotheses):
    """Create multiple sample reviews for testing."""
    reviews = []

    for i, hyp in enumerate(sample_hypotheses):
        review = Review(
            id=uuid4(),
            hypothesis_id=hyp.id,
            reviewer_agent_id="reflection_agent",
            review_type=ReviewType.FULL,
            decision="accept" if i % 2 == 0 else "revise",
            scores=ReviewScores(
                correctness=0.8 + i * 0.02,
                quality=0.75 + i * 0.03,
                novelty=0.7 + i * 0.04,
                safety=0.85,
                feasibility=0.8
            ),
            narrative_feedback=f"Review feedback for hypothesis {i+1}",
            key_strengths=[f"Strength {i+1}.1", f"Strength {i+1}.2"],
            key_weaknesses=[f"Weakness {i+1}.1"],
            improvement_suggestions=[f"Suggestion {i+1}.1", f"Suggestion {i+1}.2"],
            confidence_level="high",
            created_at=utcnow()
        )
        reviews.append(review)

    return reviews


@pytest.mark.asyncio
class TestMetaReviewSynthesis:
    """Tests for meta-review synthesis (must_pass)."""

    async def test_full_research_cycle(
        self,
        meta_review_agent,
        sample_hypotheses,
        sample_reviews,
        research_goal
    ):
        """Test full research cycle with meta-review synthesis."""
        # Store hypotheses and reviews in context memory
        await meta_review_agent.context_memory.set('hypotheses', [
            {
                'id': str(h.id),
                'summary': h.summary,
                'category': h.category.value,
                'elo_rating': 1200 + i * 50
            }
            for i, h in enumerate(sample_hypotheses)
        ])

        # Mock BAML synthesis function
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Comprehensive research overview of liver fibrosis targets"
        mock_overview.research_areas = [
            MagicMock(
                area_title="Epigenetic modulation",
                importance_justification="Critical for reversibility",
                key_hypotheses=["hyp1", "hyp2"],
                proposed_experiments=[
                    MagicMock(
                        experiment_description="Test HDAC inhibitors",
                        expected_outcomes="50% reduction in fibrosis markers",
                        resource_requirements="Cell lines, compounds, 6 months"
                    )
                ],
                related_literature=[
                    MagicMock(
                        authors=["Smith, J"],
                        title="HDAC in fibrosis",
                        journal="Hepatology",
                        year=2024,
                        doi="10.1002/test",
                        url="https://example.com"
                    )
                ]
            )
        ]
        mock_overview.cross_cutting_themes = [
            "Cellular plasticity",
            "Reversibility approaches"
        ]
        mock_overview.innovation_highlights = [
            "Novel HDAC6 targeting",
            "Stellate cell reprogramming"
        ]
        mock_overview.risk_assessment = "Primary risks include off-target effects"
        mock_overview.recommended_next_steps = [
            "Validate top targets",
            "Establish organoid models"
        ]

        meta_review_agent.baml_wrapper.synthesize_findings = AsyncMock(
            return_value=mock_overview
        )

        # Execute full research cycle
        overview = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=sample_hypotheses,
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify overview structure
        assert 'executive_summary' in overview
        assert 'research_areas' in overview
        assert len(overview['research_areas']) == 1
        assert 'cross_cutting_themes' in overview
        assert len(overview['cross_cutting_themes']) == 2
        assert 'innovation_highlights' in overview
        assert 'risk_assessment' in overview
        assert 'recommended_next_steps' in overview

        # Verify BAML was called correctly
        meta_review_agent.baml_wrapper.synthesize_findings.assert_called_once()

        # Verify storage in context memory
        meta_reviews = await meta_review_agent.context_memory.get('meta_reviews')
        assert meta_reviews is not None
        assert len(meta_reviews) > 0

    async def test_meta_review_synthesis(
        self,
        meta_review_agent,
        sample_hypotheses,
        sample_reviews,
        research_goal
    ):
        """Test meta-review synthesis functionality."""
        # Mock BAML synthesis
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Research synthesis"
        mock_overview.research_areas = []
        mock_overview.cross_cutting_themes = ["Theme 1"]
        mock_overview.innovation_highlights = ["Innovation 1"]
        mock_overview.risk_assessment = "Risk assessment"
        mock_overview.recommended_next_steps = ["Next step 1"]

        meta_review_agent.baml_wrapper.synthesize_findings = AsyncMock(
            return_value=mock_overview
        )

        # Execute synthesis
        overview = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=sample_hypotheses[:3],
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify synthesis
        assert overview['executive_summary'] == "Research synthesis"
        assert len(overview['cross_cutting_themes']) == 1
        assert overview['cross_cutting_themes'][0] == "Theme 1"


@pytest.mark.asyncio
class TestPatternExtraction:
    """Tests for pattern extraction (must_pass)."""

    async def test_pattern_extraction(
        self,
        meta_review_agent,
        sample_hypotheses,
        sample_reviews,
        research_goal
    ):
        """Test pattern extraction from reviews and hypotheses."""
        # Mock BAML pattern extraction
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Pattern analysis complete"
        mock_critique.common_patterns = [
            MagicMock(
                pattern_type="methodology_gap",
                frequency=3,
                description="Missing quantitative metrics",
                impact_on_quality="high",
                examples=["hyp1", "hyp2", "hyp3"]
            )
        ]

        # Mock agent feedback structure
        mock_agent_feedback = MagicMock()
        mock_agent_feedback.generation_agent = MagicMock()
        mock_agent_feedback.generation_agent.strengths = ["Good grounding"]
        mock_agent_feedback.generation_agent.improvement_areas = ["Add metrics"]
        mock_agent_feedback.generation_agent.specific_recommendations = ["Use template"]

        mock_agent_feedback.reflection_agent = MagicMock()
        mock_agent_feedback.reflection_agent.strengths = ["Thorough"]
        mock_agent_feedback.reflection_agent.improvement_areas = ["Safety checks"]
        mock_agent_feedback.reflection_agent.specific_recommendations = ["Add checklist"]

        mock_agent_feedback.ranking_agent = MagicMock()
        mock_agent_feedback.ranking_agent.strengths = ["Fair pairing"]
        mock_agent_feedback.ranking_agent.improvement_areas = ["Debate quality"]
        mock_agent_feedback.ranking_agent.specific_recommendations = ["Structure prompts"]

        mock_agent_feedback.evolution_agent = MagicMock()
        mock_agent_feedback.evolution_agent.strengths = ["Good refinement"]
        mock_agent_feedback.evolution_agent.improvement_areas = ["Combination verbose"]
        mock_agent_feedback.evolution_agent.specific_recommendations = ["Add constraints"]

        mock_critique.agent_specific_feedback = mock_agent_feedback

        # Mock iteration improvements
        mock_improvements = MagicMock()
        mock_improvements.metrics_comparison = MagicMock()
        mock_improvements.metrics_comparison.previous_iteration_metrics = {}
        mock_improvements.metrics_comparison.current_iteration_metrics = {}
        mock_improvements.metrics_comparison.improvements = ["Better correctness"]
        mock_improvements.metrics_comparison.regressions = []
        mock_improvements.progress_indicators = ["Faster convergence"]
        mock_improvements.next_iteration_priorities = ["Improve feasibility"]

        mock_critique.iteration_improvements = mock_improvements

        meta_review_agent.baml_wrapper.extract_patterns = AsyncMock(
            return_value=mock_critique
        )

        # Execute pattern extraction
        tournament_results = {str(h.id): 1200.0 + i * 50 for i, h in enumerate(sample_hypotheses)}

        patterns = await meta_review_agent.extract_patterns(
            hypotheses=sample_hypotheses,
            reviews=sample_reviews,
            tournament_results=tournament_results,
            research_goal=research_goal
        )

        # Verify pattern structure
        assert 'synthesis_summary' in patterns
        assert patterns['synthesis_summary'] == "Pattern analysis complete"
        assert 'common_patterns' in patterns
        assert len(patterns['common_patterns']) == 1
        assert patterns['common_patterns'][0]['pattern_type'] == "methodology_gap"
        assert patterns['common_patterns'][0]['frequency'] == 3
        assert 'agent_specific_feedback' in patterns
        assert 'generation_agent' in patterns['agent_specific_feedback']

        # Verify BAML was called
        meta_review_agent.baml_wrapper.extract_patterns.assert_called_once()

    async def test_pattern_extraction_with_focus_areas(
        self,
        meta_review_agent,
        sample_hypotheses,
        sample_reviews,
        research_goal
    ):
        """Test pattern extraction with custom focus areas."""
        # Mock BAML response
        mock_critique = MagicMock()
        mock_critique.synthesis_summary = "Focused analysis"
        mock_critique.common_patterns = []
        mock_critique.agent_specific_feedback = MagicMock()

        # Set up nested mock structure
        for agent in ['generation_agent', 'reflection_agent', 'ranking_agent', 'evolution_agent']:
            agent_mock = MagicMock()
            agent_mock.strengths = []
            agent_mock.improvement_areas = []
            agent_mock.specific_recommendations = []
            setattr(mock_critique.agent_specific_feedback, agent, agent_mock)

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

        # Execute with custom focus areas
        patterns = await meta_review_agent.extract_patterns(
            hypotheses=sample_hypotheses,
            reviews=sample_reviews,
            tournament_results={},
            research_goal=research_goal,
            focus_areas=["assumptions", "evidence_quality"]
        )

        # Verify custom focus areas were used
        call_kwargs = meta_review_agent.baml_wrapper.extract_patterns.call_args.kwargs
        assert call_kwargs['focus_areas'] == ["assumptions", "evidence_quality"]


@pytest.mark.asyncio
class TestFeedbackGeneration:
    """Tests for feedback generation."""

    async def test_generate_feedback(
        self,
        meta_review_agent,
        research_goal
    ):
        """Test feedback generation from patterns."""
        # Mock BAML insights generation
        mock_insights = MagicMock()
        mock_insights.identified_patterns = [
            "Strong mechanistic reasoning",
            "Weak experimental protocols"
        ]
        mock_insights.common_strengths = [
            "Good literature grounding",
            "Creative approaches"
        ]
        mock_insights.common_weaknesses = [
            "Missing metrics",
            "Vague timelines"
        ]
        mock_insights.emerging_themes = [
            "Epigenetic approaches",
            "Reversibility focus"
        ]
        mock_insights.recommendations = [
            "Add metric templates",
            "Standardize safety checks",
            "Improve resource estimates"
        ]
        mock_insights.synthesis_summary = "Overall feedback synthesis"

        meta_review_agent.baml_wrapper.generate_insights = AsyncMock(
            return_value=mock_insights
        )

        # Execute feedback generation
        patterns = [
            {
                'pattern_type': 'methodology_gap',
                'frequency': 5,
                'description': 'Missing quantitative metrics',
                'impact_on_quality': 'high',
                'examples': ['hyp1', 'hyp2']
            }
        ]

        feedback = await meta_review_agent.generate_feedback(
            patterns=patterns,
            synthesis_summary="Test summary",
            research_goal=research_goal,
            iteration_number=1
        )

        # Verify feedback structure
        assert 'identified_patterns' in feedback
        assert len(feedback['identified_patterns']) == 2
        assert 'common_strengths' in feedback
        assert len(feedback['common_strengths']) == 2
        assert 'common_weaknesses' in feedback
        assert len(feedback['common_weaknesses']) == 2
        assert 'emerging_themes' in feedback
        assert len(feedback['emerging_themes']) == 2
        assert 'recommendations' in feedback
        assert len(feedback['recommendations']) == 3
        assert 'synthesis_summary' in feedback

        # Verify BAML was called
        meta_review_agent.baml_wrapper.generate_insights.assert_called_once()


@pytest.mark.asyncio
class TestResearchContactIdentification:
    """Tests for research contact identification."""

    async def test_identify_research_contacts(
        self,
        meta_review_agent,
        sample_hypotheses
    ):
        """Test research contact identification from literature."""
        # Execute contact identification
        research_overview = {
            'executive_summary': 'Test overview',
            'research_areas': []
        }

        contacts = await meta_review_agent.identify_research_contacts(
            research_overview=research_overview,
            hypotheses=sample_hypotheses
        )

        # Verify contacts were identified
        assert isinstance(contacts, list)

        # Should have identified authors from supporting evidence
        if len(contacts) > 0:
            contact = contacts[0]
            assert 'name' in contact
            assert 'institution' in contact
            assert 'expertise_areas' in contact
            assert 'relevance_reasoning' in contact
            assert 'relevant_publications' in contact
            assert 'contact_priority' in contact
            assert contact['contact_priority'] in ['high', 'medium', 'low']

    async def test_contact_priority_classification(
        self,
        meta_review_agent,
        sample_hypotheses
    ):
        """Test that contacts are prioritized correctly."""
        # Create hypotheses with duplicate authors
        enhanced_hyps = []
        for i in range(10):
            hyp = Hypothesis(
                id=uuid4(),
                summary=f"Hypothesis {i}",
                full_description="Description",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim="Novel",
                assumptions=["Assumption 1"],
                experimental_protocol=ExperimentalProtocol(
                    objective="Objective",
                    methodology="Methodology",
                    required_resources=["Resource"],
                    timeline="12 months",
                    success_metrics=["Metric"],
                    potential_challenges=["Challenge"],
                    safety_considerations=["Safety"]
                ),
                supporting_evidence=[
                    Citation(
                        authors=["FrequentAuthor, A.", f"OtherAuthor{i}, B."],
                        title=f"Paper {i}",
                        journal="Journal",
                        year=2024,
                        doi=f"10.1234/{i}"
                    )
                ],
                confidence_score=0.8,
                generation_method="test",
                created_at=utcnow()
            )
            enhanced_hyps.append(hyp)

        # Execute contact identification
        contacts = await meta_review_agent.identify_research_contacts(
            research_overview={'executive_summary': 'Test'},
            hypotheses=enhanced_hyps
        )

        # Verify high-frequency author is prioritized
        if len(contacts) > 0:
            # First contact should be the most frequent author
            assert contacts[0]['name'] == "FrequentAuthor, A."
            assert contacts[0]['contact_priority'] == 'high'


@pytest.mark.asyncio
class TestEdgeCases:
    """Tests for edge cases and error handling."""

    async def test_empty_hypotheses_pattern_extraction(
        self,
        meta_review_agent,
        research_goal
    ):
        """Test pattern extraction with empty hypothesis list."""
        patterns = await meta_review_agent.extract_patterns(
            hypotheses=[],
            reviews=[],
            tournament_results={},
            research_goal=research_goal
        )

        # Should return empty critique structure
        assert patterns['synthesis_summary'] == 'Insufficient data for pattern extraction'
        assert len(patterns['common_patterns']) == 0

    async def test_empty_hypotheses_synthesis(
        self,
        meta_review_agent,
        research_goal
    ):
        """Test synthesis with empty hypothesis list."""
        overview = await meta_review_agent.synthesize_research_overview(
            top_hypotheses=[],
            research_goal=research_goal,
            iteration_number=1
        )

        # Should return empty overview structure
        assert overview['executive_summary'] == 'No hypotheses available for synthesis'
        assert len(overview['research_areas']) == 0

    async def test_empty_patterns_feedback(
        self,
        meta_review_agent,
        research_goal
    ):
        """Test feedback generation with empty patterns."""
        feedback = await meta_review_agent.generate_feedback(
            patterns=[],
            synthesis_summary="Test",
            research_goal=research_goal,
            iteration_number=1
        )

        # Should return empty feedback structure
        assert feedback['synthesis_summary'] == 'No patterns available for feedback generation'
        assert len(feedback['recommendations']) == 0


@pytest.mark.asyncio
class TestStatisticsTracking:
    """Tests for statistics tracking."""

    async def test_statistics_tracking(
        self,
        meta_review_agent,
        sample_hypotheses,
        research_goal
    ):
        """Test that meta-review statistics are tracked correctly."""
        # Mock BAML synthesis
        mock_overview = MagicMock()
        mock_overview.executive_summary = "Summary"
        mock_overview.research_areas = []
        mock_overview.cross_cutting_themes = []
        mock_overview.innovation_highlights = []
        mock_overview.risk_assessment = "Risk"
        mock_overview.recommended_next_steps = []

        meta_review_agent.baml_wrapper.synthesize_findings = AsyncMock(
            return_value=mock_overview
        )

        # Get initial statistics
        initial_stats = meta_review_agent.get_statistics()
        assert initial_stats['meta_review_count'] == 0

        # Execute synthesis
        await meta_review_agent.synthesize_research_overview(
            top_hypotheses=sample_hypotheses,
            research_goal=research_goal,
            iteration_number=1
        )

        # Check updated statistics
        updated_stats = meta_review_agent.get_statistics()
        assert updated_stats['meta_review_count'] == 1
        assert 'focus_areas' in updated_stats
