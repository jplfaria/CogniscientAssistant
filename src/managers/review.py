"""Review Manager - Central manager for review operations.

This manager encapsulates business logic for review lifecycle management,
including submitting reviews, retrieving reviews, and calculating statistics.
It is used by both CLI and MCP interfaces.
"""

import uuid
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from statistics import mean, stdev

from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent

logger = logging.getLogger(__name__)


@dataclass
class ReviewStatistics:
    """Aggregated statistics for reviews of a hypothesis."""

    hypothesis_id: str
    review_count: int
    average_correctness: float
    average_quality: float
    average_novelty: float
    average_safety: float
    average_feasibility: float
    average_overall: float
    decision_counts: Dict[str, int]
    confidence_distribution: Dict[str, int]

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "hypothesis_id": self.hypothesis_id,
            "review_count": self.review_count,
            "average_scores": {
                "correctness": self.average_correctness,
                "quality": self.average_quality,
                "novelty": self.average_novelty,
                "safety": self.average_safety,
                "feasibility": self.average_feasibility,
                "overall": self.average_overall
            },
            "decision_counts": self.decision_counts,
            "confidence_distribution": self.confidence_distribution
        }


class ReviewManager:
    """Manages review lifecycle.

    Used by BOTH CLI and MCP interfaces to provide consistent
    review management functionality.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor: SupervisorAgent
    ):
        """Initialize ReviewManager with dependencies.

        Args:
            context_memory: Context memory for state persistence
            supervisor: Supervisor agent for orchestration
        """
        self.context_memory = context_memory
        self.supervisor = supervisor

    async def submit_review(
        self,
        hypothesis_id: str,
        reviewer_agent_id: str,
        review_type: str,
        decision: str,
        scores: Dict[str, float],
        narrative_feedback: str,
        key_strengths: List[str],
        key_weaknesses: List[str],
        improvement_suggestions: List[str],
        confidence_level: str,
        assumption_decomposition: Optional[List[Dict[str, Any]]] = None,
        simulation_results: Optional[Dict[str, Any]] = None,
        literature_citations: Optional[List[Dict[str, Any]]] = None,
        time_spent_seconds: Optional[float] = None
    ) -> Dict[str, Any]:
        """Submit a new review for a hypothesis.

        Used by:
        - CLI: co-scientist review submit
        - MCP: submit_review tool

        Args:
            hypothesis_id: Hypothesis being reviewed
            reviewer_agent_id: ID of agent submitting review
            review_type: Type of review (initial, full, deep_verification, etc.)
            decision: Review decision (accept, reject, revise)
            scores: Dictionary with correctness, quality, novelty, safety, feasibility
            narrative_feedback: Detailed review feedback
            key_strengths: List of hypothesis strengths
            key_weaknesses: List of hypothesis weaknesses
            improvement_suggestions: List of suggestions
            confidence_level: Reviewer confidence (high, medium, low)
            assumption_decomposition: Optional for deep_verification reviews
            simulation_results: Optional for simulation reviews
            literature_citations: Optional citations
            time_spent_seconds: Optional time spent on review

        Returns:
            Created review dictionary

        Raises:
            ValueError: If validation fails or hypothesis_id not found
        """
        # Validate hypothesis exists
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        hypothesis = next(
            (h for h in all_hypotheses if h.get("id") == hypothesis_id),
            None
        )

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        # Validate review type
        valid_review_types = ["initial", "full", "deep_verification",
                             "observation", "simulation", "tournament"]
        if review_type not in valid_review_types:
            raise ValueError(
                f"Invalid review_type: {review_type}. "
                f"Must be one of: {', '.join(valid_review_types)}"
            )

        # Validate decision
        valid_decisions = ["accept", "reject", "revise"]
        if decision not in valid_decisions:
            raise ValueError(
                f"Invalid decision: {decision}. "
                f"Must be one of: {', '.join(valid_decisions)}"
            )

        # Validate confidence level
        valid_confidence = ["high", "medium", "low"]
        if confidence_level not in valid_confidence:
            raise ValueError(
                f"Invalid confidence_level: {confidence_level}. "
                f"Must be one of: {', '.join(valid_confidence)}"
            )

        # Validate scores
        required_score_keys = ["correctness", "quality", "novelty",
                              "safety", "feasibility"]
        for key in required_score_keys:
            if key not in scores:
                raise ValueError(f"Missing required score: {key}")
            score = scores[key]
            if not 0.0 <= score <= 1.0:
                raise ValueError(f"Score {key} must be between 0.0 and 1.0, got {score}")

        # Validate required lists
        if not key_strengths:
            raise ValueError("key_strengths cannot be empty")
        if not key_weaknesses:
            raise ValueError("key_weaknesses cannot be empty")
        if not improvement_suggestions:
            raise ValueError("improvement_suggestions cannot be empty")

        # Validate review-type specific requirements
        if review_type == "deep_verification" and not assumption_decomposition:
            raise ValueError("deep_verification reviews must include assumption_decomposition")

        if review_type == "simulation" and not simulation_results:
            raise ValueError("simulation reviews must include simulation_results")

        # Generate review ID
        review_id = str(uuid.uuid4())

        # Create review object
        review = {
            "id": review_id,
            "hypothesis_id": hypothesis_id,
            "reviewer_agent_id": reviewer_agent_id,
            "review_type": review_type,
            "decision": decision,
            "scores": scores,
            "narrative_feedback": narrative_feedback,
            "key_strengths": key_strengths,
            "key_weaknesses": key_weaknesses,
            "improvement_suggestions": improvement_suggestions,
            "confidence_level": confidence_level,
            "assumption_decomposition": assumption_decomposition,
            "simulation_results": simulation_results,
            "literature_citations": literature_citations,
            "created_at": datetime.utcnow().isoformat(),
            "time_spent_seconds": time_spent_seconds,
            "research_id": hypothesis.get("research_id")
        }

        # Store in Context Memory
        all_reviews = await self.context_memory.get("reviews") or []
        all_reviews.append(review)
        await self.context_memory.set("reviews", all_reviews)

        # Update hypothesis review count
        hypothesis["review_count"] = hypothesis.get("review_count", 0) + 1

        # Update ELO score based on review scores
        # Simple ELO update: average review score influences rating
        avg_score = sum(scores.values()) / len(scores)
        current_elo = hypothesis.get("elo_score", 1200.0)

        # ELO adjustment: positive reviews increase, negative decrease
        # Range: -50 to +50 based on average score (0.0 to 1.0)
        elo_delta = (avg_score - 0.5) * 100  # Maps 0.0->-50, 0.5->0, 1.0->+50
        new_elo = current_elo + elo_delta
        hypothesis["elo_score"] = max(0, new_elo)  # Don't go negative

        # Save updated hypothesis
        await self.context_memory.set("hypotheses", all_hypotheses)

        logger.info(
            f"Review {review_id} submitted for hypothesis {hypothesis_id} "
            f"(decision={decision}, avg_score={avg_score:.2f}, elo_delta={elo_delta:.1f})"
        )

        return review

    async def get_reviews(
        self,
        hypothesis_id: Optional[str] = None,
        research_id: Optional[str] = None,
        review_type: Optional[str] = None,
        decision: Optional[str] = None,
        min_confidence: Optional[str] = None,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get reviews with optional filtering.

        Used by:
        - CLI: co-scientist review list
        - MCP: get_reviews tool

        Args:
            hypothesis_id: Filter by hypothesis ID
            research_id: Filter by research project ID
            review_type: Filter by review type
            decision: Filter by decision (accept, reject, revise)
            min_confidence: Minimum confidence level (high, medium, low)
            limit: Maximum number of results (default 50)

        Returns:
            List of review dictionaries matching filters
        """
        # Get all reviews
        all_reviews = await self.context_memory.get("reviews") or []

        # Apply filters
        reviews = all_reviews

        if hypothesis_id is not None:
            reviews = [r for r in reviews if r.get("hypothesis_id") == hypothesis_id]

        if research_id is not None:
            reviews = [r for r in reviews if r.get("research_id") == research_id]

        if review_type is not None:
            reviews = [r for r in reviews if r.get("review_type") == review_type]

        if decision is not None:
            reviews = [r for r in reviews if r.get("decision") == decision]

        if min_confidence is not None:
            # Confidence hierarchy: high > medium > low
            confidence_order = {"low": 0, "medium": 1, "high": 2}
            min_level = confidence_order.get(min_confidence, 0)
            reviews = [
                r for r in reviews
                if confidence_order.get(r.get("confidence_level", "low"), 0) >= min_level
            ]

        # Sort by created_at (most recent first)
        reviews.sort(key=lambda r: r.get("created_at", ""), reverse=True)

        # Limit results
        return reviews[:limit]

    async def get_review_statistics(
        self,
        hypothesis_id: str
    ) -> ReviewStatistics:
        """Calculate aggregated statistics for a hypothesis's reviews.

        Used by:
        - CLI: co-scientist review stats
        - MCP: get_review_statistics tool

        Args:
            hypothesis_id: Hypothesis identifier

        Returns:
            ReviewStatistics object with aggregated metrics

        Raises:
            ValueError: If hypothesis_id not found or no reviews exist
        """
        # Validate hypothesis exists
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        hypothesis = next(
            (h for h in all_hypotheses if h.get("id") == hypothesis_id),
            None
        )

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        # Get all reviews for this hypothesis
        reviews = await self.get_reviews(hypothesis_id=hypothesis_id, limit=1000)

        if not reviews:
            raise ValueError(f"No reviews found for hypothesis: {hypothesis_id}")

        # Calculate average scores
        correctness_scores = [r["scores"]["correctness"] for r in reviews]
        quality_scores = [r["scores"]["quality"] for r in reviews]
        novelty_scores = [r["scores"]["novelty"] for r in reviews]
        safety_scores = [r["scores"]["safety"] for r in reviews]
        feasibility_scores = [r["scores"]["feasibility"] for r in reviews]

        # Calculate overall average for each review
        overall_scores = [
            sum(r["scores"].values()) / len(r["scores"])
            for r in reviews
        ]

        # Count decisions
        decision_counts = {}
        for review in reviews:
            decision = review.get("decision", "unknown")
            decision_counts[decision] = decision_counts.get(decision, 0) + 1

        # Count confidence levels
        confidence_distribution = {}
        for review in reviews:
            confidence = review.get("confidence_level", "unknown")
            confidence_distribution[confidence] = confidence_distribution.get(confidence, 0) + 1

        return ReviewStatistics(
            hypothesis_id=hypothesis_id,
            review_count=len(reviews),
            average_correctness=mean(correctness_scores),
            average_quality=mean(quality_scores),
            average_novelty=mean(novelty_scores),
            average_safety=mean(safety_scores),
            average_feasibility=mean(feasibility_scores),
            average_overall=mean(overall_scores),
            decision_counts=decision_counts,
            confidence_distribution=confidence_distribution
        )

    async def update_review(
        self,
        review_id: str,
        **updates: Any
    ) -> Dict[str, Any]:
        """Update an existing review.

        Used by:
        - CLI: co-scientist review update
        - MCP: update_review tool

        Args:
            review_id: Review identifier
            **updates: Fields to update (scores, narrative_feedback, etc.)

        Returns:
            Updated review dictionary

        Raises:
            ValueError: If review_id not found or invalid updates
        """
        # Get all reviews
        all_reviews = await self.context_memory.get("reviews") or []

        # Find review by ID
        review_index = None
        review = None
        for i, r in enumerate(all_reviews):
            if r.get("id") == review_id:
                review_index = i
                review = r
                break

        if review is None:
            raise ValueError(f"Review not found: {review_id}")

        # Validate and apply updates
        allowed_fields = {
            "narrative_feedback", "key_strengths", "key_weaknesses",
            "improvement_suggestions", "confidence_level", "scores",
            "decision", "assumption_decomposition", "simulation_results",
            "literature_citations", "time_spent_seconds"
        }

        for field, value in updates.items():
            if field not in allowed_fields:
                raise ValueError(f"Cannot update field: {field}")

            # Validate specific fields
            if field == "scores":
                required_keys = ["correctness", "quality", "novelty",
                               "safety", "feasibility"]
                for key in required_keys:
                    if key not in value:
                        raise ValueError(f"Missing required score: {key}")
                    if not 0.0 <= value[key] <= 1.0:
                        raise ValueError(f"Score {key} must be between 0.0 and 1.0")

            if field == "decision":
                if value not in ["accept", "reject", "revise"]:
                    raise ValueError(f"Invalid decision: {value}")

            if field == "confidence_level":
                if value not in ["high", "medium", "low"]:
                    raise ValueError(f"Invalid confidence_level: {value}")

            # Apply update
            review[field] = value

        # Save updated reviews
        all_reviews[review_index] = review
        await self.context_memory.set("reviews", all_reviews)

        logger.info(f"Updated review {review_id} (fields: {', '.join(updates.keys())})")

        return review
