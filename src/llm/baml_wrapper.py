"""BAML wrapper that integrates with the LLM abstraction layer.

This module provides a bridge between the BAML-generated clients and our
LLM abstraction layer, allowing agents to use BAML functions while maintaining
provider-agnostic behavior.
"""

import asyncio
from typing import Any, Dict, List, Optional, Type, TypeVar, Union
import logging
from datetime import datetime

from baml_client.baml_client import b
from baml_client.baml_client.types import (
    AgentRequest,
    AgentResponse,
    AgentType,
    CommonPattern,
    ComparisonResult,
    Hypothesis,
    MetaReviewCritique,
    ParsedResearchGoal,
    RequestType,
    ResearchOverview,
    ResearchPatterns,
    ResponseStatus,
    Review,
    ReviewType,
    SafetyCheck,
    SimilarityScore,
)

from .base import LLMProvider, LLMRequest, LLMResponse
from .capabilities import ModelCapabilities
from .baml_error_handler import BAMLErrorHandler

logger = logging.getLogger(__name__)

T = TypeVar("T")


class BAMLWrapper:
    """Wrapper that integrates BAML functions with the LLM abstraction layer."""

    def __init__(self, provider: Optional[LLMProvider] = None):
        """Initialize the BAML wrapper.

        Args:
            provider: Optional LLM provider to use. If not provided,
                     uses the default BAML configuration.
        """
        self.provider = provider
        self._client = b
        self.error_handler = BAMLErrorHandler()
        
    async def generate_hypothesis(
        self,
        goal: str,
        constraints: List[str],
        existing_hypotheses: List[Hypothesis],
        focus_area: Optional[str] = None,
        generation_method: str = "literature_based",
    ) -> Hypothesis:
        """Generate a new hypothesis using BAML.
        
        Args:
            goal: Research goal or objective
            constraints: Constraints to consider
            existing_hypotheses: Already generated hypotheses
            focus_area: Optional specific area to focus on
            generation_method: Method to use for generation
            
        Returns:
            Generated hypothesis
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateHypothesis(
                goal=goal,
                constraints=constraints,
                existing_hypotheses=existing_hypotheses,
                focus_area=focus_area,
                generation_method=generation_method,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",  # Default BAML client
                function_name="GenerateHypothesis"
            )

            logger.info(f"Generated hypothesis: {result.id}")
            return result

        except Exception as e:
            logger.error(f"Error generating hypothesis after retries: {e}")
            raise
            
    async def generate_review(
        self,
        hypothesis: Hypothesis,
        review_type: ReviewType,
        evaluation_criteria: List[str],
        literature_enabled: bool = False,
        tournament_context: Optional[str] = None,
    ) -> Review:
        """Generate a review of a hypothesis.

        Used for initial, full, observation, and tournament reviews.

        Args:
            hypothesis: The hypothesis to review
            review_type: Type of review to perform
            evaluation_criteria: Specific criteria to evaluate against
            literature_enabled: Whether literature search results are available
            tournament_context: Optional context from tournament

        Returns:
            Review of the hypothesis
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateReview(
                hypothesis=hypothesis,
                review_type=review_type,
                evaluation_criteria=evaluation_criteria,
                literature_enabled=literature_enabled,
                tournament_context=tournament_context,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",
                function_name="GenerateReview"
            )

            logger.info(f"Generated {review_type} review for hypothesis {hypothesis.id}")
            return result

        except Exception as e:
            logger.error(f"Error generating review after retries: {e}")
            raise

    async def generate_critique(
        self,
        hypothesis: Hypothesis,
        critique_type: ReviewType,
        evaluation_criteria: List[str],
    ) -> Review:
        """Generate a critique of a hypothesis.

        Used for deep verification and simulation reviews that require
        detailed analysis and decomposition.

        Args:
            hypothesis: The hypothesis to critique
            critique_type: Type of critique (deep_verification or simulation)
            evaluation_criteria: Specific criteria to evaluate against

        Returns:
            Review with detailed critique including assumption decomposition
            or simulation results depending on critique type
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateCritique(
                hypothesis=hypothesis,
                critique_type=critique_type,
                evaluation_criteria=evaluation_criteria,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",
                function_name="GenerateCritique"
            )

            logger.info(f"Generated {critique_type} critique for hypothesis {hypothesis.id}")
            return result

        except Exception as e:
            logger.error(f"Error generating critique after retries: {e}")
            raise

    async def evaluate_hypothesis(
        self,
        hypothesis: Hypothesis,
        review_type: ReviewType,
        evaluation_criteria: List[str],
        context: Optional[Dict[str, str]] = None,
    ) -> Review:
        """Evaluate a hypothesis from different perspectives.

        Args:
            hypothesis: The hypothesis to evaluate
            review_type: Type of review to perform
            evaluation_criteria: Specific criteria to evaluate against
            context: Additional context for evaluation

        Returns:
            Review of the hypothesis
        """
        try:
            result = await self._client.EvaluateHypothesis(
                hypothesis=hypothesis,
                review_type=review_type,
                evaluation_criteria=evaluation_criteria,
                context=context or {},
            )

            logger.info(f"Evaluated hypothesis {hypothesis.id} with {review_type}")
            return result

        except Exception as e:
            logger.error(f"Error evaluating hypothesis: {e}")
            raise
            
    async def perform_safety_check(
        self,
        target_type: str,
        target_content: str,
        trust_level: str,
        safety_criteria: List[str],
    ) -> SafetyCheck:
        """Perform safety check on hypothesis or task.
        
        Args:
            target_type: Type of item (hypothesis, task, or goal)
            target_content: Content to check for safety
            trust_level: Trust level (high, medium, or low)
            safety_criteria: Specific safety criteria to check
            
        Returns:
            Safety check result
        """
        try:
            result = await self._client.PerformSafetyCheck(
                target_type=target_type,
                target_content=target_content,
                trust_level=trust_level,
                safety_criteria=safety_criteria,
            )
            
            logger.info(f"Safety check completed: {result.safety_level}")
            return result
            
        except Exception as e:
            logger.error(f"Error performing safety check: {e}")
            raise
            
    async def compare_hypotheses(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        comparison_criteria: List[str],
        debate_context: Optional[str] = None,
    ) -> ComparisonResult:
        """Compare two hypotheses for ranking (single-turn).

        Args:
            hypothesis1: First hypothesis
            hypothesis2: Second hypothesis
            comparison_criteria: Criteria for comparison
            debate_context: Optional context from ongoing debate

        Returns:
            Comparison result with winner and reasoning
        """
        try:
            result = await self._client.CompareHypotheses(
                hypothesis1=hypothesis1,
                hypothesis2=hypothesis2,
                comparison_criteria=comparison_criteria,
                debate_context=debate_context,
            )

            logger.info(f"Compared {hypothesis1.id} vs {hypothesis2.id}: winner={result.winner_id}")
            return result

        except Exception as e:
            logger.error(f"Error comparing hypotheses: {e}")
            raise

    async def generate_comparison_reasoning(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        comparison_criteria: List[str],
        debate_round: int,
        previous_arguments: List[str],
    ) -> ComparisonResult:
        """Generate comparison reasoning through multi-turn debate.

        Used for top-tier hypotheses (Elo > 1400) requiring deeper analysis.
        Conducts structured scientific debates across 4 rounds:
        - Round 1: Opening statements
        - Round 2: Cross-examination
        - Round 3: Evidence presentation
        - Round 4: Final arguments

        Args:
            hypothesis1: First hypothesis
            hypothesis2: Second hypothesis
            comparison_criteria: Criteria for comparison
            debate_round: Current debate round (1-4)
            previous_arguments: Arguments from previous rounds

        Returns:
            Comparison result with debate reasoning
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateComparisonReasoning(
                hypothesis1=hypothesis1,
                hypothesis2=hypothesis2,
                comparison_criteria=comparison_criteria,
                debate_round=debate_round,
                previous_arguments=previous_arguments,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",
                function_name="GenerateComparisonReasoning"
            )

            logger.info(
                f"Generated comparison reasoning round {debate_round} for "
                f"{hypothesis1.id} vs {hypothesis2.id}: winner={result.winner_id}"
            )
            return result

        except Exception as e:
            logger.error(f"Error generating comparison reasoning: {e}")
            raise
            
    async def enhance_hypothesis(
        self,
        original_hypothesis: Hypothesis,
        enhancement_strategy: str,
        feedback: Optional[List[str]] = None,
        complementary_hypothesis: Optional[Hypothesis] = None,
    ) -> Hypothesis:
        """Enhance or evolve a hypothesis.

        Args:
            original_hypothesis: Hypothesis to enhance
            enhancement_strategy: Strategy (refine, combine, simplify, paradigm_shift)
            feedback: Optional feedback to incorporate
            complementary_hypothesis: For combination strategy

        Returns:
            Enhanced hypothesis
        """
        try:
            result = await self._client.EnhanceHypothesis(
                original_hypothesis=original_hypothesis,
                enhancement_strategy=enhancement_strategy,
                feedback=feedback,
                complementary_hypothesis=complementary_hypothesis,
            )

            logger.info(f"Enhanced hypothesis {original_hypothesis.id} using {enhancement_strategy}")
            return result

        except Exception as e:
            logger.error(f"Error enhancing hypothesis: {e}")
            raise

    async def evolve_hypothesis(
        self,
        original_hypothesis: Hypothesis,
        evolution_strategy: str,
        feedback: Optional[List[str]] = None,
        research_goal: str = "",
    ) -> Hypothesis:
        """Evolve a hypothesis using refine or simplify strategies.

        Used by Evolution Agent for enhancement and simplification strategies.

        Args:
            original_hypothesis: Hypothesis to evolve
            evolution_strategy: Strategy to use (refine or simplify)
            feedback: Optional feedback from reviews to incorporate
            research_goal: Original research goal for context

        Returns:
            Evolved hypothesis
        """
        async def _evolve():
            """Inner function for BAML call."""
            return await self._client.EvolveHypothesis(
                original_hypothesis=original_hypothesis,
                evolution_strategy=evolution_strategy,
                feedback=feedback,
                research_goal=research_goal,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _evolve,
                client_name="ProductionClient",
                function_name="EvolveHypothesis"
            )

            logger.info(f"Evolved hypothesis {original_hypothesis.id} using {evolution_strategy}")
            return result

        except Exception as e:
            logger.error(f"Error evolving hypothesis: {e}")
            raise

    async def crossover_hypotheses(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        research_goal: str,
        additional_hypotheses: Optional[List[Hypothesis]] = None,
    ) -> Hypothesis:
        """Combine multiple hypotheses through crossover.

        Used by Evolution Agent for the combination strategy.

        Args:
            hypothesis1: First hypothesis to combine
            hypothesis2: Second hypothesis to combine
            research_goal: Original research goal for context
            additional_hypotheses: Optional additional hypotheses to integrate

        Returns:
            Combined hypothesis
        """
        async def _crossover():
            """Inner function for BAML call."""
            return await self._client.CrossoverHypotheses(
                hypothesis1=hypothesis1,
                hypothesis2=hypothesis2,
                research_goal=research_goal,
                additional_hypotheses=additional_hypotheses,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _crossover,
                client_name="ProductionClient",
                function_name="CrossoverHypotheses"
            )

            logger.info(f"Combined hypotheses {hypothesis1.id} and {hypothesis2.id}")
            return result

        except Exception as e:
            logger.error(f"Error combining hypotheses: {e}")
            raise

    async def mutate_hypothesis(
        self,
        original_hypothesis: Hypothesis,
        research_goal: str,
        mutation_guidance: Optional[str] = None,
    ) -> Hypothesis:
        """Radically transform a hypothesis through mutation.

        Used by Evolution Agent for the out-of-box/paradigm shift strategy.

        Args:
            original_hypothesis: Hypothesis to transform radically
            research_goal: Original research goal for context
            mutation_guidance: Optional guidance for mutation direction

        Returns:
            Mutated hypothesis
        """
        async def _mutate():
            """Inner function for BAML call."""
            return await self._client.MutateHypothesis(
                original_hypothesis=original_hypothesis,
                research_goal=research_goal,
                mutation_guidance=mutation_guidance,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _mutate,
                client_name="ProductionClient",
                function_name="MutateHypothesis"
            )

            logger.info(f"Mutated hypothesis {original_hypothesis.id}")
            return result

        except Exception as e:
            logger.error(f"Error mutating hypothesis: {e}")
            raise
            
    async def calculate_similarity(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        similarity_aspects: List[str],
    ) -> SimilarityScore:
        """Calculate semantic similarity between hypotheses.
        
        Args:
            hypothesis1: First hypothesis
            hypothesis2: Second hypothesis
            similarity_aspects: Aspects to compare
            
        Returns:
            Similarity scores and analysis
        """
        try:
            result = await self._client.CalculateSimilarity(
                hypothesis1=hypothesis1,
                hypothesis2=hypothesis2,
                similarity_aspects=similarity_aspects,
            )
            
            logger.info(f"Calculated similarity: {result.overall_similarity}")
            return result
            
        except Exception as e:
            logger.error(f"Error calculating similarity: {e}")
            raise
            
    async def extract_research_patterns(
        self,
        hypotheses: List[Hypothesis],
        reviews: List[Review],
        focus: str,
    ) -> ResearchPatterns:
        """Extract patterns across multiple hypotheses and reviews.
        
        Args:
            hypotheses: All hypotheses to analyze
            reviews: All reviews to analyze
            focus: Focus area (methodology, assumptions, or themes)
            
        Returns:
            Identified patterns and recommendations
        """
        try:
            result = await self._client.ExtractResearchPatterns(
                hypotheses=hypotheses,
                reviews=reviews,
                focus=focus,
            )
            
            logger.info(f"Extracted {len(result.identified_patterns)} patterns")
            return result
            
        except Exception as e:
            logger.error(f"Error extracting patterns: {e}")
            raise
            
    async def parse_research_goal(
        self,
        natural_language_goal: str,
        domain_context: Optional[str] = None,
    ) -> ParsedResearchGoal:
        """Parse natural language research goal into structured format.

        Args:
            natural_language_goal: User's research goal in natural language
            domain_context: Scientific domain if specified

        Returns:
            Parsed research goal with structured components
        """
        try:
            result = await self._client.ParseResearchGoal(
                natural_language_goal=natural_language_goal,
                domain_context=domain_context,
            )

            logger.info(f"Parsed research goal: {result.primary_objective}")
            return result

        except Exception as e:
            logger.error(f"Error parsing research goal: {e}")
            raise

    async def generate_cluster_summary(
        self,
        cluster_hypotheses: List[Hypothesis],
        research_goal: str,
        cluster_id: str,
    ):
        """Generate LLM-based summary for a cluster of hypotheses.

        Used by Proximity Agent (Phase 14) to generate cluster themes and summaries.
        This is the ONLY LLM usage in the Proximity Agent - similarity calculation
        is done via embeddings.

        Args:
            cluster_hypotheses: Hypotheses in the cluster (2-10 typically)
            research_goal: Original research goal for context
            cluster_id: Unique identifier for this cluster

        Returns:
            ClusterSummary with theme, representative hypothesis, and analysis
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateClusterSummary(
                cluster_hypotheses=cluster_hypotheses,
                research_goal=research_goal,
                cluster_id=cluster_id,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",
                function_name="GenerateClusterSummary"
            )

            logger.info(f"Generated cluster summary for {cluster_id} with {len(cluster_hypotheses)} hypotheses")
            return result

        except Exception as e:
            logger.error(f"Error generating cluster summary: {e}")
            raise

    async def synthesize_findings(
        self,
        top_hypotheses: List[Hypothesis],
        research_goal: str,
        iteration_number: int,
    ) -> ResearchOverview:
        """Synthesize findings across top hypotheses to create research overview.

        Used by Meta-Review Agent (Phase 15) to generate comprehensive research summaries
        organizing hypotheses into research areas with proposed experiments and next steps.

        Args:
            top_hypotheses: Top-ranked hypotheses to synthesize (typically top 10-20)
            research_goal: Original research goal for context
            iteration_number: Current iteration number

        Returns:
            ResearchOverview with executive summary, research areas, and recommendations
        """
        async def _synthesize():
            """Inner function for BAML call."""
            return await self._client.SynthesizeFindings(
                top_hypotheses=top_hypotheses,
                research_goal=research_goal,
                iteration_number=iteration_number,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _synthesize,
                client_name="ProductionClient",
                function_name="SynthesizeFindings"
            )

            logger.info(f"Synthesized findings for {len(top_hypotheses)} hypotheses at iteration {iteration_number}")
            return result

        except Exception as e:
            logger.error(f"Error synthesizing findings: {e}")
            raise

    async def extract_patterns(
        self,
        hypotheses: List[Hypothesis],
        reviews: List[Review],
        tournament_results: Dict[str, float],
        focus_areas: List[str],
    ) -> MetaReviewCritique:
        """Extract comprehensive patterns across hypotheses and reviews.

        Enhanced version of extract_research_patterns with more detailed analysis.
        Used by Meta-Review Agent (Phase 15) to identify patterns, provide agent-specific
        feedback, and track iteration-over-iteration improvements.

        Args:
            hypotheses: All hypotheses to analyze
            reviews: All reviews to analyze
            tournament_results: Map of hypothesis_id to elo_rating
            focus_areas: Focus areas to analyze (methodology, assumptions, themes, etc.)

        Returns:
            MetaReviewCritique with patterns, agent feedback, and iteration improvements
        """
        async def _extract():
            """Inner function for BAML call."""
            return await self._client.ExtractPatterns(
                hypotheses=hypotheses,
                reviews=reviews,
                tournament_results=tournament_results,
                focus_areas=focus_areas,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _extract,
                client_name="ProductionClient",
                function_name="ExtractPatterns"
            )

            logger.info(
                f"Extracted patterns from {len(hypotheses)} hypotheses and "
                f"{len(reviews)} reviews focusing on {', '.join(focus_areas)}"
            )
            return result

        except Exception as e:
            logger.error(f"Error extracting patterns: {e}")
            raise

    async def generate_insights(
        self,
        patterns: List[CommonPattern],
        synthesis_summary: str,
        research_goal: str,
        iteration_number: int,
    ) -> ResearchPatterns:
        """Generate actionable insights from meta-analysis.

        Used by Meta-Review Agent (Phase 15) to create strategic recommendations
        based on identified patterns.

        Args:
            patterns: Patterns identified from extract_patterns
            synthesis_summary: Synthesis summary from extract_patterns
            research_goal: Original research goal for context
            iteration_number: Current iteration number

        Returns:
            ResearchPatterns with identified patterns, strengths, weaknesses, and recommendations
        """
        async def _generate():
            """Inner function for BAML call."""
            return await self._client.GenerateInsights(
                patterns=patterns,
                synthesis_summary=synthesis_summary,
                research_goal=research_goal,
                iteration_number=iteration_number,
            )

        try:
            # Use error handler for retry logic and fallback
            result = await self.error_handler.call_with_retry(
                _generate,
                client_name="ProductionClient",
                function_name="GenerateInsights"
            )

            logger.info(
                f"Generated insights from {len(patterns)} patterns at iteration {iteration_number}"
            )
            return result

        except Exception as e:
            logger.error(f"Error generating insights: {e}")
            raise

    def convert_to_agent_request(
        self,
        agent_type: AgentType,
        request_type: RequestType,
        prompt: str,
        context: Optional[Dict[str, Any]] = None,
        parameters: Optional[Dict[str, Any]] = None,
    ) -> AgentRequest:
        """Convert parameters to a standard AgentRequest.
        
        This is useful for agents that need to format their requests
        in the standard way expected by the LLM abstraction layer.
        
        Args:
            agent_type: Type of agent making the request
            request_type: Type of request being made
            prompt: Natural language instruction
            context: Additional context
            parameters: Request parameters
            
        Returns:
            Formatted AgentRequest
        """
        from baml_client.baml_client.types import AgentRequest, RequestContent
        
        return AgentRequest(
            request_id=f"{agent_type}_{datetime.now().timestamp()}",
            agent_type=agent_type,
            request_type=request_type,
            content=RequestContent(
                prompt=prompt,
                context={k: str(v) for k, v in (context or {}).items()},
                parameters={k: str(v) for k, v in (parameters or {}).items()},
            ),
        )