"""Conversion utilities between Python models and BAML types.

This module provides centralized conversion functions to handle type transformations
between our Python data models (src/core/models.py) and BAML-generated types
(baml_client/baml_client/types.py).

Key conversions handled:
- Enum to string (e.g., HypothesisCategory.THERAPEUTIC → "Therapeutic")
- UUID to string
- datetime to ISO format string
- Python Hypothesis ↔ BAML Hypothesis
- Python ExperimentalProtocol ↔ BAML ExperimentalProtocol
- Python Citation ↔ BAML Citation
"""

from datetime import datetime
from typing import List
from uuid import UUID

from src.core.models import (
    Hypothesis as PythonHypothesis,
    ExperimentalProtocol as PythonProtocol,
    Citation as PythonCitation,
    Review as PythonReview,
    ReviewType,
    ReviewDecision,
    HypothesisCategory,
)


def python_hypothesis_to_baml(hypothesis: PythonHypothesis):
    """Convert Python Hypothesis model to BAML Hypothesis format.

    Args:
        hypothesis: Python Hypothesis object from src.core.models

    Returns:
        BAML Hypothesis object compatible with BAML function calls

    Example:
        >>> python_hyp = Hypothesis(summary="Test", category=HypothesisCategory.THERAPEUTIC, ...)
        >>> baml_hyp = python_hypothesis_to_baml(python_hyp)
        >>> await b.GenerateComparisonReasoning(baml_hyp, baml_hyp)
    """
    from baml_client.baml_client.types import (
        Hypothesis as BAMLHypothesis,
        ExperimentalProtocol as BAMLProtocol,
        Citation as BAMLCitation,
    )

    # Convert experimental protocol
    protocol = BAMLProtocol(
        objective=hypothesis.experimental_protocol.objective,
        methodology=hypothesis.experimental_protocol.methodology,
        required_resources=hypothesis.experimental_protocol.required_resources,
        timeline=hypothesis.experimental_protocol.timeline,
        success_metrics=hypothesis.experimental_protocol.success_metrics,
        potential_challenges=hypothesis.experimental_protocol.potential_challenges,
        safety_considerations=hypothesis.experimental_protocol.safety_considerations,
    )

    # Convert citations
    citations = [
        BAMLCitation(
            authors=citation.authors,
            title=citation.title,
            journal=citation.journal,
            year=citation.year,
            doi=citation.doi,
            url=citation.url,
        )
        for citation in hypothesis.supporting_evidence
    ]

    # Create BAML hypothesis with all conversions
    return BAMLHypothesis(
        id=str(hypothesis.id),  # UUID → string
        summary=hypothesis.summary,
        category=hypothesis.category.value,  # Enum → string
        full_description=hypothesis.full_description,
        novelty_claim=hypothesis.novelty_claim,
        assumptions=hypothesis.assumptions,
        reasoning=hypothesis.full_description,  # Use full description as reasoning
        experimental_protocol=protocol,
        supporting_evidence=citations,
        confidence_score=hypothesis.confidence_score,
        generation_method=hypothesis.generation_method,
        created_at=hypothesis.created_at.isoformat(),  # datetime → ISO string
        elo_rating=hypothesis.elo_rating,
        review_count=hypothesis.review_count,
        evolution_count=hypothesis.evolution_count,
    )


def baml_hypothesis_to_python(baml_hypothesis, generation_method: str = "baml_generated") -> PythonHypothesis:
    """Convert BAML Hypothesis to Python Hypothesis model.

    Args:
        baml_hypothesis: BAML Hypothesis object from BAML function response
        generation_method: Optional method to record how this was generated

    Returns:
        Python Hypothesis object compatible with our core models

    Example:
        >>> baml_result = await b.GenerateHypothesis(goal="...", ...)
        >>> python_hyp = baml_hypothesis_to_python(baml_result)
        >>> await task_queue.submit(Task(..., context={"hypothesis": python_hyp}))
    """
    from uuid import uuid4

    # Convert protocol
    protocol = PythonProtocol(
        objective=baml_hypothesis.experimental_protocol.objective,
        methodology=baml_hypothesis.experimental_protocol.methodology,
        required_resources=baml_hypothesis.experimental_protocol.required_resources,
        timeline=baml_hypothesis.experimental_protocol.timeline,
        success_metrics=baml_hypothesis.experimental_protocol.success_metrics or [],
        potential_challenges=baml_hypothesis.experimental_protocol.potential_challenges or [],
        safety_considerations=baml_hypothesis.experimental_protocol.safety_considerations or [],
    )

    # Convert citations
    citations = [
        PythonCitation(
            authors=citation.authors,
            title=citation.title,
            journal=citation.journal,
            year=citation.year,
            doi=citation.doi or "",
            url=citation.url or "",
        )
        for citation in baml_hypothesis.supporting_evidence
    ]

    # Parse category string back to enum
    category_map = {
        "mechanistic": HypothesisCategory.MECHANISTIC,
        "therapeutic": HypothesisCategory.THERAPEUTIC,
        "diagnostic": HypothesisCategory.DIAGNOSTIC,
        "biomarker": HypothesisCategory.BIOMARKER,
        "methodology": HypothesisCategory.METHODOLOGY,
        "other": HypothesisCategory.OTHER,
    }
    category = category_map.get(
        baml_hypothesis.category.lower(),
        HypothesisCategory.OTHER
    )

    # Parse datetime from ISO string
    created_at = datetime.fromisoformat(baml_hypothesis.created_at) if isinstance(baml_hypothesis.created_at, str) else baml_hypothesis.created_at

    return PythonHypothesis(
        id=uuid4(),  # Generate new UUID (BAML IDs are strings)
        summary=baml_hypothesis.summary,
        category=category,  # string → Enum
        full_description=baml_hypothesis.full_description,
        novelty_claim=baml_hypothesis.novelty_claim,
        assumptions=baml_hypothesis.assumptions or ["No assumptions provided"],
        experimental_protocol=protocol,
        supporting_evidence=citations,
        confidence_score=baml_hypothesis.confidence_score,
        generation_method=baml_hypothesis.generation_method or generation_method,
        created_at=created_at,  # ISO string → datetime
        elo_rating=baml_hypothesis.elo_rating or 1200.0,
        review_count=baml_hypothesis.review_count or 0,
        evolution_count=baml_hypothesis.evolution_count or 0,
    )


