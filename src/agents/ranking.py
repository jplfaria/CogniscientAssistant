"""Ranking Agent - Evaluates and prioritizes hypotheses through tournaments.

The Ranking Agent manages an Elo-based rating system for hypotheses, conducting
pairwise comparisons and multi-turn scientific debates to establish relative
scientific merit based on novelty, correctness, and testability.
"""

import asyncio
import logging
import math
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from uuid import uuid4
from collections import deque
import statistics

from src.core.models import Hypothesis, utcnow
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider
from src.llm.baml_wrapper import BAMLWrapper

logger = logging.getLogger(__name__)


class HypothesisRating:
    """Tracks Elo rating and tournament history for a hypothesis."""

    def __init__(self, hypothesis_id: str, initial_elo: float = 1200.0):
        """Initialize rating for a hypothesis.

        Args:
            hypothesis_id: ID of the hypothesis
            initial_elo: Starting Elo rating (default 1200)
        """
        self.hypothesis_id = hypothesis_id
        self.elo = initial_elo
        self.win_count = 0
        self.loss_count = 0
        self.match_count = 0
        self.last_evaluated = utcnow()
        self.match_history: List[str] = []  # List of match IDs

    @property
    def win_rate(self) -> float:
        """Calculate win rate."""
        if self.match_count == 0:
            return 0.0
        return self.win_count / self.match_count

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage."""
        return {
            'hypothesis_id': self.hypothesis_id,
            'elo': self.elo,
            'win_count': self.win_count,
            'loss_count': self.loss_count,
            'match_count': self.match_count,
            'win_rate': self.win_rate,
            'last_evaluated': self.last_evaluated.isoformat(),
            'match_history': self.match_history
        }


class TournamentMatch:
    """Represents a single tournament match between two hypotheses."""

    def __init__(
        self,
        match_id: str,
        hypothesis1_id: str,
        hypothesis2_id: str,
        winner_id: str,
        decision_rationale: str,
        debate_summary: Optional[str] = None,
        debate_rounds: Optional[List[Dict[str, Any]]] = None
    ):
        """Initialize tournament match.

        Args:
            match_id: Unique match identifier
            hypothesis1_id: ID of first hypothesis
            hypothesis2_id: ID of second hypothesis
            winner_id: ID of winning hypothesis
            decision_rationale: Rationale for the decision
            debate_summary: Optional summary of multi-turn debate
            debate_rounds: Optional list of debate round details
        """
        self.match_id = match_id
        self.hypothesis1_id = hypothesis1_id
        self.hypothesis2_id = hypothesis2_id
        self.winner_id = winner_id
        self.decision_rationale = decision_rationale
        self.debate_summary = debate_summary
        self.debate_rounds = debate_rounds or []
        self.timestamp = utcnow()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage."""
        return {
            'match_id': str(self.match_id),
            'hypothesis1_id': str(self.hypothesis1_id),
            'hypothesis2_id': str(self.hypothesis2_id),
            'winner_id': str(self.winner_id),
            'decision_rationale': self.decision_rationale,
            'debate_summary': self.debate_summary,
            'debate_rounds': self.debate_rounds,
            'timestamp': self.timestamp.isoformat()
        }


