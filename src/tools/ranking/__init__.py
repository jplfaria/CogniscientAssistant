"""Ranking-related tool handlers for tournament-based hypothesis comparison.

These tools enable the Ranking Agent to:
- Fetch hypothesis details selectively for comparison
- Access review data to inform tournament decisions
- Find similar hypotheses for meaningful pairwise matches
- Track match history and performance trends
- Update Elo ratings based on tournament results
- Record match outcomes for audit and analysis
"""

from .ranking_tools import (
    GetHypothesisDetailsTool,
    GetHypothesisReviewsTool,
    GetSimilarHypothesesTool,
    GetMatchHistoryTool,
    UpdateEloRatingTool,
    RecordMatchResultTool,
    RANKING_TOOLS
)

__all__ = [
    "GetHypothesisDetailsTool",
    "GetHypothesisReviewsTool",
    "GetSimilarHypothesesTool",
    "GetMatchHistoryTool",
    "UpdateEloRatingTool",
    "RecordMatchResultTool",
    "RANKING_TOOLS"
]
