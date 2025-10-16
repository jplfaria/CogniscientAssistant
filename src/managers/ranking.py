"""Ranking Manager - Central manager for ranking operations.

This manager encapsulates business logic for hypothesis ranking, including:
- Getting top hypotheses sorted by ELO
- Running tournaments
- Getting ranking explanations
- Comparing hypotheses

It is used by both CLI and MCP interfaces.
"""

import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass

from src.core.context_memory import ContextMemory
from src.agents.ranking import RankingAgent
from src.core.models import Hypothesis, HypothesisCategory

logger = logging.getLogger(__name__)


@dataclass
class RankedHypothesis:
    """Represents a hypothesis with its ranking information."""

    hypothesis_id: str
    rank: int
    elo_score: float
    summary: str
    win_rate: float
    match_count: int

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "hypothesis_id": self.hypothesis_id,
            "rank": self.rank,
            "elo_score": self.elo_score,
            "summary": self.summary,
            "win_rate": self.win_rate,
            "match_count": self.match_count
        }


class RankingManager:
    """Manages hypothesis ranking operations.

    Used by BOTH CLI and MCP interfaces to provide consistent
    ranking functionality.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        ranking_agent: RankingAgent
    ):
        """Initialize RankingManager with dependencies.

        Args:
            context_memory: Context memory for state persistence
            ranking_agent: Ranking agent for tournament operations
        """
        self.context_memory = context_memory
        self.ranking_agent = ranking_agent

    async def get_top_hypotheses(
        self,
        research_id: str,
        limit: int = 10,
        min_elo: Optional[float] = None
    ) -> List[RankedHypothesis]:
        """Get top-ranked hypotheses sorted by ELO score.

        Used by:
        - CLI: co-scientist ranking top
        - MCP: get_top_hypotheses tool

        Args:
            research_id: Research project identifier
            limit: Maximum number of results (default 10)
            min_elo: Optional minimum ELO score filter

        Returns:
            List of RankedHypothesis objects sorted by ELO (descending)
        """
        # Get all hypotheses from context memory
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        # Filter by research_id
        hypotheses = [
            h for h in all_hypotheses
            if h.get("research_id") == research_id
        ]

        # Apply min_elo filter if provided
        if min_elo is not None:
            hypotheses = [
                h for h in hypotheses
                if h.get("elo_score", 0) >= min_elo
            ]

        # Sort by ELO score (descending)
        hypotheses.sort(key=lambda h: h.get("elo_score", 0), reverse=True)

        # Limit results
        hypotheses = hypotheses[:limit]

        # Convert to RankedHypothesis objects
        ranked = []
        for rank, hyp in enumerate(hypotheses, start=1):
            # Get rating from ranking agent for additional stats
            rating = self.ranking_agent.get_rating(hyp["id"])

            ranked.append(RankedHypothesis(
                hypothesis_id=hyp["id"],
                rank=rank,
                elo_score=hyp.get("elo_score", 1200.0),
                summary=hyp.get("summary", ""),
                win_rate=rating.win_rate,
                match_count=rating.match_count
            ))

        logger.info(
            f"Retrieved top {len(ranked)} hypotheses for research {research_id} "
            f"(min_elo={min_elo})"
        )

        return ranked

    async def run_tournament(
        self,
        research_id: str,
        max_comparisons: Optional[int] = None,
        comparison_criteria: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Run tournament ranking for hypotheses in a research project.

        Used by:
        - CLI: co-scientist ranking tournament
        - MCP: run_tournament tool

        Args:
            research_id: Research project identifier
            max_comparisons: Optional maximum number of comparisons
            comparison_criteria: Optional list of comparison criteria

        Returns:
            Dictionary with tournament results including:
            - research_id
            - total_matches
            - updated_ratings (list of hypothesis ratings)
            - tournament_stats

        Raises:
            ValueError: If no hypotheses found for research_id
        """
        # Get all hypotheses from context memory
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        # Filter by research_id
        hypotheses_dicts = [
            h for h in all_hypotheses
            if h.get("research_id") == research_id
        ]

        if not hypotheses_dicts:
            raise ValueError(
                f"No hypotheses found for research project: {research_id}"
            )

        # Convert to Hypothesis objects for ranking agent
        # Keep track of original IDs for mapping back
        hypotheses = []
        id_mapping = {}  # Maps Hypothesis UUID to original string ID
        for h_dict in hypotheses_dicts:
            original_id = h_dict["id"]
            hyp = self._dict_to_hypothesis(h_dict)
            hypotheses.append(hyp)
            id_mapping[str(hyp.id)] = original_id

        logger.info(
            f"Starting tournament for {len(hypotheses)} hypotheses "
            f"(research={research_id}, max_comparisons={max_comparisons})"
        )

        # Run tournament using ranking agent
        ranked_results = await self.ranking_agent.rank_hypotheses(
            hypotheses=hypotheses,
            max_comparisons=max_comparisons,
            comparison_criteria=comparison_criteria
        )

        # Update context memory with new ELO scores
        for hypothesis, rating in ranked_results:
            # Map back to original ID
            original_id = id_mapping.get(str(hypothesis.id))
            if original_id:
                # Find hypothesis in all_hypotheses and update ELO
                for h_dict in all_hypotheses:
                    if h_dict["id"] == original_id:
                        h_dict["elo_score"] = rating.elo
                        break

        await self.context_memory.set("hypotheses", all_hypotheses)

        # Get tournament statistics
        tournament_stats = self.ranking_agent.get_tournament_stats()

        # Build result
        updated_ratings = []
        for hypothesis, rating in ranked_results:
            # Use original ID instead of UUID
            original_id = id_mapping.get(str(hypothesis.id), str(hypothesis.id))
            updated_ratings.append({
                "hypothesis_id": original_id,
                "elo_score": rating.elo,
                "win_count": rating.win_count,
                "loss_count": rating.loss_count,
                "match_count": rating.match_count,
                "win_rate": rating.win_rate
            })

        result = {
            "research_id": research_id,
            "total_matches": tournament_stats.get("total_matches", 0),
            "updated_ratings": updated_ratings,
            "tournament_stats": tournament_stats
        }

        logger.info(
            f"Tournament complete: {tournament_stats.get('total_matches', 0)} matches, "
            f"top ELO: {updated_ratings[0]['elo_score']:.1f}"
        )

        return result

    async def get_ranking_explanation(
        self,
        research_id: str,
        limit: int = 10
    ) -> Dict[str, Any]:
        """Get explanations for hypothesis rankings.

        Used by:
        - CLI: co-scientist ranking explain
        - MCP: get_ranking_explanation tool

        Args:
            research_id: Research project identifier
            limit: Number of top hypotheses to explain (default 10)

        Returns:
            Dictionary with:
            - research_id
            - explanations (list of ranking explanations)
        """
        # Get top hypotheses
        top_hypotheses = await self.get_top_hypotheses(
            research_id=research_id,
            limit=limit
        )

        # Generate explanations for each hypothesis
        explanations = []
        for ranked_hyp in top_hypotheses:
            explanation = self._generate_ranking_explanation(
                ranked_hyp=ranked_hyp,
                total_count=len(top_hypotheses)
            )

            explanations.append({
                "hypothesis_id": ranked_hyp.hypothesis_id,
                "rank": ranked_hyp.rank,
                "elo_score": ranked_hyp.elo_score,
                "summary": ranked_hyp.summary,
                "explanation": explanation
            })

        logger.info(
            f"Generated ranking explanations for top {len(explanations)} hypotheses "
            f"(research={research_id})"
        )

        return {
            "research_id": research_id,
            "explanations": explanations
        }

    def _generate_ranking_explanation(
        self,
        ranked_hyp: RankedHypothesis,
        total_count: int
    ) -> str:
        """Generate natural language explanation for a hypothesis ranking.

        Args:
            ranked_hyp: RankedHypothesis object
            total_count: Total number of hypotheses being explained

        Returns:
            Natural language explanation string
        """
        # Determine tier
        if ranked_hyp.rank == 1:
            tier = "top-ranked"
        elif ranked_hyp.rank <= 3:
            tier = "highly-ranked"
        elif ranked_hyp.rank <= total_count // 2:
            tier = "mid-tier"
        else:
            tier = "lower-tier"

        # Determine ELO category
        if ranked_hyp.elo_score >= 1500:
            elo_category = "exceptional"
        elif ranked_hyp.elo_score >= 1400:
            elo_category = "strong"
        elif ranked_hyp.elo_score >= 1300:
            elo_category = "good"
        elif ranked_hyp.elo_score >= 1200:
            elo_category = "moderate"
        else:
            elo_category = "developing"

        # Build explanation
        explanation = (
            f"This {tier} hypothesis (rank {ranked_hyp.rank}/{total_count}) "
            f"has an ELO score of {ranked_hyp.elo_score:.0f}, indicating "
            f"{elo_category} scientific merit. "
        )

        # Add win rate context
        if ranked_hyp.match_count > 0:
            win_rate_pct = ranked_hyp.win_rate * 100
            explanation += (
                f"It has won {win_rate_pct:.0f}% of its {ranked_hyp.match_count} "
                f"tournament matches. "
            )
        else:
            explanation += "It has not yet competed in tournament matches. "

        # Add comparative context
        if ranked_hyp.rank == 1:
            explanation += (
                "As the highest-ranked hypothesis, it represents the most "
                "promising direction for research based on tournament comparisons."
            )
        elif ranked_hyp.rank <= 3:
            explanation += (
                "This hypothesis performed very well in tournament comparisons, "
                "demonstrating strong scientific merit and feasibility."
            )
        else:
            explanation += (
                "This hypothesis shows potential but may benefit from further "
                "refinement or additional supporting evidence."
            )

        return explanation

    def _dict_to_hypothesis(self, h_dict: Dict[str, Any]) -> Hypothesis:
        """Convert hypothesis dictionary to Hypothesis object.

        Args:
            h_dict: Dictionary representation of hypothesis

        Returns:
            Hypothesis object
        """
        from uuid import UUID, uuid5, NAMESPACE_DNS

        # Ensure ID is UUID
        if isinstance(h_dict.get("id"), str):
            id_str = h_dict["id"]
            # If it's already a valid UUID string, use it
            if len(id_str) == 36 and '-' in id_str:
                try:
                    hyp_id = UUID(id_str)
                except ValueError:
                    # Not a valid UUID, generate one from the string
                    hyp_id = uuid5(NAMESPACE_DNS, id_str)
            else:
                # Generate deterministic UUID from the string ID
                hyp_id = uuid5(NAMESPACE_DNS, id_str)
        else:
            hyp_id = h_dict.get("id", UUID(int=0))

        # Create minimal experimental protocol if not present
        exp_protocol = h_dict.get("experimental_protocol")
        if not exp_protocol or not isinstance(exp_protocol, dict):
            from src.core.models import ExperimentalProtocol
            exp_protocol = ExperimentalProtocol(
                objective="Validate hypothesis",
                methodology="Standard experimental approach",
                required_resources=["Laboratory equipment"],
                timeline="6-12 months",
                success_metrics=["Statistical significance"],
                potential_challenges=["Technical complexity"],
                safety_considerations=["Standard laboratory safety"]
            )
        else:
            # Convert dict to ExperimentalProtocol
            from src.core.models import ExperimentalProtocol
            exp_protocol = ExperimentalProtocol(**exp_protocol)

        # Get supporting evidence
        supporting_evidence = h_dict.get("supporting_evidence", [])
        if not supporting_evidence:
            supporting_evidence = []

        # Create hypothesis object
        return Hypothesis(
            id=hyp_id,
            research_id=h_dict.get("research_id", "unknown"),
            summary=h_dict.get("summary", ""),
            category=HypothesisCategory(h_dict.get("category", "mechanistic")),
            full_description=h_dict.get("full_description", ""),
            novelty_claim=h_dict.get("novelty_claim", ""),
            assumptions=h_dict.get("assumptions", ["No assumptions specified"]),
            experimental_protocol=exp_protocol,
            supporting_evidence=supporting_evidence,
            confidence_score=h_dict.get("confidence_score", 0.5),
            generation_method=h_dict.get("generation_method", "unknown"),
            elo_rating=h_dict.get("elo_score", 1200.0),
            review_count=h_dict.get("review_count", 0),
            evolution_count=h_dict.get("evolution_count", 0)
        )

    async def compare_hypotheses(
        self,
        hypothesis1_id: str,
        hypothesis2_id: str,
        comparison_criteria: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Compare two hypotheses and show key differences.

        Used by:
        - CLI: co-scientist ranking compare
        - MCP: compare_hypotheses tool

        Args:
            hypothesis1_id: First hypothesis identifier
            hypothesis2_id: Second hypothesis identifier
            comparison_criteria: Optional list of comparison criteria

        Returns:
            Dictionary with comparison results including:
            - hypothesis1_id, hypothesis2_id
            - hypothesis1_summary, hypothesis2_summary
            - winner_id
            - decision_rationale
            - comparison (ELO difference, etc.)

        Raises:
            ValueError: If either hypothesis_id not found
        """
        # Get hypotheses from context memory
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        hyp1_dict = next(
            (h for h in all_hypotheses if h["id"] == hypothesis1_id),
            None
        )
        hyp2_dict = next(
            (h for h in all_hypotheses if h["id"] == hypothesis2_id),
            None
        )

        if not hyp1_dict:
            raise ValueError(f"Hypothesis not found: {hypothesis1_id}")
        if not hyp2_dict:
            raise ValueError(f"Hypothesis not found: {hypothesis2_id}")

        # Convert to Hypothesis objects
        hyp1 = self._dict_to_hypothesis(hyp1_dict)
        hyp2 = self._dict_to_hypothesis(hyp2_dict)

        logger.info(f"Comparing hypotheses: {hypothesis1_id} vs {hypothesis2_id}")

        # Perform comparison using ranking agent
        match = await self.ranking_agent.compare_hypotheses(
            hypothesis1=hyp1,
            hypothesis2=hyp2,
            comparison_criteria=comparison_criteria
        )

        # Calculate ELO difference
        elo1 = hyp1_dict.get("elo_score", 1200.0)
        elo2 = hyp2_dict.get("elo_score", 1200.0)
        elo_difference = abs(elo1 - elo2)

        # Build result
        result = {
            "hypothesis1_id": hypothesis1_id,
            "hypothesis2_id": hypothesis2_id,
            "hypothesis1_summary": hyp1_dict["summary"],
            "hypothesis2_summary": hyp2_dict["summary"],
            "winner_id": str(match.winner_id),
            "decision_rationale": match.decision_rationale,
            "comparison": {
                "elo_difference": elo_difference,
                "hypothesis1_elo": elo1,
                "hypothesis2_elo": elo2
            },
            "match_id": str(match.match_id)
        }

        logger.info(
            f"Comparison complete: {match.winner_id} won "
            f"(ELO difference: {elo_difference:.0f})"
        )

        return result
