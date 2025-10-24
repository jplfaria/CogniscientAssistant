"""Hypothesis selection tools for evolution strategies.

These tools find complementary hypotheses for combination or inspiration.
"""

from typing import Any, Dict, List, Optional
from src.core.context_memory import ContextMemory
from src.tools.config import EvolutionToolConfig, DEFAULT_EVOLUTION_CONFIG


class GetComplementaryHypothesesTool:
    """Find hypotheses suitable for combination or inspiration."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent=None,
        config: Optional[EvolutionToolConfig] = None
    ):
        """Initialize with context memory and optional proximity agent.

        Args:
            context_memory: Context memory for hypothesis storage
            proximity_agent: Optional proximity agent for similarity search
            config: Optional configuration for similarity thresholds
        """
        self.context = context_memory
        self.proximity = proximity_agent
        self.config = config or DEFAULT_EVOLUTION_CONFIG

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Find complementary hypotheses based on strategy needs.

        Args:
            parameters: Dict containing:
                - hypothesis_id (str): Source hypothesis ID
                - strategy_compatibility (str): Type of compatibility needed
                  ("mergeable", "simplifiable", "analogous")

        Returns:
            List of hypothesis dictionaries with ID, summary, Elo, similarity, strengths
        """
        hypothesis_id = parameters["hypothesis_id"]
        compatibility = parameters["strategy_compatibility"]

        try:
            # Get source hypothesis
            source_hyp = await self.context.get_hypothesis(hypothesis_id)
            if not source_hyp:
                return [{
                    "error": f"Hypothesis not found: {hypothesis_id}"
                }]

            candidates = []

            if compatibility == "mergeable":
                # Find similar hypotheses (complementary ideas)
                if self.proximity:
                    candidates = await self.proximity.get_neighbors(
                        hypothesis_id=hypothesis_id,
                        min_similarity=self.config.similarity_min,
                        max_similarity=self.config.similarity_max,
                        limit=5
                    )
                else:
                    # Fallback: get hypotheses from same research goal
                    all_hyps = await self.context.get_hypotheses_by_goal(
                        research_goal=source_hyp.research_goal
                    )
                    candidates = [h for h in all_hyps if h.id != hypothesis_id][:5]

            elif compatibility == "simplifiable":
                # Find simpler variants in same cluster
                if self.proximity and hasattr(source_hyp, 'cluster_id'):
                    candidates = await self.proximity.get_cluster_members(
                        hypothesis_id=hypothesis_id,
                        sort_by="testability_score"
                    )
                else:
                    # Fallback: get hypotheses sorted by testability
                    all_hyps = await self.context.get_hypotheses_by_goal(
                        research_goal=source_hyp.research_goal
                    )
                    candidates = sorted(
                        all_hyps,
                        key=lambda h: getattr(h, 'testability_score', 0),
                        reverse=True
                    )[:5]

            elif compatibility == "analogous":
                # Find different approach to same problem
                cluster_id = getattr(source_hyp, 'cluster_id', None)
                all_hyps = await self.context.get_hypotheses_by_goal(
                    research_goal=source_hyp.research_goal
                )
                if cluster_id:
                    candidates = [h for h in all_hyps
                                if getattr(h, 'cluster_id', None) != cluster_id][:5]
                else:
                    candidates = [h for h in all_hyps if h.id != hypothesis_id][:5]

            # Enrich with tournament data
            enriched = []
            for candidate in candidates[:5]:
                hyp = await self.context.get_hypothesis(candidate.id if hasattr(candidate, 'id') else candidate.hypothesis_id)
                enriched.append({
                    "hypothesis_id": hyp.id,
                    "summary": hyp.summary,
                    "elo_rating": hyp.elo_rating,
                    "similarity": getattr(candidate, 'similarity', None),
                    "key_strengths": await self._extract_strengths(hyp.id)
                })

            return enriched

        except Exception as e:
            return [{
                "error": f"Failed to find complementary hypotheses: {str(e)}"
            }]

    async def _extract_strengths(self, hypothesis_id: str) -> List[str]:
        """Extract strengths from reviews.

        Args:
            hypothesis_id: ID of hypothesis

        Returns:
            List of strength descriptions
        """
        try:
            reviews = await self.context.get_reviews(hypothesis_id)
            strengths = []
            for review in reviews:
                if hasattr(review, 'strengths'):
                    strengths.extend(review.strengths)
            return strengths[:3]  # Top 3 strengths
        except Exception:
            return []
