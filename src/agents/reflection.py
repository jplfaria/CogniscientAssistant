"""Reflection Agent - Critically reviews and evaluates hypotheses.

The Reflection Agent simulates the role of a scientific peer reviewer, examining
hypotheses for correctness, quality, novelty, and safety through six distinct
review types: initial, full, deep verification, observation, simulation, and tournament.
"""

import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from uuid import uuid4

from src.core.models import (
    Hypothesis,
    Review,
    ReviewType,
    ReviewDecision,
    ReviewScores,
    AssumptionDecomposition,
    SimulationResults,
    FailurePoint,
    Citation,
    utcnow
)
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider
from src.llm.baml_wrapper import BAMLWrapper

logger = logging.getLogger(__name__)


class ReflectionAgent:
    """Agent responsible for reviewing and evaluating scientific hypotheses.

    Implements six distinct review types with varying depth and focus:
    - Initial: Quick filter without external tools
    - Full: Comprehensive evaluation with literature search
    - Deep Verification: Assumption decomposition and analysis
    - Observation: Explanatory power assessment
    - Simulation: Mechanism validation and failure point identification
    - Tournament: Adaptive refinement based on previous patterns
    """

    # Standard evaluation criteria for all reviews
    DEFAULT_CRITERIA = [
        'correctness',
        'quality',
        'novelty',
        'safety',
        'feasibility'
    ]

    # Time limits for each review type (seconds)
    TIME_LIMITS = {
        ReviewType.INITIAL: 60,
        ReviewType.FULL: 300,
        ReviewType.DEEP_VERIFICATION: 600,
        ReviewType.OBSERVATION: 240,
        ReviewType.SIMULATION: 300,
        ReviewType.TOURNAMENT: 180
    }

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        config: Optional[Dict[str, Any]] = None
    ):
        """Initialize ReflectionAgent with dependencies.

        Args:
            task_queue: Task queue for receiving review tasks
            context_memory: Context memory for storing/retrieving reviews
            llm_provider: LLM provider for review operations
            config: Optional configuration parameters
        """
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider

        # Configuration
        config = config or {}
        self.confidence_threshold = config.get('confidence_threshold', 0.7)
        self.enable_literature_search = config.get('enable_literature_search', False)

        # State tracking
        self._review_count = 0
        self._review_type_counts = {
            review_type: 0 for review_type in ReviewType
        }

        # Initialize BAML wrapper
        self.baml_wrapper = BAMLWrapper(provider=llm_provider)

        logger.info("ReflectionAgent initialized")

    async def review_hypothesis(
        self,
        hypothesis: Hypothesis,
        review_type: ReviewType,
        evaluation_criteria: Optional[List[str]] = None,
        literature_enabled: bool = False,
        tournament_context: Optional[str] = None
    ) -> Review:
        """Review a hypothesis using the specified review type.

        Args:
            hypothesis: The hypothesis to review
            review_type: Type of review to perform
            evaluation_criteria: Specific criteria to evaluate (uses DEFAULT_CRITERIA if None)
            literature_enabled: Whether literature search is available (for full reviews)
            tournament_context: Optional context from tournament (for tournament reviews)

        Returns:
            Review with detailed assessment

        Raises:
            ValueError: If review type is invalid
            RuntimeError: If review fails after retries
        """
        evaluation_criteria = evaluation_criteria or self.DEFAULT_CRITERIA.copy()

        # Route to appropriate review method based on type
        if review_type == ReviewType.INITIAL:
            review = await self.perform_initial_review(hypothesis, evaluation_criteria)
        elif review_type == ReviewType.FULL:
            review = await self.perform_full_review(hypothesis, evaluation_criteria, literature_enabled)
        elif review_type == ReviewType.DEEP_VERIFICATION:
            review = await self.perform_deep_verification(hypothesis, evaluation_criteria)
        elif review_type == ReviewType.OBSERVATION:
            review = await self.perform_observation_review(hypothesis, evaluation_criteria)
        elif review_type == ReviewType.SIMULATION:
            review = await self.perform_simulation_review(hypothesis, evaluation_criteria)
        elif review_type == ReviewType.TOURNAMENT:
            review = await self.perform_tournament_review(hypothesis, evaluation_criteria, tournament_context)
        else:
            raise ValueError(f"Invalid review type: {review_type}")

        # Update counters
        self._review_count += 1
        self._review_type_counts[review_type] += 1

        # Store in context memory
        await self._store_review(review)

        return review

    async def perform_initial_review(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str]
    ) -> Review:
        """Perform initial review without external tools (quick filter).

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against

        Returns:
            Initial review with basic assessment
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateReview function
            baml_review = await self.baml_wrapper.generate_review(
                hypothesis=baml_hypothesis,
                review_type='initial',  # String for BAML
                evaluation_criteria=evaluation_criteria,
                literature_enabled=False,  # Initial review doesn't use literature
                tournament_context=None
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.INITIAL)

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Initial review completed for hypothesis {hypothesis.id}: {review.decision}")
            return review

        except Exception as e:
            logger.error(f"Failed to perform initial review: {e}")
            raise RuntimeError(f"Initial review failed: {e}")

    async def perform_full_review(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str],
        literature_enabled: bool = False
    ) -> Review:
        """Perform full review with comprehensive evaluation.

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against
            literature_enabled: Whether literature search is available

        Returns:
            Full review with detailed assessment
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateReview function
            baml_review = await self.baml_wrapper.generate_review(
                hypothesis=baml_hypothesis,
                review_type='full',  # String for BAML
                evaluation_criteria=evaluation_criteria,
                literature_enabled=literature_enabled,
                tournament_context=None
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.FULL)

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Full review completed for hypothesis {hypothesis.id}: {review.decision}")
            return review

        except Exception as e:
            logger.error(f"Failed to perform full review: {e}")
            raise RuntimeError(f"Full review failed: {e}")

    async def perform_deep_verification(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str]
    ) -> Review:
        """Perform deep verification review with assumption decomposition.

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against

        Returns:
            Review with assumption decomposition analysis
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateCritique function for deep analysis
            baml_review = await self.baml_wrapper.generate_critique(
                hypothesis=baml_hypothesis,
                critique_type='deep_verification',  # String for BAML
                evaluation_criteria=evaluation_criteria
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.DEEP_VERIFICATION)

            # Ensure assumption decomposition is present
            if not review.assumption_decomposition:
                # Create basic decomposition from hypothesis assumptions
                review.assumption_decomposition = [
                    AssumptionDecomposition(
                        assumption=assumption,
                        validity="questionable",
                        evidence="Needs detailed verification",
                        criticality="fundamental"
                    )
                    for assumption in hypothesis.assumptions[:3]  # Limit to first 3
                ]

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Deep verification completed for hypothesis {hypothesis.id}: {len(review.assumption_decomposition or [])} assumptions analyzed")
            return review

        except Exception as e:
            logger.error(f"Failed to perform deep verification: {e}")
            raise RuntimeError(f"Deep verification failed: {e}")

    async def perform_observation_review(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str]
    ) -> Review:
        """Perform observation review assessing explanatory power.

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against

        Returns:
            Review focused on explaining existing observations
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateReview function with observation focus
            baml_review = await self.baml_wrapper.generate_review(
                hypothesis=baml_hypothesis,
                review_type='observation',  # String for BAML
                evaluation_criteria=evaluation_criteria,
                literature_enabled=self.enable_literature_search,
                tournament_context=None
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.OBSERVATION)

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Observation review completed for hypothesis {hypothesis.id}")
            return review

        except Exception as e:
            logger.error(f"Failed to perform observation review: {e}")
            raise RuntimeError(f"Observation review failed: {e}")

    async def perform_simulation_review(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str]
    ) -> Review:
        """Perform simulation review with mechanism validation.

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against

        Returns:
            Review with simulation results and failure point analysis
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateCritique function for simulation
            baml_review = await self.baml_wrapper.generate_critique(
                hypothesis=baml_hypothesis,
                critique_type='simulation',  # String for BAML
                evaluation_criteria=evaluation_criteria
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.SIMULATION)

            # Ensure simulation results are present
            if not review.simulation_results:
                # Create basic simulation from experimental protocol
                protocol = hypothesis.experimental_protocol
                review.simulation_results = SimulationResults(
                    mechanism_steps=[
                        "Step 1: " + protocol.objective,
                        "Step 2: Execute methodology",
                        "Step 3: Measure outcomes",
                        "Step 4: Analyze results"
                    ],
                    failure_points=[
                        FailurePoint(
                            step="Step 2: Execute methodology",
                            probability=0.3,
                            impact="Methodology execution may face technical challenges"
                        )
                    ],
                    predicted_outcomes=protocol.success_metrics[:3]  # Use first 3 metrics
                )

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Simulation review completed for hypothesis {hypothesis.id}: {len(review.simulation_results.failure_points)} failure points identified")
            return review

        except Exception as e:
            logger.error(f"Failed to perform simulation review: {e}")
            raise RuntimeError(f"Simulation review failed: {e}")

    async def perform_tournament_review(
        self,
        hypothesis: Hypothesis,
        evaluation_criteria: List[str],
        tournament_context: Optional[str] = None
    ) -> Review:
        """Perform tournament review with adaptive refinement.

        Args:
            hypothesis: Hypothesis to review
            evaluation_criteria: Criteria to evaluate against
            tournament_context: Optional context from previous tournaments

        Returns:
            Review adapted based on tournament patterns
        """
        start_time = datetime.now()

        try:
            # Convert our Hypothesis to BAML Hypothesis format
            baml_hypothesis = self._convert_to_baml_hypothesis(hypothesis)

            # Call BAML GenerateReview function with tournament context
            baml_review = await self.baml_wrapper.generate_review(
                hypothesis=baml_hypothesis,
                review_type='tournament',  # String for BAML
                evaluation_criteria=evaluation_criteria,
                literature_enabled=False,  # Tournament review focuses on known patterns
                tournament_context=tournament_context
            )

            # Convert BAML review to our Review model
            review = self._convert_from_baml_review(baml_review, hypothesis.id, ReviewType.TOURNAMENT)

            # Calculate time spent
            time_spent = (datetime.now() - start_time).total_seconds()
            review.time_spent_seconds = time_spent

            logger.info(f"Tournament review completed for hypothesis {hypothesis.id}")
            return review

        except Exception as e:
            logger.error(f"Failed to perform tournament review: {e}")
            raise RuntimeError(f"Tournament review failed: {e}")

    # Helper methods

    def _convert_to_baml_hypothesis(self, hypothesis: Hypothesis):
        """Convert our Hypothesis model to BAML Hypothesis format."""
        from baml_client.baml_client.types import Hypothesis as BAMLHypothesis, ExperimentalProtocol, Citation

        # Convert experimental protocol
        protocol = ExperimentalProtocol(
            objective=hypothesis.experimental_protocol.objective,
            methodology=hypothesis.experimental_protocol.methodology,
            required_resources=hypothesis.experimental_protocol.required_resources,
            timeline=hypothesis.experimental_protocol.timeline,
            success_metrics=hypothesis.experimental_protocol.success_metrics,
            potential_challenges=hypothesis.experimental_protocol.potential_challenges,
            safety_considerations=hypothesis.experimental_protocol.safety_considerations
        )

        # Convert citations
        citations = [
            Citation(
                authors=citation.authors,
                title=citation.title,
                journal=citation.journal,
                year=citation.year,
                doi=citation.doi,
                url=citation.url
            )
            for citation in hypothesis.supporting_evidence
        ]

        return BAMLHypothesis(
            id=str(hypothesis.id),
            summary=hypothesis.summary,
            category=hypothesis.category.value,
            full_description=hypothesis.full_description,
            novelty_claim=hypothesis.novelty_claim,
            assumptions=hypothesis.assumptions,
            reasoning=hypothesis.full_description,  # Use full description as reasoning
            experimental_protocol=protocol,
            supporting_evidence=citations,
            confidence_score=hypothesis.confidence_score,
            generation_method=hypothesis.generation_method,
            created_at=hypothesis.created_at.isoformat(),
            elo_rating=hypothesis.elo_rating,
            review_count=hypothesis.review_count,
            evolution_count=hypothesis.evolution_count
        )

    def _convert_from_baml_review(self, baml_review, hypothesis_id, review_type: ReviewType):
        """Convert BAML Review to our Review model."""
        from src.core.models import Review

        # Convert scores
        scores = ReviewScores(
            correctness=baml_review.scores.correctness,
            quality=baml_review.scores.quality,
            novelty=baml_review.scores.novelty,
            safety=baml_review.scores.safety,
            feasibility=baml_review.scores.feasibility
        )

        # Convert decision string to enum
        decision_map = {
            'accept': ReviewDecision.ACCEPT,
            'reject': ReviewDecision.REJECT,
            'revise': ReviewDecision.REVISE
        }
        decision = decision_map.get(baml_review.decision.lower(), ReviewDecision.REVISE)

        # Convert assumption decomposition if present
        assumption_decomposition = None
        if hasattr(baml_review, 'assumption_decomposition') and baml_review.assumption_decomposition:
            assumption_decomposition = [
                AssumptionDecomposition(
                    assumption=item.assumption,
                    validity=item.validity,
                    evidence=item.evidence,
                    criticality=item.criticality
                )
                for item in baml_review.assumption_decomposition
            ]

        # Convert simulation results if present
        simulation_results = None
        if hasattr(baml_review, 'simulation_results') and baml_review.simulation_results:
            sim = baml_review.simulation_results
            failure_points = [
                FailurePoint(
                    step=fp.step,
                    probability=fp.probability,
                    impact=fp.impact
                )
                for fp in sim.failure_points
            ]
            simulation_results = SimulationResults(
                mechanism_steps=sim.mechanism_steps,
                failure_points=failure_points,
                predicted_outcomes=sim.predicted_outcomes
            )

        # Convert literature citations if present
        literature_citations = []
        if hasattr(baml_review, 'literature_citations') and baml_review.literature_citations:
            literature_citations = [
                Citation(
                    authors=cite.authors,
                    title=cite.title,
                    journal=cite.journal,
                    year=cite.year,
                    doi=cite.doi,
                    url=cite.url
                )
                for cite in baml_review.literature_citations
            ]

        return Review(
            id=uuid4(),
            hypothesis_id=hypothesis_id,
            reviewer_agent_id="reflection-agent",
            review_type=review_type,
            decision=decision,
            scores=scores,
            narrative_feedback=baml_review.narrative_feedback,
            key_strengths=baml_review.key_strengths,
            key_weaknesses=baml_review.key_weaknesses,
            improvement_suggestions=baml_review.improvement_suggestions,
            confidence_level=baml_review.confidence_level,
            assumption_decomposition=assumption_decomposition,
            simulation_results=simulation_results,
            literature_citations=literature_citations,
            created_at=utcnow(),
            time_spent_seconds=0.0  # Will be set by caller
        )

    async def _store_review(self, review: Review) -> None:
        """Store review in context memory."""
        # Get existing reviews
        existing = await self.context_memory.get('reviews') or []

        # Convert review to serializable dict
        review_dict = {
            'id': str(review.id),
            'hypothesis_id': str(review.hypothesis_id),
            'reviewer_agent_id': review.reviewer_agent_id,
            'review_type': review.review_type.value,
            'decision': review.decision.value,
            'scores': {
                'correctness': review.scores.correctness,
                'quality': review.scores.quality,
                'novelty': review.scores.novelty,
                'safety': review.scores.safety,
                'feasibility': review.scores.feasibility
            },
            'narrative_feedback': review.narrative_feedback,
            'key_strengths': review.key_strengths,
            'key_weaknesses': review.key_weaknesses,
            'improvement_suggestions': review.improvement_suggestions,
            'confidence_level': review.confidence_level,
            'created_at': review.created_at.isoformat(),
            'time_spent_seconds': review.time_spent_seconds
        }

        # Add optional fields if present
        if review.assumption_decomposition:
            review_dict['assumption_decomposition'] = [
                {
                    'assumption': item.assumption,
                    'validity': item.validity,
                    'evidence': item.evidence,
                    'criticality': item.criticality
                }
                for item in review.assumption_decomposition
            ]

        if review.simulation_results:
            review_dict['simulation_results'] = {
                'mechanism_steps': review.simulation_results.mechanism_steps,
                'failure_points': [
                    {
                        'step': fp.step,
                        'probability': fp.probability,
                        'impact': fp.impact
                    }
                    for fp in review.simulation_results.failure_points
                ],
                'predicted_outcomes': review.simulation_results.predicted_outcomes
            }

        existing.append(review_dict)

        # Store updated list
        await self.context_memory.set('reviews', existing)

        # Update review statistics
        stats = await self.context_memory.get('review_statistics') or {}
        stats['total_reviews'] = stats.get('total_reviews', 0) + 1
        stats[f'{review.review_type.value}_count'] = \
            stats.get(f'{review.review_type.value}_count', 0) + 1
        await self.context_memory.set('review_statistics', stats)
