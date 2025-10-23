"""Validation tools for evolved hypotheses.

These tools validate that evolution addresses weaknesses and provide precedent examples.
"""

from typing import Any, Dict, List
from src.core.context_memory import ContextMemory


class ValidateEvolvedHypothesisTool:
    """Validate that evolution addresses identified weaknesses."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Check if evolved hypothesis fixes identified issues.

        Args:
            parameters: Dict containing:
                - evolved_hypothesis (str): Text of evolved hypothesis
                - original_hypothesis_id (str): ID of original hypothesis

        Returns:
            Validation result with addressed/unaddressed weaknesses, regressions
        """
        evolved_text = parameters["evolved_hypothesis"]
        original_id = parameters["original_hypothesis_id"]

        try:
            # Get original hypothesis and its weaknesses
            original = await self.context.get_hypothesis(original_id)
            if not original:
                return {
                    "error": f"Original hypothesis not found: {original_id}",
                    "validation_passed": False
                }

            weaknesses = await self._get_weaknesses(original_id)

            # Check if each weakness addressed
            addressed = []
            unaddressed = []

            for weakness in weaknesses:
                if self._weakness_addressed(weakness["description"], evolved_text):
                    addressed.append(weakness["description"])
                else:
                    unaddressed.append(weakness["description"])

            # Check for regressions
            regressions = await self._check_regressions(original, evolved_text)

            return {
                "validation_passed": len(unaddressed) == 0 and len(regressions) == 0,
                "addressed_weaknesses": addressed,
                "unaddressed_weaknesses": unaddressed,
                "potential_regressions": regressions,
                "improvement_score": len(addressed) / len(weaknesses) if weaknesses else 1.0
            }

        except Exception as e:
            return {
                "error": f"Validation failed: {str(e)}",
                "validation_passed": False
            }

    async def _get_weaknesses(self, hypothesis_id: str) -> List[Dict[str, str]]:
        """Get weaknesses from reviews.

        Args:
            hypothesis_id: ID of hypothesis

        Returns:
            List of weakness dictionaries
        """
        reviews = await self.context.get_reviews(hypothesis_id)
        weaknesses = []
        for review in reviews:
            if hasattr(review, 'weaknesses'):
                for w in review.weaknesses:
                    weaknesses.append({"description": w})
        return weaknesses

    def _weakness_addressed(self, weakness: str, evolved_text: str) -> bool:
        """Check if weakness mentioned/addressed in evolved hypothesis.

        Args:
            weakness: Weakness description
            evolved_text: Text of evolved hypothesis

        Returns:
            True if weakness appears to be addressed
        """
        # Simplified semantic check - could use embedding similarity
        weakness_keywords = set(weakness.lower().split())
        evolved_keywords = set(evolved_text.lower().split())

        # If evolved text mentions weakness concepts, likely addressed
        overlap = weakness_keywords & evolved_keywords
        return len(overlap) > 2

    async def _check_regressions(self, original: Any, evolved_text: str) -> List[str]:
        """Check if evolution loses original strengths.

        Args:
            original: Original hypothesis object
            evolved_text: Text of evolved hypothesis

        Returns:
            List of potential regressions
        """
        # Get original strengths
        reviews = await self.context.get_reviews(original.id)
        strengths = []
        for review in reviews:
            if hasattr(review, 'strengths'):
                strengths.extend(review.strengths)

        # Check if strengths still present
        regressions = []
        for strength in strengths:
            if not self._strength_preserved(strength, evolved_text):
                regressions.append(strength)

        return regressions

    def _strength_preserved(self, strength: str, evolved_text: str) -> bool:
        """Check if original strength maintained.

        Args:
            strength: Strength description
            evolved_text: Text of evolved hypothesis

        Returns:
            True if strength appears preserved
        """
        strength_keywords = set(strength.lower().split())
        evolved_keywords = set(evolved_text.lower().split())
        overlap = strength_keywords & evolved_keywords
        return len(overlap) > 2


class GetEvolutionPrecedentsTool:
    """Find successful past evolutions using same strategy."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Fetch evolution examples with positive outcomes.

        Args:
            parameters: Dict containing:
                - strategy (str): Evolution strategy to find precedents for
                - min_elo_improvement (float, optional): Minimum Elo improvement threshold

        Returns:
            List of successful evolution examples with details
        """
        strategy = parameters["strategy"]
        min_elo_improvement = parameters.get("min_elo_improvement", 50.0)

        try:
            # Get all past evolutions using this strategy
            evolutions = await self.context.get_evolutions_by_strategy(strategy)

            # Filter by success (Elo improvement)
            successful = []
            for evolution in evolutions:
                original_elo = await self._get_elo(evolution.parent_hypothesis_id)
                evolved_elo = await self._get_elo(evolution.evolved_hypothesis_id)

                if evolved_elo - original_elo >= min_elo_improvement:
                    successful.append({
                        "evolution_id": evolution.id,
                        "original_summary": evolution.original_summary,
                        "evolved_summary": evolution.evolved_summary,
                        "elo_improvement": evolved_elo - original_elo,
                        "key_changes": evolution.key_improvements,
                        "rationale": evolution.evolution_rationale
                    })

            return sorted(
                successful,
                key=lambda x: x["elo_improvement"],
                reverse=True
            )[:5]  # Top 5 precedents

        except Exception as e:
            return [{
                "error": f"Failed to fetch precedents: {str(e)}"
            }]

    async def _get_elo(self, hypothesis_id: str) -> float:
        """Get current Elo rating for hypothesis.

        Args:
            hypothesis_id: ID of hypothesis

        Returns:
            Elo rating (default 1200 if not found)
        """
        try:
            hyp = await self.context.get_hypothesis(hypothesis_id)
            return hyp.elo_rating if hyp else 1200.0
        except Exception:
            return 1200.0
