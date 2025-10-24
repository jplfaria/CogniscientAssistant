"""Configuration for tool handlers.

This module provides configurable parameters for tool behavior,
allowing tuning of thresholds and algorithms without code changes.
"""

from dataclasses import dataclass
from typing import Literal


@dataclass
class EvolutionToolConfig:
    """Configuration for evolution agent tools.

    These values can be tuned based on empirical performance data
    from tournaments and evolution success rates.
    """

    # Similarity thresholds for complementary hypothesis selection
    similarity_min: float = 0.6  # Similar enough to merge
    similarity_max: float = 0.85  # But not too similar (redundant)

    # Deduplication method for weakness extraction
    dedup_method: Literal["simple", "semantic"] = "simple"
    dedup_threshold: float = 0.75  # For semantic similarity deduplication

    # Relevance scoring for literature search
    relevance_method: Literal["keyword", "tfidf", "semantic"] = "keyword"
    relevance_threshold_high: float = 0.7  # Threshold for "high" relevance
    relevance_threshold_medium: float = 0.4  # Threshold for "medium" relevance

    # Validation thresholds
    weakness_overlap_threshold: int = 2  # Keyword overlap to consider weakness addressed
    strength_overlap_threshold: int = 2  # Keyword overlap to consider strength preserved


@dataclass
class MetaReviewToolConfig:
    """Configuration for meta-review agent tools.

    These values control aggregation behavior and pattern detection thresholds.
    """

    # Pattern frequency thresholds
    min_pattern_frequency: int = 3  # Minimum occurrences to report pattern

    # Statistical aggregation
    percentile_cutoff: float = 0.95  # For outlier detection in scores


# Default configurations
DEFAULT_EVOLUTION_CONFIG = EvolutionToolConfig()
DEFAULT_META_REVIEW_CONFIG = MetaReviewToolConfig()
