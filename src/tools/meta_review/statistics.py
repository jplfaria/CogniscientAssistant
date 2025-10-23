"""Statistical analysis tools for meta-review.

These tools compute aggregate statistics and fetch reviews by patterns.
"""

from typing import Any, Dict, List, Optional
import numpy as np
from src.core.context_memory import ContextMemory


class GetReviewStatisticsTool:
    """Compute aggregate review statistics.

    Provides aggregated views of review data grouped by pattern,
    review type, or hypothesis. Supports token-efficient analysis
    by computing summaries instead of loading all review text.
    """

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Get review statistics grouped by pattern.

        Args:
            parameters: Dict containing:
                - iteration_number (int, optional): Specific iteration to analyze
                - group_by (str): How to group statistics
                  ("pattern", "review_type", "hypothesis")

        Returns:
            Statistics dictionary with pattern frequencies, average scores, etc.
        """
        iteration = parameters.get("iteration_number")
        group_by = parameters.get("group_by", "pattern")

        try:
            reviews = await self.context.get_reviews(iteration=iteration)

            if not reviews:
                return {
                    "total_reviews": 0,
                    "message": "No reviews found for specified iteration"
                }

            if group_by == "pattern":
                return self._compute_pattern_statistics(reviews)
            elif group_by == "review_type":
                return self._compute_review_type_statistics(reviews)
            elif group_by == "hypothesis":
                return self._compute_hypothesis_statistics(reviews)
            else:
                return {
                    "error": f"Unknown group_by option: {group_by}",
                    "valid_options": ["pattern", "review_type", "hypothesis"]
                }

        except Exception as e:
            return {
                "error": f"Failed to compute statistics: {str(e)}"
            }

    def _compute_pattern_statistics(self, reviews: List[Any]) -> Dict[str, Any]:
        """Compute statistics grouped by pattern.

        Args:
            reviews: List of review objects

        Returns:
            Dictionary with pattern frequencies and average scores
        """
        # Extract and count patterns
        pattern_counts = {}
        for review in reviews:
            issues = getattr(review, 'identified_issues', [])
            for issue in issues:
                pattern_counts[issue] = pattern_counts.get(issue, 0) + 1

        # Compute average scores
        scores = {
            'novelty': [],
            'correctness': [],
            'testability': []
        }

        for review in reviews:
            if hasattr(review, 'novelty_score'):
                scores['novelty'].append(review.novelty_score)
            if hasattr(review, 'correctness_score'):
                scores['correctness'].append(review.correctness_score)
            if hasattr(review, 'testability_score'):
                scores['testability'].append(review.testability_score)

        avg_scores = {
            key: float(np.mean(vals)) if vals else 0.0
            for key, vals in scores.items()
        }

        return {
            "total_reviews": len(reviews),
            "pattern_frequencies": [
                {
                    "pattern": pattern,
                    "count": count,
                    "percentage": round(count / len(reviews) * 100, 1)
                }
                for pattern, count in sorted(
                    pattern_counts.items(),
                    key=lambda x: x[1],
                    reverse=True
                )
            ],
            "average_scores": avg_scores
        }

    def _compute_review_type_statistics(self, reviews: List[Any]) -> Dict[str, Any]:
        """Compute statistics grouped by review type.

        Args:
            reviews: List of review objects

        Returns:
            Dictionary with review type distribution
        """
        by_type = {}
        for review in reviews:
            rt = getattr(review, 'review_type', 'unknown')
            if rt not in by_type:
                by_type[rt] = []
            by_type[rt].append(review)

        return {
            "total_reviews": len(reviews),
            "review_type_distribution": {
                rtype: len(revs)
                for rtype, revs in by_type.items()
            },
            "average_scores_by_type": {
                rtype: {
                    'novelty': float(np.mean([
                        getattr(r, 'novelty_score', 0) for r in revs
                    ])),
                    'correctness': float(np.mean([
                        getattr(r, 'correctness_score', 0) for r in revs
                    ]))
                }
                for rtype, revs in by_type.items()
            }
        }

    def _compute_hypothesis_statistics(self, reviews: List[Any]) -> Dict[str, Any]:
        """Compute statistics grouped by hypothesis.

        Args:
            reviews: List of review objects

        Returns:
            Dictionary with per-hypothesis statistics
        """
        by_hypothesis = {}
        for review in reviews:
            hyp_id = getattr(review, 'hypothesis_id', 'unknown')
            if hyp_id not in by_hypothesis:
                by_hypothesis[hyp_id] = []
            by_hypothesis[hyp_id].append(review)

        return {
            "total_reviews": len(reviews),
            "hypotheses_reviewed": len(by_hypothesis),
            "reviews_per_hypothesis": {
                hyp_id: {
                    'count': len(revs),
                    'avg_score': float(np.mean([
                        getattr(r, 'correctness_score', 0) for r in revs
                    ]))
                }
                for hyp_id, revs in by_hypothesis.items()
            }
        }


class GetReviewsByPatternTool:
    """Fetch reviews matching a specific pattern.

    Provides selective review loading based on pattern keywords,
    with options for summary-only or full-text retrieval.
    """

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Find reviews mentioning specific pattern.

        Args:
            parameters: Dict containing:
                - pattern_keyword (str): Pattern to search for
                - min_frequency (int, optional): Minimum occurrences required
                - include_full_text (bool, optional): Include full review text

        Returns:
            List of matching reviews (summaries or full text)
        """
        pattern = parameters["pattern_keyword"].lower()
        min_freq = parameters.get("min_frequency", 3)
        include_full = parameters.get("include_full_text", False)

        try:
            reviews = await self.context.get_all_reviews()

            # Filter by pattern
            matching = [
                r for r in reviews
                if any(pattern in (issue or "").lower()
                      for issue in getattr(r, 'identified_issues', []))
            ]

            if len(matching) < min_freq:
                return [{
                    "message": f"Pattern '{pattern}' found in only {len(matching)} reviews (below threshold {min_freq})"
                }]

            # Return summaries or full text
            if include_full:
                return [
                    {
                        "hypothesis_id": getattr(r, 'hypothesis_id', 'unknown'),
                        "review_type": getattr(r, 'review_type', 'unknown'),
                        "full_critique": getattr(r, 'critique', ''),
                        "pattern_mentions": [
                            issue for issue in getattr(r, 'identified_issues', [])
                            if pattern in (issue or "").lower()
                        ]
                    }
                    for r in matching
                ]
            else:
                # Return summaries only (token-efficient)
                return [
                    {
                        "hypothesis_id": getattr(r, 'hypothesis_id', 'unknown'),
                        "pattern_summary": getattr(r, 'identified_issues', []),
                        "scores": {
                            "novelty": getattr(r, 'novelty_score', 0),
                            "correctness": getattr(r, 'correctness_score', 0),
                            "testability": getattr(r, 'testability_score', 0)
                        }
                    }
                    for r in matching
                ]

        except Exception as e:
            return [{
                "error": f"Failed to fetch reviews: {str(e)}"
            }]
