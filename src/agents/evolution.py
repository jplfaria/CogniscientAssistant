"""Evolution Agent - Refines and improves top-ranked hypotheses.

The Evolution Agent applies various evolutionary strategies to create improved
variants of high-performing hypotheses. It uses enhancement, combination,
simplification, and out-of-box thinking to drive hypothesis quality improvement.
"""

import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from uuid import uuid4

from src.core.models import Hypothesis, HypothesisCategory, utcnow
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider
from src.llm.baml_wrapper import BAMLWrapper
from src.utils.baml_converters import python_hypothesis_to_baml

logger = logging.getLogger(__name__)


class EvolutionAgent:
    """Agent responsible for evolving and refining hypotheses.

    Uses four primary evolution strategies:
    - Enhancement: Strengthen evidence and address weaknesses
    - Combination: Merge complementary hypotheses
    - Simplification: Reduce complexity for easier testing
    - Out-of-box: Generate divergent variations through radical transformation

    All evolution creates NEW hypothesis instances rather than modifying originals.
    """

    # Evolution strategies
    EVOLUTION_STRATEGIES = [
        'enhancement',
        'combination',
        'simplification',
        'out_of_box'
    ]

    # Default Elo threshold for selecting hypotheses to evolve
    DEFAULT_ELO_THRESHOLD = 1200.0

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        config: Optional[Dict[str, Any]] = None
    ):
        """Initialize EvolutionAgent with dependencies.

        Args:
            task_queue: Task queue for receiving evolution tasks
            context_memory: Context memory for storing/retrieving hypotheses
            llm_provider: LLM provider for evolution operations
            config: Optional configuration parameters
        """
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider

        # Configuration
        config = config or {}
        self.elo_threshold = config.get('elo_threshold', self.DEFAULT_ELO_THRESHOLD)
        self.max_retries = config.get('max_retries', 3)

        # State tracking
        self._evolution_count = 0
        self._strategy_success_rates = {
            strategy: 0.5 for strategy in self.EVOLUTION_STRATEGIES
        }

        # Initialize BAML wrapper
        self.baml_wrapper = BAMLWrapper(provider=llm_provider)

        logger.info(f"EvolutionAgent initialized with Elo threshold: {self.elo_threshold}")

    async def evolve_hypothesis(
        self,
        source_hypothesis: Hypothesis,
        strategy: str,
        research_goal: str,
        feedback: Optional[List[str]] = None,
        complementary_hypothesis: Optional[Hypothesis] = None,
        meta_review_feedback: Optional[Dict[str, Any]] = None
    ) -> Hypothesis:
        """Evolve a hypothesis using the specified strategy.

        Args:
            source_hypothesis: Hypothesis to evolve
            strategy: Evolution strategy to use
            research_goal: Original research goal for context
            feedback: Optional list of improvement suggestions
            complementary_hypothesis: Optional second hypothesis for combination
            meta_review_feedback: Optional meta-review insights

        Returns:
            Evolved hypothesis

        Raises:
            ValueError: If strategy is invalid
            RuntimeError: If evolution fails after retries
        """
        if strategy not in self.EVOLUTION_STRATEGIES:
            raise ValueError(f"Invalid evolution strategy: {strategy}")

        # Route to appropriate evolution method
        if strategy == 'enhancement':
            return await self.enhance_hypothesis(
                source_hypothesis,
                research_goal,
                feedback,
                meta_review_feedback
            )

        elif strategy == 'combination':
            if not complementary_hypothesis:
                raise ValueError("Combination strategy requires complementary_hypothesis")
            return await self.combine_hypotheses(
                source_hypothesis,
                complementary_hypothesis,
                research_goal
            )

        elif strategy == 'simplification':
            return await self.simplify_hypothesis(
                source_hypothesis,
                research_goal,
                feedback
            )

        elif strategy == 'out_of_box':
            return await self.mutate_hypothesis(
                source_hypothesis,
                research_goal,
                meta_review_feedback
            )

        else:
            raise ValueError(f"Unimplemented evolution strategy: {strategy}")

    async def enhance_hypothesis(
        self,
        hypothesis: Hypothesis,
        research_goal: str,
        feedback: Optional[List[str]] = None,
        meta_review_feedback: Optional[Dict[str, Any]] = None
    ) -> Hypothesis:
        """Enhance hypothesis by addressing weaknesses and strengthening evidence.

        Strategy: Enhancement
        - Identifies weaknesses in the hypothesis
        - Strengthens literature grounding
        - Improves coherence and feasibility
        - Addresses feedback from reviews

        Args:
            hypothesis: Hypothesis to enhance
            research_goal: Original research goal
            feedback: Improvement suggestions from reviews
            meta_review_feedback: Insights from meta-review agent

        Returns:
            Enhanced hypothesis
        """
        # Prepare feedback list
        feedback_list = feedback or []

        # Add meta-review insights if available
        if meta_review_feedback:
            if 'improvement_suggestions' in meta_review_feedback:
                feedback_list.extend(meta_review_feedback['improvement_suggestions'])

        # Convert hypothesis to BAML format
        baml_hyp = python_hypothesis_to_baml(hypothesis)

        # Call BAML evolution function
        try:
            evolved_baml_hyp = await self.baml_wrapper.evolve_hypothesis(
                original_hypothesis=baml_hyp,
                evolution_strategy='refine',  # BAML uses 'refine' for enhancement
                feedback=feedback_list if feedback_list else None,
                research_goal=research_goal
            )

            # Convert back to Python model
            evolved_hypothesis = self._convert_baml_hypothesis(
                evolved_baml_hyp,
                parent_id=hypothesis.id,
                strategy='enhancement'
            )

            # Update evolution count
            self._evolution_count += 1

            # Store in context memory
            await self._store_evolved_hypothesis(evolved_hypothesis, hypothesis.id)

            logger.info(
                f"Enhanced hypothesis {hypothesis.id} -> {evolved_hypothesis.id}"
            )

            return evolved_hypothesis

        except Exception as e:
            logger.error(f"Failed to enhance hypothesis {hypothesis.id}: {e}")
            raise RuntimeError(f"Enhancement failed: {e}")

    async def combine_hypotheses(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        research_goal: str,
        additional_hypotheses: Optional[List[Hypothesis]] = None
    ) -> Hypothesis:
        """Combine multiple complementary hypotheses into a unified hypothesis.

        Strategy: Combination
        - Identifies complementary aspects
        - Merges non-conflicting elements
        - Creates synergistic hypothesis
        - Maintains coherence

        Args:
            hypothesis1: First hypothesis to combine
            hypothesis2: Second hypothesis to combine
            research_goal: Original research goal
            additional_hypotheses: Optional additional hypotheses to integrate

        Returns:
            Combined hypothesis
        """
        # Convert hypotheses to BAML format
        baml_hyp1 = python_hypothesis_to_baml(hypothesis1)
        baml_hyp2 = python_hypothesis_to_baml(hypothesis2)

        # Convert additional hypotheses if provided
        baml_additional = None
        if additional_hypotheses:
            baml_additional = [
                python_hypothesis_to_baml(h) for h in additional_hypotheses
            ]

        # Call BAML crossover function
        try:
            combined_baml_hyp = await self.baml_wrapper.crossover_hypotheses(
                hypothesis1=baml_hyp1,
                hypothesis2=baml_hyp2,
                research_goal=research_goal,
                additional_hypotheses=baml_additional
            )

            # Convert back to Python model
            combined_hypothesis = self._convert_baml_hypothesis(
                combined_baml_hyp,
                parent_id=f"{hypothesis1.id}+{hypothesis2.id}",
                strategy='combination'
            )

            # Update evolution count
            self._evolution_count += 1

            # Store in context memory with lineage
            await self._store_evolved_hypothesis(
                combined_hypothesis,
                [hypothesis1.id, hypothesis2.id]
            )

            logger.info(
                f"Combined hypotheses {hypothesis1.id} + {hypothesis2.id} -> "
                f"{combined_hypothesis.id}"
            )

            return combined_hypothesis

        except Exception as e:
            logger.error(
                f"Failed to combine hypotheses {hypothesis1.id} + {hypothesis2.id}: {e}"
            )
            raise RuntimeError(f"Combination failed: {e}")

    async def simplify_hypothesis(
        self,
        hypothesis: Hypothesis,
        research_goal: str,
        feedback: Optional[List[str]] = None
    ) -> Hypothesis:
        """Simplify hypothesis to reduce experimental complexity.

        Strategy: Simplification
        - Reduces complexity by at least 30%
        - Extracts core scientific insight
        - Improves testability
        - Maintains key novelty

        Args:
            hypothesis: Hypothesis to simplify
            research_goal: Original research goal
            feedback: Optional feedback suggesting simplifications

        Returns:
            Simplified hypothesis
        """
        # Convert hypothesis to BAML format
        baml_hyp = python_hypothesis_to_baml(hypothesis)

        # Call BAML evolution function
        try:
            simplified_baml_hyp = await self.baml_wrapper.evolve_hypothesis(
                original_hypothesis=baml_hyp,
                evolution_strategy='simplify',  # BAML uses 'simplify'
                feedback=feedback if feedback else None,
                research_goal=research_goal
            )

            # Convert back to Python model
            simplified_hypothesis = self._convert_baml_hypothesis(
                simplified_baml_hyp,
                parent_id=hypothesis.id,
                strategy='simplification'
            )

            # Update evolution count
            self._evolution_count += 1

            # Store in context memory
            await self._store_evolved_hypothesis(simplified_hypothesis, hypothesis.id)

            logger.info(
                f"Simplified hypothesis {hypothesis.id} -> {simplified_hypothesis.id}"
            )

            return simplified_hypothesis

        except Exception as e:
            logger.error(f"Failed to simplify hypothesis {hypothesis.id}: {e}")
            raise RuntimeError(f"Simplification failed: {e}")

    async def mutate_hypothesis(
        self,
        hypothesis: Hypothesis,
        research_goal: str,
        meta_review_feedback: Optional[Dict[str, Any]] = None
    ) -> Hypothesis:
        """Generate divergent variation through radical transformation.

        Strategy: Out-of-box Thinking
        - Challenges fundamental assumptions
        - Applies cross-domain analogies
        - Explores unconventional approaches
        - Maintains scientific plausibility

        Args:
            hypothesis: Hypothesis to mutate
            research_goal: Original research goal
            meta_review_feedback: Optional insights for mutation direction

        Returns:
            Mutated hypothesis
        """
        # Convert hypothesis to BAML format
        baml_hyp = python_hypothesis_to_baml(hypothesis)

        # Prepare mutation guidance from meta-review
        mutation_guidance = None
        if meta_review_feedback:
            if 'emerging_themes' in meta_review_feedback:
                mutation_guidance = (
                    f"Consider these emerging themes: "
                    f"{', '.join(meta_review_feedback['emerging_themes'])}"
                )

        # Call BAML mutation function
        try:
            mutated_baml_hyp = await self.baml_wrapper.mutate_hypothesis(
                original_hypothesis=baml_hyp,
                research_goal=research_goal,
                mutation_guidance=mutation_guidance
            )

            # Convert back to Python model
            mutated_hypothesis = self._convert_baml_hypothesis(
                mutated_baml_hyp,
                parent_id=hypothesis.id,
                strategy='out_of_box'
            )

            # Update evolution count
            self._evolution_count += 1

            # Store in context memory
            await self._store_evolved_hypothesis(mutated_hypothesis, hypothesis.id)

            logger.info(
                f"Mutated hypothesis {hypothesis.id} -> {mutated_hypothesis.id}"
            )

            return mutated_hypothesis

        except Exception as e:
            logger.error(f"Failed to mutate hypothesis {hypothesis.id}: {e}")
            raise RuntimeError(f"Mutation failed: {e}")

    def select_evolution_strategy(
        self,
        hypothesis: Hypothesis,
        elo_rating: float,
        tournament_history: Optional[Dict[str, Any]] = None
    ) -> str:
        """Select appropriate evolution strategy based on hypothesis characteristics.

        Args:
            hypothesis: Hypothesis to evolve
            elo_rating: Current Elo rating
            tournament_history: Optional tournament performance data

        Returns:
            Selected evolution strategy
        """
        # High-performing hypotheses get enhancement
        if elo_rating > 1400:
            return 'enhancement'

        # Complex hypotheses benefit from simplification
        if hypothesis.experimental_protocol:
            resource_count = len(hypothesis.experimental_protocol.required_resources)
            if resource_count > 10:
                return 'simplification'

        # Check for combination opportunities
        if tournament_history:
            if tournament_history.get('close_matches'):
                return 'combination'

        # Default to out-of-box for diversity
        return 'out_of_box'

    def _convert_baml_hypothesis(
        self,
        baml_hyp,
        parent_id: Any,
        strategy: str
    ) -> Hypothesis:
        """Convert BAML hypothesis to Python model with evolution metadata.

        Args:
            baml_hyp: BAML hypothesis object
            parent_id: ID(s) of parent hypothesis/hypotheses
            strategy: Evolution strategy used

        Returns:
            Hypothesis with evolution metadata
        """
        # Map category string to enum
        category_map = {
            'mechanistic': HypothesisCategory.MECHANISTIC,
            'therapeutic': HypothesisCategory.THERAPEUTIC,
            'diagnostic': HypothesisCategory.DIAGNOSTIC,
            'biomarker': HypothesisCategory.BIOMARKER,
            'methodology': HypothesisCategory.METHODOLOGY,
            'other': HypothesisCategory.OTHER
        }
        category = category_map.get(
            baml_hyp.category.lower(),
            HypothesisCategory.MECHANISTIC
        )

        # Convert experimental protocol
        from src.core.models import ExperimentalProtocol, Citation

        exp_proto = baml_hyp.experimental_protocol
        protocol = ExperimentalProtocol(
            objective=exp_proto.objective,
            methodology=exp_proto.methodology,
            required_resources=exp_proto.required_resources,
            timeline=exp_proto.timeline,
            success_metrics=getattr(exp_proto, 'success_metrics', [
                "Successful completion of experiment"
            ]),
            potential_challenges=getattr(exp_proto, 'potential_challenges', [
                "Standard experimental variability"
            ]),
            safety_considerations=getattr(exp_proto, 'safety_considerations', [
                "Standard laboratory safety protocols"
            ])
        )

        # Convert supporting evidence
        citations = []
        if hasattr(baml_hyp, 'supporting_evidence') and baml_hyp.supporting_evidence:
            for evidence in baml_hyp.supporting_evidence:
                # Skip citations with empty authors list (violates Citation model)
                if not evidence.authors or len(evidence.authors) == 0:
                    continue

                citation = Citation(
                    authors=evidence.authors,
                    title=evidence.title,
                    journal=getattr(evidence, 'journal', None),
                    year=evidence.year,
                    doi=getattr(evidence, 'doi', None),
                    url=getattr(evidence, 'url', None)
                )
                citations.append(citation)

        # Create hypothesis with evolution metadata
        hypothesis = Hypothesis(
            id=uuid4(),
            summary=baml_hyp.summary,
            category=category,
            full_description=baml_hyp.full_description,
            novelty_claim=baml_hyp.novelty_claim,
            assumptions=baml_hyp.assumptions,
            experimental_protocol=protocol,
            supporting_evidence=citations,
            confidence_score=baml_hyp.confidence_score,
            generation_method=f"evolution_{strategy}",
            reasoning=getattr(baml_hyp, 'reasoning', ''),
            created_at=utcnow()
        )

        return hypothesis

    async def _store_evolved_hypothesis(
        self,
        hypothesis: Hypothesis,
        parent_ids: Any
    ) -> None:
        """Store evolved hypothesis in context memory with lineage tracking.

        Args:
            hypothesis: Evolved hypothesis to store
            parent_ids: ID or list of IDs of parent hypotheses
        """
        # Get existing hypotheses
        existing = await self.context_memory.get('hypotheses') or []

        # Convert hypothesis to serializable dict
        hypothesis_dict = hypothesis.model_dump(mode='json')
        hypothesis_dict['id'] = str(hypothesis.id)
        hypothesis_dict['created_at'] = hypothesis.created_at.isoformat()

        # Add evolution lineage
        if isinstance(parent_ids, list):
            hypothesis_dict['parent_ids'] = [str(pid) for pid in parent_ids]
        else:
            hypothesis_dict['parent_ids'] = [str(parent_ids)]

        existing.append(hypothesis_dict)

        # Store updated list
        await self.context_memory.set('hypotheses', existing)

        # Update evolution statistics
        stats = await self.context_memory.get('evolution_statistics') or {}
        stats['total_evolved'] = stats.get('total_evolved', 0) + 1
        stats[f'{hypothesis.generation_method}_count'] = \
            stats.get(f'{hypothesis.generation_method}_count', 0) + 1
        await self.context_memory.set('evolution_statistics', stats)

        logger.debug(f"Stored evolved hypothesis {hypothesis.id} with lineage")

    def get_evolution_stats(self) -> Dict[str, Any]:
        """Get evolution statistics.

        Returns:
            Dictionary with evolution metrics
        """
        return {
            'total_evolutions': self._evolution_count,
            'strategy_success_rates': self._strategy_success_rates.copy()
        }