# Convenience functions for common conversions

def enum_to_string(enum_value) -> str:
    """Convert any enum to its string value.

    Args:
        enum_value: Any Python enum

    Returns:
        String representation of the enum value
    """
    return enum_value.value if hasattr(enum_value, 'value') else str(enum_value)


def uuid_to_string(uuid_value: UUID) -> str:
    """Convert UUID to string.

    Args:
        uuid_value: UUID object

    Returns:
        String representation of the UUID
    """
    return str(uuid_value)


def datetime_to_iso(dt: datetime) -> str:
    """Convert datetime to ISO format string.

    Args:
        dt: datetime object

    Returns:
        ISO format string (e.g., "2024-10-02T10:30:00")
    """
    return dt.isoformat()


def enum_to_baml_name(enum_value) -> str:
    """Convert Python enum to BAML enum name (capitalized).

    Python enums use lowercase values: ReviewType.FULL = "full"
    BAML enums use capitalized names: Full @alias("full")

    This function converts the Python enum name to match BAML's capitalized format.

    Args:
        enum_value: Python enum (e.g., ReviewType.FULL)

    Returns:
        Capitalized enum name for BAML (e.g., "Full")

    Example:
        >>> enum_to_baml_name(ReviewType.FULL)
        'Full'
        >>> enum_to_baml_name(ReviewType.DEEP_VERIFICATION)
        'DeepVerification'
    """
    # Get the enum member name (e.g., "FULL", "DEEP_VERIFICATION")
    name = enum_value.name

    # Convert SNAKE_CASE to PascalCase for BAML
    # FULL → Full
    # DEEP_VERIFICATION → DeepVerification
    parts = name.split('_')
    return ''.join(part.capitalize() for part in parts)


def python_review_to_baml(review: PythonReview):
    """Convert Python Review model to BAML Review format.

    Args:
        review: Python Review object from src.core.models

    Returns:
        BAML Review object compatible with BAML function calls

    Example:
        >>> python_review = Review(hypothesis_id=uuid4(), review_type=ReviewType.FULL, ...)
        >>> baml_review = python_review_to_baml(python_review)
        >>> await b.ExtractPatterns(hypotheses, [baml_review], ...)
    """
    from baml_client.baml_client.types import (
        Review as BAMLReview,
        ReviewScores as BAMLReviewScores,
        AssumptionDecomposition as BAMLAssumptionDecomposition,
        SimulationResults as BAMLSimulationResults,
        FailurePoint as BAMLFailurePoint,
        Citation as BAMLCitation,
    )

    # Convert scores
    scores = BAMLReviewScores(
        correctness=review.scores.correctness,
        quality=review.scores.quality,
        novelty=review.scores.novelty,
        safety=review.scores.safety,
        feasibility=review.scores.feasibility,
    )

    # Convert assumption decomposition if present
    assumption_decomposition = None
    if review.assumption_decomposition:
        assumption_decomposition = [
            BAMLAssumptionDecomposition(
                assumption=ad.assumption,
                validity=ad.validity,
                evidence=ad.evidence,
                criticality=ad.criticality,
            )
            for ad in review.assumption_decomposition
        ]

    # Convert simulation results if present
    simulation_results = None
    if review.simulation_results:
        failure_points = [
            BAMLFailurePoint(
                step=fp.step,
                probability=fp.probability,
                impact=fp.impact,
            )
            for fp in review.simulation_results.failure_points
        ]
        simulation_results = BAMLSimulationResults(
            mechanism_steps=review.simulation_results.mechanism_steps,
            failure_points=failure_points,
            predicted_outcomes=review.simulation_results.predicted_outcomes,
        )

    # Convert literature citations if present
    literature_citations = None
    if review.literature_citations:
        literature_citations = [
            BAMLCitation(
                authors=citation.authors,
                title=citation.title,
                journal=citation.journal,
                year=citation.year,
                doi=citation.doi,
                url=citation.url,
            )
            for citation in review.literature_citations
        ]

    # Create BAML review
    return BAMLReview(
        id=str(review.id),
        hypothesis_id=str(review.hypothesis_id),
        reviewer_agent_id=review.reviewer_agent_id,
        review_type=enum_to_baml_name(review.review_type),  # FULL → "Full"
        decision=enum_to_baml_name(review.decision),  # REVISE → "Revise"
        scores=scores,
        narrative_feedback=review.narrative_feedback,
        key_strengths=review.key_strengths,
        key_weaknesses=review.key_weaknesses,
        improvement_suggestions=review.improvement_suggestions,
        confidence_level=review.confidence_level,
        assumption_decomposition=assumption_decomposition,
        simulation_results=simulation_results,
        literature_citations=literature_citations,
        created_at=review.created_at.isoformat(),
        time_spent_seconds=review.time_spent_seconds,
    )
