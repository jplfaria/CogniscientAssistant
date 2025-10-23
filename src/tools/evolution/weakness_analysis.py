"""Weakness analysis tools for hypothesis evolution.

These tools extract weaknesses from reviews and search for improvement evidence.
"""

from typing import Any, Dict, List
from src.core.context_memory import ContextMemory


class GetHypothesisWeaknessesTool:
    """Extract specific weaknesses from reviews and tournament debates."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract weaknesses focusing on specific aspect if requested.

        Args:
            parameters: Dict containing:
                - hypothesis_id (str): ID of hypothesis to analyze
                - focus (str, optional): Specific aspect to focus on
                  ("novelty", "correctness", "testability", or None for all)

        Returns:
            List of weakness dictionaries with source, aspect, description, severity
        """
        hypothesis_id = parameters["hypothesis_id"]
        focus = parameters.get("focus")  # "novelty", "correctness", "testability"

        try:
            # Get reviews
            reviews = await self.context.get_reviews(hypothesis_id)

            # Get tournament debates involving this hypothesis
            debates = await self.context.get_hypothesis_debates(hypothesis_id)

            weaknesses = []

            # Extract from reviews
            for review in reviews:
                if focus and review.review_type != focus:
                    continue

                for weakness in review.weaknesses:
                    weaknesses.append({
                        "source": "review",
                        "aspect": review.review_type,
                        "description": weakness,
                        "severity": getattr(review, 'severity', 'medium')
                    })

            # Extract from debates (losses)
            for debate in debates:
                if debate.winner_id != hypothesis_id:
                    # Extract why it lost
                    weaknesses.append({
                        "source": "tournament",
                        "aspect": "comparative_weakness",
                        "description": debate.decision_rationale,
                        "severity": "high"  # Tournament loss = significant weakness
                    })

            # Deduplicate and prioritize
            unique_weaknesses = self._deduplicate_weaknesses(weaknesses)

            return sorted(
                unique_weaknesses,
                key=lambda w: {"high": 0, "medium": 1, "low": 2}[w["severity"]]
            )

        except Exception as e:
            return [{
                "error": f"Failed to extract weaknesses: {str(e)}"
            }]

    def _deduplicate_weaknesses(self, weaknesses: List[Dict]) -> List[Dict]:
        """Merge similar weakness descriptions."""
        # Simple deduplication based on first 50 characters
        seen = set()
        unique = []
        for w in weaknesses:
            key = w["description"][:50].lower()
            if key not in seen:
                seen.add(key)
                unique.append(w)
        return unique


class SearchImprovementEvidenceTool:
    """Search literature for evidence addressing specific hypothesis weaknesses."""

    def __init__(self, literature_client):
        """Initialize with literature client.

        Args:
            literature_client: Client for literature search (e.g., Semantic Scholar)
        """
        self.lit_client = literature_client

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search for papers addressing specific weakness.

        Args:
            parameters: Dict containing:
                - weakness_description (str): Description of weakness to address
                - domain (str): Scientific domain for search
                - year_filter (str, optional): Year range (e.g., "2020-2024")

        Returns:
            List of paper dictionaries with title, authors, abstract, relevance
        """
        weakness = parameters["weakness_description"]
        domain = parameters["domain"]
        year_filter = parameters.get("year_filter")

        try:
            # Craft search query targeting the weakness
            query = self._craft_improvement_query(weakness, domain)

            papers = await self.lit_client.search_papers(
                query=query,
                limit=10,
                year_filter=year_filter or "2020-2024",  # Recent papers
                min_citations=5
            )

            return [
                {
                    "title": p.title,
                    "authors": p.authors,
                    "year": p.year,
                    "abstract": p.abstract,
                    "relevance": self._assess_relevance(p, weakness)
                }
                for p in papers
            ]

        except Exception as e:
            return [{
                "error": f"Literature search failed: {str(e)}",
                "suggestion": "Proceed with cached knowledge"
            }]

    def _craft_improvement_query(self, weakness: str, domain: str) -> str:
        """Create targeted search query from weakness description.

        Args:
            weakness: Description of hypothesis weakness
            domain: Scientific domain

        Returns:
            Search query string
        """
        # Simplified query crafting - could use more sophisticated NLP
        return f"{domain} {weakness}"

    def _assess_relevance(self, paper: Any, weakness: str) -> str:
        """Quick relevance assessment based on keyword overlap.

        Args:
            paper: Paper object with abstract
            weakness: Weakness description

        Returns:
            Relevance level: "high", "medium", or "low"
        """
        weakness_lower = weakness.lower()
        abstract_lower = paper.abstract.lower()

        overlap = sum(1 for word in weakness_lower.split() if word in abstract_lower)
        if overlap > 3:
            return "high"
        elif overlap > 1:
            return "medium"
        else:
            return "low"
