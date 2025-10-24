"""Weakness analysis tools for hypothesis evolution.

These tools extract weaknesses from reviews and search for improvement evidence.
"""

from typing import Any, Dict, List, Optional
from src.core.context_memory import ContextMemory
from src.tools.config import EvolutionToolConfig, DEFAULT_EVOLUTION_CONFIG


class GetHypothesisWeaknessesTool:
    """Extract specific weaknesses from reviews and tournament debates."""

    def __init__(
        self,
        context_memory: ContextMemory,
        config: Optional[EvolutionToolConfig] = None
    ):
        """Initialize weakness analysis tool.

        Args:
            context_memory: Context memory for hypothesis and review storage
            config: Optional configuration for deduplication behavior
        """
        self.context = context_memory
        self.config = config or DEFAULT_EVOLUTION_CONFIG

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
        """Merge similar weakness descriptions.

        Uses either simple substring matching or semantic similarity
        based on configuration.

        Args:
            weaknesses: List of weakness dictionaries

        Returns:
            Deduplicated list of weaknesses
        """
        if self.config.dedup_method == "semantic":
            return self._deduplicate_semantic(weaknesses)
        else:
            return self._deduplicate_simple(weaknesses)

    def _deduplicate_simple(self, weaknesses: List[Dict]) -> List[Dict]:
        """Simple deduplication based on first 50 characters.

        Args:
            weaknesses: List of weakness dictionaries

        Returns:
            Deduplicated list using substring matching
        """
        seen = set()
        unique = []
        for w in weaknesses:
            key = w["description"][:50].lower()
            if key not in seen:
                seen.add(key)
                unique.append(w)
        return unique

    def _deduplicate_semantic(self, weaknesses: List[Dict]) -> List[Dict]:
        """Semantic deduplication using text similarity.

        Uses a simple word overlap ratio as a proxy for semantic similarity.
        In production, this could be replaced with embedding-based similarity.

        Args:
            weaknesses: List of weakness dictionaries

        Returns:
            Deduplicated list using semantic similarity
        """
        unique = []
        for w in weaknesses:
            is_duplicate = False
            w_words = set(w["description"].lower().split())

            # Check against existing unique weaknesses
            for existing in unique:
                existing_words = set(existing["description"].lower().split())

                # Jaccard similarity
                intersection = w_words & existing_words
                union = w_words | existing_words
                similarity = len(intersection) / len(union) if union else 0

                if similarity >= self.config.dedup_threshold:
                    is_duplicate = True
                    break

            if not is_duplicate:
                unique.append(w)

        return unique


class SearchImprovementEvidenceTool:
    """Search literature for evidence addressing specific hypothesis weaknesses."""

    def __init__(
        self,
        literature_client,
        config: Optional[EvolutionToolConfig] = None
    ):
        """Initialize with literature client.

        Args:
            literature_client: Client for literature search (e.g., Semantic Scholar)
            config: Optional configuration for relevance scoring behavior
        """
        self.lit_client = literature_client
        self.config = config or DEFAULT_EVOLUTION_CONFIG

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
        """Assess paper relevance to weakness.

        Uses configured relevance method: keyword, tfidf, or semantic.

        Args:
            paper: Paper object with abstract
            weakness: Weakness description

        Returns:
            Relevance level: "high", "medium", or "low"
        """
        if self.config.relevance_method == "tfidf":
            score = self._assess_relevance_tfidf(paper, weakness)
        elif self.config.relevance_method == "semantic":
            score = self._assess_relevance_semantic(paper, weakness)
        else:  # keyword (default)
            score = self._assess_relevance_keyword(paper, weakness)

        # Convert score to category
        if score >= self.config.relevance_threshold_high:
            return "high"
        elif score >= self.config.relevance_threshold_medium:
            return "medium"
        else:
            return "low"

    def _assess_relevance_keyword(self, paper: Any, weakness: str) -> float:
        """Keyword overlap relevance scoring.

        Args:
            paper: Paper object with abstract
            weakness: Weakness description

        Returns:
            Relevance score between 0 and 1
        """
        weakness_lower = weakness.lower()
        abstract_lower = paper.abstract.lower()

        weakness_words = set(weakness_lower.split())
        overlap = sum(1 for word in weakness_words if word in abstract_lower)

        # Normalize by weakness length
        return overlap / len(weakness_words) if weakness_words else 0.0

    def _assess_relevance_tfidf(self, paper: Any, weakness: str) -> float:
        """TF-IDF-inspired relevance scoring.

        Uses term frequency in abstract weighted by term rarity.
        Simplified implementation without full corpus IDF calculation.

        Args:
            paper: Paper object with abstract
            weakness: Weakness description

        Returns:
            Relevance score between 0 and 1
        """
        weakness_words = weakness.lower().split()
        abstract_words = paper.abstract.lower().split()

        # Count term frequencies in abstract
        tf_scores = []
        for term in weakness_words:
            tf = abstract_words.count(term) / len(abstract_words) if abstract_words else 0
            tf_scores.append(tf)

        # Average TF as relevance proxy
        return sum(tf_scores) / len(tf_scores) if tf_scores else 0.0

    def _assess_relevance_semantic(self, paper: Any, weakness: str) -> float:
        """Semantic similarity-based relevance scoring.

        Uses Jaccard similarity on word sets as a simple semantic proxy.
        In production, this could use actual embeddings.

        Args:
            paper: Paper object with abstract
            weakness: Weakness description

        Returns:
            Relevance score between 0 and 1
        """
        weakness_words = set(weakness.lower().split())
        abstract_words = set(paper.abstract.lower().split())

        # Jaccard similarity
        intersection = weakness_words & abstract_words
        union = weakness_words | abstract_words

        return len(intersection) / len(union) if union else 0.0
