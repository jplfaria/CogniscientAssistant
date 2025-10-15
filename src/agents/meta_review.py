"""Meta-Review Agent - Synthesizes insights from reviews and tournaments.

The Meta-Review Agent analyzes patterns across all system activities, generating
feedback to improve future iterations. It creates comprehensive research overviews
and identifies promising research contacts. This agent enables continuous
self-improvement without requiring back-propagation or fine-tuning.
"""

import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from uuid import uuid4

from src.core.models import Hypothesis, Review, ResearchGoal
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider
from src.llm.baml_wrapper import BAMLWrapper
from src.utils.baml_converters import python_hypothesis_to_baml, python_review_to_baml

logger = logging.getLogger(__name__)


class MetaReviewAgent:
    """Agent responsible for meta-analysis and pattern synthesis.

    Synthesizes insights from all reviews and tournament debates, identifying
    recurring patterns and generating feedback to improve system performance.
    Also produces research overviews and identifies potential collaborators.

    Key responsibilities:
    - Pattern extraction across reviews and tournaments
    - Agent-specific feedback generation
    - Research overview synthesis
    - Research contact identification
    """

    # Default focus areas for pattern extraction
    DEFAULT_FOCUS_AREAS = [
        'methodology',
        'assumptions',
        'themes',
        'evidence_quality',
        'novelty_assessment'
    ]

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        config: Optional[Dict[str, Any]] = None
    ):
        """Initialize MetaReviewAgent with dependencies.

        Args:
            task_queue: Task queue for receiving meta-review tasks
            context_memory: Context memory for accessing reviews and hypotheses
            llm_provider: LLM provider for synthesis operations
            config: Optional configuration parameters
        """
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider

        # Configuration
        config = config or {}
        self.focus_areas = config.get('focus_areas', self.DEFAULT_FOCUS_AREAS)
        self.top_k_hypotheses = config.get('top_k_hypotheses', 20)

        # State tracking
        self._meta_review_count = 0
        self._pattern_cache: Dict[str, Any] = {}

        # Initialize BAML wrapper
        self.baml_wrapper = BAMLWrapper(provider=llm_provider)

        logger.info("MetaReviewAgent initialized")

    async def extract_patterns(
        self,
        hypotheses: List[Hypothesis],
        reviews: List[Review],
        tournament_results: Dict[str, float],
        research_goal: ResearchGoal,
        focus_areas: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Extract patterns from reviews and tournament results.

        Analyzes all reviews and tournament debates to identify recurring patterns,
        common strengths/weaknesses, and systematic issues.

        Args:
            hypotheses: All hypotheses to analyze
            reviews: All reviews to analyze
            tournament_results: Map of hypothesis_id to elo_rating
            research_goal: Original research goal for context
            focus_areas: Optional specific areas to focus on

        Returns:
            Dictionary containing MetaReviewCritique data
        """
        if not hypotheses or not reviews:
            logger.warning("Insufficient data for pattern extraction")
            return self._get_empty_critique()

        focus_areas = focus_areas or self.focus_areas

        logger.info(
            f"Extracting patterns from {len(hypotheses)} hypotheses, "
            f"{len(reviews)} reviews"
        )

        try:
            # Convert hypotheses and reviews to BAML format
            baml_hypotheses = [python_hypothesis_to_baml(h) for h in hypotheses]
            baml_reviews = [python_review_to_baml(r) for r in reviews]

            # Call BAML pattern extraction function
            critique = await self.baml_wrapper.extract_patterns(
                hypotheses=baml_hypotheses,
                reviews=baml_reviews,
                tournament_results=tournament_results,
                focus_areas=focus_areas
            )

            # Convert to dictionary for storage
            critique_dict = self._convert_critique_to_dict(critique)

            # Store in context memory
            await self._store_meta_review(critique_dict, 'pattern_extraction')

            # Update pattern cache
            self._pattern_cache = critique_dict

            logger.info(
                f"Pattern extraction complete: {len(critique_dict.get('common_patterns', []))} patterns identified"
            )

            return critique_dict

        except Exception as e:
            logger.error(f"Failed to extract patterns: {e}")
            return self._get_empty_critique()

    async def generate_feedback(
        self,
        patterns: List[Dict[str, Any]],
        synthesis_summary: str,
        research_goal: ResearchGoal,
        iteration_number: int
    ) -> Dict[str, Any]:
        """Generate actionable feedback based on identified patterns.

        Translates patterns into specific, actionable recommendations for
        improving hypothesis quality in future iterations.

        Args:
            patterns: Patterns identified from extract_patterns
            synthesis_summary: High-level synthesis summary
            research_goal: Original research goal
            iteration_number: Current iteration number

        Returns:
            Dictionary containing ResearchPatterns data
        """
        if not patterns:
            logger.warning("No patterns provided for feedback generation")
            return self._get_empty_feedback()

        logger.info(f"Generating feedback from {len(patterns)} patterns")

        try:
            # Convert patterns to BAML format
            baml_patterns = self._convert_patterns_to_baml(patterns)

            # Call BAML insights generation function
            insights = await self.baml_wrapper.generate_insights(
                patterns=baml_patterns,
                synthesis_summary=synthesis_summary,
                research_goal=research_goal.description,
                iteration_number=iteration_number
            )

            # Convert to dictionary
            feedback_dict = self._convert_insights_to_dict(insights)

            # Store in context memory
            await self._store_meta_review(feedback_dict, 'feedback_generation')

            logger.info(
                f"Feedback generation complete: {len(feedback_dict.get('recommendations', []))} recommendations"
            )

            return feedback_dict

        except Exception as e:
            logger.error(f"Failed to generate feedback: {e}")
            return self._get_empty_feedback()

    async def synthesize_research_overview(
        self,
        top_hypotheses: List[Hypothesis],
        research_goal: ResearchGoal,
        iteration_number: int,
        target_format: Optional[str] = None
    ) -> Dict[str, Any]:
        """Synthesize comprehensive research overview from top hypotheses.

        Organizes hypotheses into coherent research areas, identifies themes,
        and provides strategic recommendations.

        Args:
            top_hypotheses: Top-ranked hypotheses to synthesize
            research_goal: Original research goal
            iteration_number: Current iteration number
            target_format: Optional output format (e.g., "NIH_specific_aims")

        Returns:
            Dictionary containing ResearchOverview data
        """
        if not top_hypotheses:
            logger.warning("No hypotheses provided for overview synthesis")
            return self._get_empty_overview()

        logger.info(f"Synthesizing research overview from {len(top_hypotheses)} hypotheses")

        try:
            # Convert hypotheses to BAML format
            baml_hypotheses = [python_hypothesis_to_baml(h) for h in top_hypotheses]

            # Call BAML synthesis function
            overview = await self.baml_wrapper.synthesize_findings(
                top_hypotheses=baml_hypotheses,
                research_goal=research_goal.description,
                iteration_number=iteration_number
            )

            # Convert to dictionary
            overview_dict = self._convert_overview_to_dict(overview)

            # Apply target format if specified
            if target_format:
                overview_dict['format'] = target_format

            # Store in context memory
            await self._store_meta_review(overview_dict, 'research_overview')

            # Update meta-review count
            self._meta_review_count += 1

            logger.info(
                f"Research overview complete: {len(overview_dict.get('research_areas', []))} areas identified"
            )

            return overview_dict

        except Exception as e:
            logger.error(f"Failed to synthesize research overview: {e}")
            return self._get_empty_overview()

    async def identify_research_contacts(
        self,
        research_overview: Dict[str, Any],
        hypotheses: List[Hypothesis]
    ) -> List[Dict[str, Any]]:
        """Identify relevant research contacts based on literature citations.

        Analyzes literature references to identify domain experts relevant to
        the research hypotheses.

        Args:
            research_overview: Research overview data
            hypotheses: Hypotheses with supporting evidence

        Returns:
            List of research contact dictionaries
        """
        logger.info("Identifying research contacts from literature")

        contacts = []
        author_frequency: Dict[str, int] = {}
        author_publications: Dict[str, List[str]] = {}

        # Collect authors from all citations
        for hyp in hypotheses:
            if not hyp.supporting_evidence:
                continue

            for citation in hyp.supporting_evidence:
                for author in citation.authors:
                    # Count frequency
                    author_frequency[author] = author_frequency.get(author, 0) + 1

                    # Track publications
                    if author not in author_publications:
                        author_publications[author] = []

                    pub_title = citation.title
                    if pub_title not in author_publications[author]:
                        author_publications[author].append(pub_title)

        # Identify high-frequency authors as potential contacts
        # Priority: high (>5 citations), medium (3-5), low (1-2)
        for author, freq in sorted(author_frequency.items(), key=lambda x: x[1], reverse=True):
            priority = 'high' if freq > 5 else 'medium' if freq >= 3 else 'low'

            contact = {
                'name': author,
                'institution': 'Unknown',  # Would require additional lookup
                'expertise_areas': self._infer_expertise(author, hypotheses),
                'relevance_reasoning': f"Cited {freq} times across hypothesis supporting evidence",
                'relevant_publications': author_publications[author][:5],  # Top 5
                'contact_priority': priority
            }

            contacts.append(contact)

            # Limit to top 20 contacts
            if len(contacts) >= 20:
                break

        logger.info(f"Identified {len(contacts)} potential research contacts")

        return contacts

    def _infer_expertise(
        self,
        author: str,
        hypotheses: List[Hypothesis]
    ) -> List[str]:
        """Infer expertise areas from citation contexts.

        Args:
            author: Author name
            hypotheses: Hypotheses containing author's citations

        Returns:
            List of inferred expertise areas
        """
        expertise_areas = set()

        for hyp in hypotheses:
            if not hyp.supporting_evidence:
                continue

            for citation in hyp.supporting_evidence:
                if author in citation.authors:
                    # Use hypothesis category as expertise indicator
                    expertise_areas.add(hyp.category.value)

        return list(expertise_areas)

    def _convert_critique_to_dict(self, critique) -> Dict[str, Any]:
        """Convert BAML MetaReviewCritique to dictionary.

        Args:
            critique: BAML MetaReviewCritique object

        Returns:
            Dictionary representation
        """
        return {
            'synthesis_summary': critique.synthesis_summary,
            'common_patterns': [
                {
                    'pattern_type': p.pattern_type,
                    'frequency': p.frequency,
                    'description': p.description,
                    'impact_on_quality': p.impact_on_quality,
                    'examples': p.examples
                }
                for p in critique.common_patterns
            ],
            'agent_specific_feedback': {
                'generation_agent': {
                    'strengths': critique.agent_specific_feedback.generation_agent.strengths,
                    'improvement_areas': critique.agent_specific_feedback.generation_agent.improvement_areas,
                    'specific_recommendations': critique.agent_specific_feedback.generation_agent.specific_recommendations
                },
                'reflection_agent': {
                    'strengths': critique.agent_specific_feedback.reflection_agent.strengths,
                    'improvement_areas': critique.agent_specific_feedback.reflection_agent.improvement_areas,
                    'specific_recommendations': critique.agent_specific_feedback.reflection_agent.specific_recommendations
                },
                'ranking_agent': {
                    'strengths': critique.agent_specific_feedback.ranking_agent.strengths,
                    'improvement_areas': critique.agent_specific_feedback.ranking_agent.improvement_areas,
                    'specific_recommendations': critique.agent_specific_feedback.ranking_agent.specific_recommendations
                },
                'evolution_agent': {
                    'strengths': critique.agent_specific_feedback.evolution_agent.strengths,
                    'improvement_areas': critique.agent_specific_feedback.evolution_agent.improvement_areas,
                    'specific_recommendations': critique.agent_specific_feedback.evolution_agent.specific_recommendations
                }
            },
            'iteration_improvements': {
                'metrics_comparison': {
                    'previous_iteration_metrics': critique.iteration_improvements.metrics_comparison.previous_iteration_metrics,
                    'current_iteration_metrics': critique.iteration_improvements.metrics_comparison.current_iteration_metrics,
                    'improvements': critique.iteration_improvements.metrics_comparison.improvements,
                    'regressions': critique.iteration_improvements.metrics_comparison.regressions
                },
                'progress_indicators': critique.iteration_improvements.progress_indicators,
                'next_iteration_priorities': critique.iteration_improvements.next_iteration_priorities
            }
        }

    def _convert_insights_to_dict(self, insights) -> Dict[str, Any]:
        """Convert BAML ResearchPatterns to dictionary.

        Args:
            insights: BAML ResearchPatterns object

        Returns:
            Dictionary representation
        """
        return {
            'identified_patterns': insights.identified_patterns,
            'common_strengths': insights.common_strengths,
            'common_weaknesses': insights.common_weaknesses,
            'emerging_themes': insights.emerging_themes,
            'recommendations': insights.recommendations,
            'synthesis_summary': insights.synthesis_summary
        }

    def _convert_overview_to_dict(self, overview) -> Dict[str, Any]:
        """Convert BAML ResearchOverview to dictionary.

        Args:
            overview: BAML ResearchOverview object

        Returns:
            Dictionary representation
        """
        return {
            'executive_summary': overview.executive_summary,
            'research_areas': [
                {
                    'area_title': area.area_title,
                    'importance_justification': area.importance_justification,
                    'key_hypotheses': area.key_hypotheses,
                    'proposed_experiments': [
                        {
                            'experiment_description': exp.experiment_description,
                            'expected_outcomes': exp.expected_outcomes,
                            'resource_requirements': exp.resource_requirements
                        }
                        for exp in area.proposed_experiments
                    ],
                    'related_literature': [
                        {
                            'authors': lit.authors,
                            'title': lit.title,
                            'journal': getattr(lit, 'journal', None),
                            'year': lit.year,
                            'doi': getattr(lit, 'doi', None),
                            'url': getattr(lit, 'url', None)
                        }
                        for lit in area.related_literature
                    ]
                }
                for area in overview.research_areas
            ],
            'cross_cutting_themes': overview.cross_cutting_themes,
            'innovation_highlights': overview.innovation_highlights,
            'risk_assessment': overview.risk_assessment,
            'recommended_next_steps': overview.recommended_next_steps
        }

    def _convert_patterns_to_baml(self, patterns: List[Dict[str, Any]]) -> List[Any]:
        """Convert pattern dictionaries to BAML CommonPattern objects.

        Args:
            patterns: List of pattern dictionaries

        Returns:
            List of BAML CommonPattern objects
        """
        # Import BAML types
        from baml_client.types import CommonPattern

        baml_patterns = []
        for p in patterns:
            pattern = CommonPattern(
                pattern_type=p.get('pattern_type', 'unknown'),
                frequency=p.get('frequency', 0),
                description=p.get('description', ''),
                impact_on_quality=p.get('impact_on_quality', 'unknown'),
                examples=p.get('examples', [])
            )
            baml_patterns.append(pattern)

        return baml_patterns

    def _get_empty_critique(self) -> Dict[str, Any]:
        """Get empty critique structure.

        Returns:
            Empty MetaReviewCritique dictionary
        """
        return {
            'synthesis_summary': 'Insufficient data for pattern extraction',
            'common_patterns': [],
            'agent_specific_feedback': {
                'generation_agent': {'strengths': [], 'improvement_areas': [], 'specific_recommendations': []},
                'reflection_agent': {'strengths': [], 'improvement_areas': [], 'specific_recommendations': []},
                'ranking_agent': {'strengths': [], 'improvement_areas': [], 'specific_recommendations': []},
                'evolution_agent': {'strengths': [], 'improvement_areas': [], 'specific_recommendations': []}
            },
            'iteration_improvements': {
                'metrics_comparison': {
                    'previous_iteration_metrics': {},
                    'current_iteration_metrics': {},
                    'improvements': [],
                    'regressions': []
                },
                'progress_indicators': [],
                'next_iteration_priorities': []
            }
        }

    def _get_empty_feedback(self) -> Dict[str, Any]:
        """Get empty feedback structure.

        Returns:
            Empty ResearchPatterns dictionary
        """
        return {
            'identified_patterns': [],
            'common_strengths': [],
            'common_weaknesses': [],
            'emerging_themes': [],
            'recommendations': [],
            'synthesis_summary': 'No patterns available for feedback generation'
        }

    def _get_empty_overview(self) -> Dict[str, Any]:
        """Get empty overview structure.

        Returns:
            Empty ResearchOverview dictionary
        """
        return {
            'executive_summary': 'No hypotheses available for synthesis',
            'research_areas': [],
            'cross_cutting_themes': [],
            'innovation_highlights': [],
            'risk_assessment': 'No data available',
            'recommended_next_steps': []
        }

    async def _store_meta_review(
        self,
        meta_review_data: Dict[str, Any],
        review_type: str
    ) -> None:
        """Store meta-review in context memory.

        Args:
            meta_review_data: Meta-review data to store
            review_type: Type of meta-review (pattern_extraction, feedback_generation, research_overview)
        """
        try:
            # Get existing meta-reviews
            existing = await self.context_memory.get('meta_reviews') or []

            # Add new meta-review
            meta_review_entry = {
                'id': str(uuid4()),
                'review_type': review_type,
                'data': meta_review_data,
                'created_at': datetime.utcnow().isoformat(),
                'iteration_number': self._meta_review_count
            }

            existing.append(meta_review_entry)

            # Store updated list
            await self.context_memory.set('meta_reviews', existing)

            logger.debug(f"Stored {review_type} meta-review")

        except Exception as e:
            logger.error(f"Failed to store meta-review: {e}")

    def get_statistics(self) -> Dict[str, Any]:
        """Get meta-review agent statistics.

        Returns:
            Dictionary with usage statistics
        """
        return {
            'meta_review_count': self._meta_review_count,
            'patterns_cached': len(self._pattern_cache),
            'focus_areas': self.focus_areas
        }