class RankingAgent:
    """Agent responsible for ranking hypotheses through tournament-based comparison.

    Uses an Elo rating system with:
    - Initial rating: 1200
    - K-factor: 32 (standard chess rating)
    - Single-turn comparisons for lower-tier hypotheses
    - Multi-turn debates for top-tier hypotheses (Elo > 1400)
    """

    # Default Elo parameters
    INITIAL_ELO = 1200.0
    K_FACTOR = 32.0

    # Tournament configuration
    MULTI_TURN_THRESHOLD = 1400.0  # Elo threshold for multi-turn debates
    DEBATE_ROUNDS = 4  # Number of rounds in multi-turn debates

    # Convergence detection thresholds
    ELO_STABILITY_THRESHOLD = 50.0  # Max std dev for top 20%
    ELO_STABILITY_ITERATIONS = 5  # Iterations elo must be stable
    RANKING_STABILITY_THRESHOLD = 0.95  # Min Spearman correlation
    RANKING_STABILITY_ITERATIONS = 3  # Iterations ranking must be stable
    MATCH_SATURATION_THRESHOLD = 0.1  # Max bits info gain per match
    MATCH_SATURATION_COUNT = 10  # Matches to check for saturation

    # Standard comparison criteria
    DEFAULT_CRITERIA = [
        'scientific_merit',
        'novelty',
        'feasibility',
        'testability',
        'evidence_support'
    ]

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        config: Optional[Dict[str, Any]] = None
    ):
        """Initialize RankingAgent with dependencies.

        Args:
            task_queue: Task queue for receiving ranking tasks
            context_memory: Context memory for storing/retrieving ratings
            llm_provider: LLM provider for comparison operations
            config: Optional configuration parameters
        """
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider

        # Configuration
        config = config or {}
        self.k_factor = config.get('k_factor', self.K_FACTOR)
        self.multi_turn_threshold = config.get('multi_turn_threshold', self.MULTI_TURN_THRESHOLD)
        self.debate_rounds = config.get('debate_rounds', self.DEBATE_ROUNDS)

        # State tracking
        self._ratings: Dict[str, HypothesisRating] = {}
        self._matches: List[TournamentMatch] = []
        self._comparison_count = 0

        # Convergence tracking
        self._elo_history: deque = deque(maxlen=self.ELO_STABILITY_ITERATIONS)
        self._ranking_history: deque = deque(maxlen=self.RANKING_STABILITY_ITERATIONS)
        self._info_gain_history: deque = deque(maxlen=self.MATCH_SATURATION_COUNT)

        # Initialize BAML wrapper
        self.baml_wrapper = BAMLWrapper(provider=llm_provider)

        logger.info("RankingAgent initialized")

    def get_rating(self, hypothesis_id: str) -> HypothesisRating:
        """Get or create rating for a hypothesis.

        Args:
            hypothesis_id: ID of the hypothesis

        Returns:
            HypothesisRating for the hypothesis
        """
        if hypothesis_id not in self._ratings:
            self._ratings[hypothesis_id] = HypothesisRating(
                hypothesis_id=hypothesis_id,
                initial_elo=self.INITIAL_ELO
            )
        return self._ratings[hypothesis_id]

    def calculate_expected_score(self, rating_a: float, rating_b: float) -> float:
        """Calculate expected score for hypothesis A against B using Elo formula.

        Args:
            rating_a: Elo rating of hypothesis A
            rating_b: Elo rating of hypothesis B

        Returns:
            Expected score (probability A wins) between 0 and 1
        """
        return 1.0 / (1.0 + math.pow(10, (rating_b - rating_a) / 400.0))

    def update_ratings(
        self,
        winner_id: str,
        loser_id: str,
        winner_rating: HypothesisRating,
        loser_rating: HypothesisRating
    ) -> Tuple[float, float]:
        """Update Elo ratings after a match.

        Args:
            winner_id: ID of winning hypothesis
            loser_id: ID of losing hypothesis
            winner_rating: Rating object for winner
            loser_rating: Rating object for loser

        Returns:
            Tuple of (new_winner_elo, new_loser_elo)
        """
        # Calculate expected scores
        winner_expected = self.calculate_expected_score(winner_rating.elo, loser_rating.elo)
        loser_expected = self.calculate_expected_score(loser_rating.elo, winner_rating.elo)

        # Update Elo ratings (actual score: 1 for win, 0 for loss)
        winner_new_elo = winner_rating.elo + self.k_factor * (1.0 - winner_expected)
        loser_new_elo = loser_rating.elo + self.k_factor * (0.0 - loser_expected)

        # Update rating objects
        winner_rating.elo = winner_new_elo
        winner_rating.win_count += 1
        winner_rating.match_count += 1
        winner_rating.last_evaluated = utcnow()

        loser_rating.elo = loser_new_elo
        loser_rating.loss_count += 1
        loser_rating.match_count += 1
        loser_rating.last_evaluated = utcnow()

        logger.info(
            f"Rating update: {winner_id} {winner_rating.elo - winner_new_elo:+.1f} -> {winner_new_elo:.1f}, "
            f"{loser_id} {loser_rating.elo - loser_new_elo:+.1f} -> {loser_new_elo:.1f}"
        )

        return winner_new_elo, loser_new_elo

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
            category=hypothesis.category.value,  # Convert enum to string
            full_description=hypothesis.full_description,
            novelty_claim=hypothesis.novelty_claim,
            assumptions=hypothesis.assumptions,
            reasoning=hypothesis.full_description,  # Use full description as reasoning
            experimental_protocol=protocol,
            supporting_evidence=citations,
            confidence_score=hypothesis.confidence_score,
            generation_method=hypothesis.generation_method,
            created_at=hypothesis.created_at.isoformat(),  # Convert datetime to ISO string
            elo_rating=hypothesis.elo_rating,
            review_count=hypothesis.review_count,
            evolution_count=hypothesis.evolution_count
        )

    async def compare_hypotheses(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        comparison_criteria: Optional[List[str]] = None,
        debate_context: Optional[str] = None
    ) -> TournamentMatch:
        """Perform single-turn comparison between two hypotheses.

        Used for lower-tier hypotheses (Elo <= 1400).

        Args:
            hypothesis1: First hypothesis to compare
            hypothesis2: Second hypothesis to compare
            comparison_criteria: Criteria for comparison (uses DEFAULT_CRITERIA if None)
            debate_context: Optional context from previous debates

        Returns:
            TournamentMatch with comparison results
        """
        comparison_criteria = comparison_criteria or self.DEFAULT_CRITERIA.copy()

        # Convert hypotheses to BAML format
        baml_hyp1 = self._convert_to_baml_hypothesis(hypothesis1)
        baml_hyp2 = self._convert_to_baml_hypothesis(hypothesis2)

        # Use BAML to compare hypotheses
        result = await self.baml_wrapper.compare_hypotheses(
            hypothesis1=baml_hyp1,
            hypothesis2=baml_hyp2,
            comparison_criteria=comparison_criteria,
            debate_context=debate_context
        )

        # Create match record
        match = TournamentMatch(
            match_id=str(uuid4()),
            hypothesis1_id=hypothesis1.id,
            hypothesis2_id=hypothesis2.id,
            winner_id=result.winner_id,
            decision_rationale=result.reasoning,
            debate_summary=None  # Single-turn has no debate
        )

        # Update ratings
        rating1 = self.get_rating(hypothesis1.id)
        rating2 = self.get_rating(hypothesis2.id)

        if result.winner_id == hypothesis1.id:
            self.update_ratings(hypothesis1.id, hypothesis2.id, rating1, rating2)
        else:
            self.update_ratings(hypothesis2.id, hypothesis1.id, rating2, rating1)

        # Record match
        rating1.match_history.append(match.match_id)
        rating2.match_history.append(match.match_id)
        self._matches.append(match)
        self._comparison_count += 1

        # Store in context memory
        await self._store_match(match)

        logger.info(f"Single-turn comparison complete: {match.match_id} -> {match.winner_id}")

        return match

    async def conduct_multi_turn_debate(
        self,
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis,
        comparison_criteria: Optional[List[str]] = None
    ) -> TournamentMatch:
        """Conduct multi-turn scientific debate between two hypotheses.

        Used for top-tier hypotheses (Elo > 1400).
        Conducts 4 rounds:
        1. Opening statements
        2. Cross-examination of feasibility/safety
        3. Evidence presentation
        4. Final arguments

        Args:
            hypothesis1: First hypothesis to compare
            hypothesis2: Second hypothesis to compare
            comparison_criteria: Criteria for comparison (uses DEFAULT_CRITERIA if None)

        Returns:
            TournamentMatch with debate results
        """
        comparison_criteria = comparison_criteria or self.DEFAULT_CRITERIA.copy()

        # Convert hypotheses to BAML format
        baml_hyp1 = self._convert_to_baml_hypothesis(hypothesis1)
        baml_hyp2 = self._convert_to_baml_hypothesis(hypothesis2)

        # Track debate rounds
        debate_rounds: List[Dict[str, Any]] = []
        previous_arguments: List[str] = []

        # Conduct each round of debate
        for round_num in range(1, self.debate_rounds + 1):
            result = await self.baml_wrapper.generate_comparison_reasoning(
                hypothesis1=baml_hyp1,
                hypothesis2=baml_hyp2,
                comparison_criteria=comparison_criteria,
                debate_round=round_num,
                previous_arguments=previous_arguments
            )

            # Record round details
            round_data = {
                'round': round_num,
                'winner_id': result.winner_id,
                'reasoning': result.reasoning,
                'key_arguments': result.key_arguments if hasattr(result, 'key_arguments') else []
            }
            debate_rounds.append(round_data)

            # Add arguments to history for next round
            if hasattr(result, 'key_arguments'):
                previous_arguments.extend(result.key_arguments)
            else:
                previous_arguments.append(result.reasoning)

            logger.debug(f"Debate round {round_num}/4 complete: {result.winner_id}")

        # Final result is from last round
        final_result = debate_rounds[-1]

        # Create debate summary
        debate_summary = self._create_debate_summary(debate_rounds, hypothesis1, hypothesis2)

        # Create match record
        match = TournamentMatch(
            match_id=str(uuid4()),
            hypothesis1_id=hypothesis1.id,
            hypothesis2_id=hypothesis2.id,
            winner_id=final_result['winner_id'],
            decision_rationale=final_result['reasoning'],
            debate_summary=debate_summary,
            debate_rounds=debate_rounds
        )

        # Update ratings
        rating1 = self.get_rating(hypothesis1.id)
        rating2 = self.get_rating(hypothesis2.id)

        if final_result['winner_id'] == hypothesis1.id:
            self.update_ratings(hypothesis1.id, hypothesis2.id, rating1, rating2)
        else:
            self.update_ratings(hypothesis2.id, hypothesis1.id, rating2, rating1)

        # Record match
        rating1.match_history.append(match.match_id)
        rating2.match_history.append(match.match_id)
        self._matches.append(match)
        self._comparison_count += 1

        # Store in context memory
        await self._store_match(match)

        logger.info(f"Multi-turn debate complete: {match.match_id} -> {match.winner_id}")

        return match

    def _create_debate_summary(
        self,
        debate_rounds: List[Dict[str, Any]],
        hypothesis1: Hypothesis,
        hypothesis2: Hypothesis
    ) -> str:
        """Create summary of multi-turn debate.

        Args:
            debate_rounds: List of debate round results
            hypothesis1: First hypothesis
            hypothesis2: Second hypothesis

        Returns:
            Formatted debate summary
        """
        lines = [
            f"Multi-turn debate between:",
            f"H1 ({hypothesis1.id}): {hypothesis1.summary}",
            f"H2 ({hypothesis2.id}): {hypothesis2.summary}",
            "",
            "Debate progression:"
        ]

        for round_data in debate_rounds:
            round_num = round_data['round']
            winner_id = round_data['winner_id']
            winner_label = "H1" if winner_id == hypothesis1.id else "H2"
            lines.append(f"  Round {round_num}: {winner_label} - {round_data['reasoning'][:100]}...")

        final_winner = debate_rounds[-1]['winner_id']
        final_label = "H1" if final_winner == hypothesis1.id else "H2"
        lines.append(f"\nFinal decision: {final_label} ({final_winner})")

        return "\n".join(lines)

    async def rank_hypotheses(
        self,
        hypotheses: List[Hypothesis],
        max_comparisons: Optional[int] = None,
        comparison_criteria: Optional[List[str]] = None
    ) -> List[Tuple[Hypothesis, HypothesisRating]]:
        """Rank a list of hypotheses through tournament comparisons.

        Args:
            hypotheses: List of hypotheses to rank
            max_comparisons: Maximum number of comparisons to perform (None = unlimited)
            comparison_criteria: Criteria for comparison (uses DEFAULT_CRITERIA if None)

        Returns:
            List of (hypothesis, rating) tuples sorted by Elo rating (descending)
        """
        if len(hypotheses) < 2:
            logger.warning("Need at least 2 hypotheses for ranking")
            return [(h, self.get_rating(h.id)) for h in hypotheses]

        comparison_count = 0

        # Conduct tournament matches
        for i in range(len(hypotheses)):
            for j in range(i + 1, len(hypotheses)):
                if max_comparisons and comparison_count >= max_comparisons:
                    logger.info(f"Reached max comparisons limit: {max_comparisons}")
                    break

                h1 = hypotheses[i]
                h2 = hypotheses[j]

                # Determine comparison type based on Elo ratings
                rating1 = self.get_rating(h1.id)
                rating2 = self.get_rating(h2.id)

                avg_elo = (rating1.elo + rating2.elo) / 2

                if avg_elo > self.multi_turn_threshold:
                    # Multi-turn debate for high-rated hypotheses
                    await self.conduct_multi_turn_debate(h1, h2, comparison_criteria)
                else:
                    # Single-turn comparison for lower-rated hypotheses
                    await self.compare_hypotheses(h1, h2, comparison_criteria)

                comparison_count += 1

            if max_comparisons and comparison_count >= max_comparisons:
                break

        # Update convergence metrics after tournament round
        self.update_convergence_metrics()

        # Return ranked list
        ranked = sorted(
            [(h, self.get_rating(h.id)) for h in hypotheses],
            key=lambda x: x[1].elo,
            reverse=True
        )

        logger.info(
            f"Ranked {len(hypotheses)} hypotheses with {comparison_count} comparisons. "
            f"Top Elo: {ranked[0][1].elo:.1f}"
        )

        return ranked

    async def _store_match(self, match: TournamentMatch) -> None:
        """Store match results in context memory.

        Args:
            match: Tournament match to store
        """
        try:
            key = f"tournament_match_{match.match_id}"
            await self.context_memory.set(key, match.to_dict())
        except Exception as e:
            logger.error(f"Error storing match {match.match_id}: {e}")

    def get_tournament_stats(self) -> Dict[str, Any]:
        """Get tournament statistics.

        Returns:
            Dictionary with tournament metrics
        """
        if not self._ratings:
            return {
                'total_hypotheses': 0,
                'total_matches': 0,
                'avg_elo': 0.0,
                'top_elo': 0.0,
                'bottom_elo': 0.0
            }

        elos = [r.elo for r in self._ratings.values()]

        return {
            'total_hypotheses': len(self._ratings),
            'total_matches': self._comparison_count,
            'avg_elo': sum(elos) / len(elos),
            'top_elo': max(elos),
            'bottom_elo': min(elos),
            'multi_turn_count': sum(1 for m in self._matches if m.debate_summary is not None),
            'single_turn_count': sum(1 for m in self._matches if m.debate_summary is None)
        }

    def _calculate_elo_stability(self) -> float:
        """Calculate standard deviation of top 20% Elo ratings.

        Returns:
            Standard deviation of top 20% Elo ratings, or infinity if insufficient data
        """
        if not self._ratings:
            return float('inf')

        # Get top 20% of hypotheses by Elo
        sorted_ratings = sorted(self._ratings.values(), key=lambda r: r.elo, reverse=True)
        top_20_percent = max(1, len(sorted_ratings) // 5)
        top_elos = [r.elo for r in sorted_ratings[:top_20_percent]]

        if len(top_elos) < 2:
            return float('inf')

        return statistics.stdev(top_elos)

    def _calculate_ranking_correlation(self, current_ranking: List[str], previous_ranking: List[str]) -> float:
        """Calculate Spearman rank correlation between two rankings.

        Args:
            current_ranking: List of hypothesis IDs in current rank order
            previous_ranking: List of hypothesis IDs in previous rank order

        Returns:
            Spearman correlation coefficient (-1 to 1)
        """
        # Find common hypotheses
        common = set(current_ranking) & set(previous_ranking)
        if len(common) < 2:
            return 0.0

        # Get ranks for common hypotheses
        current_ranks = {h: i for i, h in enumerate(current_ranking) if h in common}
        previous_ranks = {h: i for i, h in enumerate(previous_ranking) if h in common}

        # Calculate Spearman correlation
        n = len(common)
        sum_d_squared = sum((current_ranks[h] - previous_ranks[h]) ** 2 for h in common)

        if n == 1:
            return 1.0

        correlation = 1 - (6 * sum_d_squared) / (n * (n * n - 1))
        return correlation

    def _calculate_information_gain(self, match: TournamentMatch) -> float:
        """Calculate information gain from a tournament match.

        Information gain is based on the unexpectedness of the result.
        Higher gain when underdog wins, lower when favorite wins.

        Args:
            match: Tournament match to analyze

        Returns:
            Information gain in bits (0 to 1)
        """
        rating1 = self.get_rating(match.hypothesis1_id)
        rating2 = self.get_rating(match.hypothesis2_id)

        # Get ratings BEFORE the match (subtract the last update)
        # This is approximate since we don't store pre-match ratings
        winner_rating = rating1 if match.winner_id == match.hypothesis1_id else rating2
        loser_rating = rating2 if match.winner_id == match.hypothesis1_id else rating1

        # Calculate expected probability of winner winning
        expected_prob = self.calculate_expected_score(
            winner_rating.elo - self.k_factor,  # Approximate pre-match rating
            loser_rating.elo + self.k_factor
        )

        # Information gain = -log2(expected_prob)
        # Clamp to avoid log(0)
        expected_prob = max(0.01, min(0.99, expected_prob))
        info_gain = -math.log2(expected_prob)

        return info_gain

    def update_convergence_metrics(self) -> None:
        """Update convergence tracking metrics after matches.

        Should be called after each round of tournament matches.
        """
        # Track Elo stability
        elo_std = self._calculate_elo_stability()
        self._elo_history.append(elo_std)

        # Track ranking stability
        current_ranking = [h_id for h_id, _ in sorted(
            self._ratings.items(),
            key=lambda x: x[1].elo,
            reverse=True
        )]

        if len(self._ranking_history) > 0:
            correlation = self._calculate_ranking_correlation(
                current_ranking,
                self._ranking_history[-1]
            )
        else:
            correlation = 0.0

        self._ranking_history.append(current_ranking)

        # Track information gain from recent matches
        if self._matches:
            recent_match = self._matches[-1]
            info_gain = self._calculate_information_gain(recent_match)
            self._info_gain_history.append(info_gain)

        logger.debug(
            f"Convergence metrics - Elo std: {elo_std:.2f}, "
            f"Rank correlation: {correlation:.3f}, "
            f"Avg info gain: {sum(self._info_gain_history)/len(self._info_gain_history):.3f} bits"
            if self._info_gain_history else "No info gain yet"
        )

    def check_convergence(self) -> Dict[str, Any]:
        """Check if tournament has converged based on multiple criteria.

        Convergence criteria:
        1. Elo stability: Top 20% std dev < 50 for 5 iterations
        2. Ranking stability: Spearman correlation > 0.95 for 3 iterations
        3. Match saturation: Avg info gain < 0.1 bits for 10 matches

        Returns:
            Dictionary with convergence status and details
        """
        converged = False
        criteria_met = []
        criteria_details = {}

        # Check Elo stability
        elo_stable = (
            len(self._elo_history) >= self.ELO_STABILITY_ITERATIONS and
            all(std < self.ELO_STABILITY_THRESHOLD for std in self._elo_history)
        )
        criteria_details['elo_stability'] = {
            'met': elo_stable,
            'current_std': self._elo_history[-1] if self._elo_history else float('inf'),
            'threshold': self.ELO_STABILITY_THRESHOLD,
            'history_length': len(self._elo_history),
            'required_length': self.ELO_STABILITY_ITERATIONS
        }
        if elo_stable:
            criteria_met.append('elo_stability')

        # Check ranking stability
        if len(self._ranking_history) >= self.RANKING_STABILITY_ITERATIONS:
            correlations = []
            for i in range(1, len(self._ranking_history)):
                corr = self._calculate_ranking_correlation(
                    self._ranking_history[i],
                    self._ranking_history[i-1]
                )
                correlations.append(corr)

            ranking_stable = all(c >= self.RANKING_STABILITY_THRESHOLD for c in correlations)
        else:
            ranking_stable = False
            correlations = []

        criteria_details['ranking_stability'] = {
            'met': ranking_stable,
            'recent_correlations': correlations[-3:] if correlations else [],
            'threshold': self.RANKING_STABILITY_THRESHOLD,
            'history_length': len(self._ranking_history),
            'required_length': self.RANKING_STABILITY_ITERATIONS
        }
        if ranking_stable:
            criteria_met.append('ranking_stability')

        # Check match saturation
        if len(self._info_gain_history) >= self.MATCH_SATURATION_COUNT:
            avg_info_gain = sum(self._info_gain_history) / len(self._info_gain_history)
            match_saturated = avg_info_gain < self.MATCH_SATURATION_THRESHOLD
        else:
            avg_info_gain = float('inf')
            match_saturated = False

        criteria_details['match_saturation'] = {
            'met': match_saturated,
            'avg_info_gain': avg_info_gain if avg_info_gain != float('inf') else None,
            'threshold': self.MATCH_SATURATION_THRESHOLD,
            'history_length': len(self._info_gain_history),
            'required_length': self.MATCH_SATURATION_COUNT
        }
        if match_saturated:
            criteria_met.append('match_saturation')

        # Converged if any criterion is met
        converged = len(criteria_met) > 0

        result = {
            'converged': converged,
            'criteria_met': criteria_met,
            'criteria_details': criteria_details,
            'total_matches': self._comparison_count,
            'total_hypotheses': len(self._ratings)
        }

        if converged:
            logger.info(
                f"Tournament convergence detected! Criteria met: {', '.join(criteria_met)}"
            )

        return result
