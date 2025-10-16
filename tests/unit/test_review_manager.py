"""Unit tests for ReviewManager."""

import pytest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch

from src.managers.review import ReviewManager, ReviewStatistics
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = AsyncMock(spec=ContextMemory)
    # Default empty state
    memory.get.return_value = []
    return memory


@pytest.fixture
def mock_supervisor():
    """Create mock supervisor agent."""
    supervisor = AsyncMock(spec=SupervisorAgent)
    return supervisor


@pytest.fixture
def review_manager(mock_context_memory, mock_supervisor):
    """Create ReviewManager instance with mocked dependencies."""
    return ReviewManager(
        context_memory=mock_context_memory,
        supervisor=mock_supervisor
    )


@pytest.fixture
def sample_hypothesis():
    """Sample hypothesis for testing."""
    return {
        "id": "hyp_123",
        "research_id": "res_abc",
        "summary": "Test hypothesis",
        "category": "therapeutic",
        "elo_score": 1200.0,
        "review_count": 0,
        "status": "pending"
    }


@pytest.fixture
def sample_review_scores():
    """Sample review scores."""
    return {
        "correctness": 0.8,
        "quality": 0.7,
        "novelty": 0.9,
        "safety": 1.0,
        "feasibility": 0.6
    }


@pytest.mark.asyncio
async def test_submit_review_stores_in_memory(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test that submit_review stores review in context memory."""
    # Setup: hypothesis exists
    mock_context_memory.get.side_effect = [
        [sample_hypothesis],  # hypotheses
        [],  # reviews (empty initially)
        [sample_hypothesis]   # hypotheses (for update)
    ]

    # Submit review
    review = await review_manager.submit_review(
        hypothesis_id="hyp_123",
        reviewer_agent_id="agent_reflection",
        review_type="full",
        decision="accept",
        scores=sample_review_scores,
        narrative_feedback="This hypothesis shows promise...",
        key_strengths=["Novel approach", "Well-grounded"],
        key_weaknesses=["Needs more evidence"],
        improvement_suggestions=["Add experimental validation"],
        confidence_level="high"
    )

    # Verify review created
    assert review["hypothesis_id"] == "hyp_123"
    assert review["reviewer_agent_id"] == "agent_reflection"
    assert review["review_type"] == "full"
    assert review["decision"] == "accept"
    assert review["scores"] == sample_review_scores
    assert "id" in review
    assert "created_at" in review

    # Verify review stored in memory
    # Should call set with reviews list containing our review
    calls = mock_context_memory.set.call_args_list
    reviews_call = [c for c in calls if c[0][0] == "reviews"]
    assert len(reviews_call) == 1
    stored_reviews = reviews_call[0][0][1]
    assert len(stored_reviews) == 1
    assert stored_reviews[0]["id"] == review["id"]


@pytest.mark.asyncio
async def test_submit_review_updates_elo(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test that submit_review updates hypothesis ELO score."""
    # Setup
    mock_context_memory.get.side_effect = [
        [sample_hypothesis],  # hypotheses
        [],  # reviews
        [sample_hypothesis]   # hypotheses (for update)
    ]

    initial_elo = sample_hypothesis["elo_score"]

    # Submit review with high average score (0.8)
    await review_manager.submit_review(
        hypothesis_id="hyp_123",
        reviewer_agent_id="agent_reflection",
        review_type="full",
        decision="accept",
        scores=sample_review_scores,  # avg = 0.8
        narrative_feedback="Good hypothesis",
        key_strengths=["Strong"],
        key_weaknesses=["Minor issues"],
        improvement_suggestions=["Polish"],
        confidence_level="high"
    )

    # Verify ELO updated
    # avg_score = 0.8, elo_delta = (0.8 - 0.5) * 100 = +30
    calls = mock_context_memory.set.call_args_list
    hyp_call = [c for c in calls if c[0][0] == "hypotheses"]
    assert len(hyp_call) == 1
    updated_hypotheses = hyp_call[0][0][1]
    updated_elo = updated_hypotheses[0]["elo_score"]

    assert updated_elo > initial_elo
    expected_elo = initial_elo + 30  # (0.8 - 0.5) * 100 = 30
    assert abs(updated_elo - expected_elo) < 0.1

    # Verify review count incremented
    assert updated_hypotheses[0]["review_count"] == 1


@pytest.mark.asyncio
async def test_submit_review_hypothesis_not_found(
    review_manager,
    mock_context_memory,
    sample_review_scores
):
    """Test submit_review raises ValueError if hypothesis not found."""
    # Setup: no hypotheses
    mock_context_memory.get.return_value = []

    with pytest.raises(ValueError, match="Hypothesis not found: nonexistent"):
        await review_manager.submit_review(
            hypothesis_id="nonexistent",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_invalid_review_type(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test submit_review validates review_type."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="Invalid review_type: invalid"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="invalid",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_invalid_decision(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test submit_review validates decision."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="Invalid decision: maybe"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="maybe",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_invalid_confidence(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test submit_review validates confidence_level."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="Invalid confidence_level: extreme"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="extreme"
        )


@pytest.mark.asyncio
async def test_submit_review_missing_score(
    review_manager,
    mock_context_memory,
    sample_hypothesis
):
    """Test submit_review validates required scores."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    incomplete_scores = {
        "correctness": 0.8,
        "quality": 0.7
        # Missing novelty, safety, feasibility
    }

    with pytest.raises(ValueError, match="Missing required score: novelty"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="accept",
            scores=incomplete_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_invalid_score_range(
    review_manager,
    mock_context_memory,
    sample_hypothesis
):
    """Test submit_review validates score ranges."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    invalid_scores = {
        "correctness": 1.5,  # > 1.0
        "quality": 0.7,
        "novelty": 0.9,
        "safety": 1.0,
        "feasibility": 0.6
    }

    with pytest.raises(ValueError, match="Score correctness must be between 0.0 and 1.0"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="accept",
            scores=invalid_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_empty_strengths(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test submit_review validates key_strengths not empty."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="key_strengths cannot be empty"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="full",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=[],  # Empty
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high"
        )


@pytest.mark.asyncio
async def test_submit_review_deep_verification_requires_decomposition(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test deep_verification reviews require assumption_decomposition."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="deep_verification reviews must include assumption_decomposition"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="deep_verification",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high",
            assumption_decomposition=None  # Missing
        )


@pytest.mark.asyncio
async def test_submit_review_simulation_requires_results(
    review_manager,
    mock_context_memory,
    sample_hypothesis,
    sample_review_scores
):
    """Test simulation reviews require simulation_results."""
    mock_context_memory.get.return_value = [sample_hypothesis]

    with pytest.raises(ValueError, match="simulation reviews must include simulation_results"):
        await review_manager.submit_review(
            hypothesis_id="hyp_123",
            reviewer_agent_id="agent_reflection",
            review_type="simulation",
            decision="accept",
            scores=sample_review_scores,
            narrative_feedback="Test",
            key_strengths=["Test"],
            key_weaknesses=["Test"],
            improvement_suggestions=["Test"],
            confidence_level="high",
            simulation_results=None  # Missing
        )


@pytest.mark.asyncio
async def test_get_reviews_retrieves_all_for_hypothesis(
    review_manager,
    mock_context_memory
):
    """Test get_reviews retrieves all reviews for a hypothesis."""
    # Setup: multiple reviews for different hypotheses
    all_reviews = [
        {
            "id": "rev_1",
            "hypothesis_id": "hyp_123",
            "review_type": "full",
            "decision": "accept",
            "created_at": "2024-01-01T10:00:00"
        },
        {
            "id": "rev_2",
            "hypothesis_id": "hyp_123",
            "review_type": "initial",
            "decision": "revise",
            "created_at": "2024-01-01T11:00:00"
        },
        {
            "id": "rev_3",
            "hypothesis_id": "hyp_456",
            "review_type": "full",
            "decision": "reject",
            "created_at": "2024-01-01T12:00:00"
        }
    ]
    mock_context_memory.get.return_value = all_reviews

    # Get reviews for hyp_123
    reviews = await review_manager.get_reviews(hypothesis_id="hyp_123")

    # Should return only reviews for hyp_123
    assert len(reviews) == 2
    assert all(r["hypothesis_id"] == "hyp_123" for r in reviews)

    # Should be sorted by created_at (most recent first)
    assert reviews[0]["id"] == "rev_2"  # 11:00
    assert reviews[1]["id"] == "rev_1"  # 10:00


@pytest.mark.asyncio
async def test_get_reviews_filters_by_research_id(
    review_manager,
    mock_context_memory
):
    """Test get_reviews filters by research_id."""
    all_reviews = [
        {
            "id": "rev_1",
            "hypothesis_id": "hyp_123",
            "research_id": "res_abc",
            "created_at": "2024-01-01T10:00:00"
        },
        {
            "id": "rev_2",
            "hypothesis_id": "hyp_456",
            "research_id": "res_abc",
            "created_at": "2024-01-01T11:00:00"
        },
        {
            "id": "rev_3",
            "hypothesis_id": "hyp_789",
            "research_id": "res_xyz",
            "created_at": "2024-01-01T12:00:00"
        }
    ]
    mock_context_memory.get.return_value = all_reviews

    reviews = await review_manager.get_reviews(research_id="res_abc")

    assert len(reviews) == 2
    assert all(r["research_id"] == "res_abc" for r in reviews)


@pytest.mark.asyncio
async def test_get_reviews_filters_by_review_type(
    review_manager,
    mock_context_memory
):
    """Test get_reviews filters by review_type."""
    all_reviews = [
        {"id": "rev_1", "review_type": "full", "created_at": "2024-01-01T10:00:00"},
        {"id": "rev_2", "review_type": "initial", "created_at": "2024-01-01T11:00:00"},
        {"id": "rev_3", "review_type": "full", "created_at": "2024-01-01T12:00:00"}
    ]
    mock_context_memory.get.return_value = all_reviews

    reviews = await review_manager.get_reviews(review_type="full")

    assert len(reviews) == 2
    assert all(r["review_type"] == "full" for r in reviews)


@pytest.mark.asyncio
async def test_get_reviews_filters_by_decision(
    review_manager,
    mock_context_memory
):
    """Test get_reviews filters by decision."""
    all_reviews = [
        {"id": "rev_1", "decision": "accept", "created_at": "2024-01-01T10:00:00"},
        {"id": "rev_2", "decision": "reject", "created_at": "2024-01-01T11:00:00"},
        {"id": "rev_3", "decision": "accept", "created_at": "2024-01-01T12:00:00"}
    ]
    mock_context_memory.get.return_value = all_reviews

    reviews = await review_manager.get_reviews(decision="accept")

    assert len(reviews) == 2
    assert all(r["decision"] == "accept" for r in reviews)


@pytest.mark.asyncio
async def test_get_reviews_filters_by_min_confidence(
    review_manager,
    mock_context_memory
):
    """Test get_reviews filters by minimum confidence level."""
    all_reviews = [
        {"id": "rev_1", "confidence_level": "high", "created_at": "2024-01-01T10:00:00"},
        {"id": "rev_2", "confidence_level": "low", "created_at": "2024-01-01T11:00:00"},
        {"id": "rev_3", "confidence_level": "medium", "created_at": "2024-01-01T12:00:00"}
    ]
    mock_context_memory.get.return_value = all_reviews

    # Get reviews with medium or higher confidence
    reviews = await review_manager.get_reviews(min_confidence="medium")

    assert len(reviews) == 2
    assert reviews[0]["confidence_level"] == "medium"
    assert reviews[1]["confidence_level"] == "high"


@pytest.mark.asyncio
async def test_get_reviews_respects_limit(
    review_manager,
    mock_context_memory
):
    """Test get_reviews respects limit parameter."""
    all_reviews = [
        {"id": f"rev_{i}", "created_at": f"2024-01-01T{i:02d}:00:00"}
        for i in range(100)
    ]
    mock_context_memory.get.return_value = all_reviews

    reviews = await review_manager.get_reviews(limit=10)

    assert len(reviews) == 10


@pytest.mark.asyncio
async def test_get_review_statistics_aggregates_ratings(
    review_manager,
    mock_context_memory,
    sample_hypothesis
):
    """Test get_review_statistics aggregates review ratings correctly."""
    # Setup: hypothesis with multiple reviews
    all_reviews = [
        {
            "id": "rev_1",
            "hypothesis_id": "hyp_123",
            "scores": {
                "correctness": 0.8,
                "quality": 0.7,
                "novelty": 0.9,
                "safety": 1.0,
                "feasibility": 0.6
            },
            "decision": "accept",
            "confidence_level": "high",
            "created_at": "2024-01-01T10:00:00"
        },
        {
            "id": "rev_2",
            "hypothesis_id": "hyp_123",
            "scores": {
                "correctness": 0.6,
                "quality": 0.8,
                "novelty": 0.7,
                "safety": 0.9,
                "feasibility": 0.8
            },
            "decision": "revise",
            "confidence_level": "medium",
            "created_at": "2024-01-01T11:00:00"
        },
        {
            "id": "rev_3",
            "hypothesis_id": "hyp_123",
            "scores": {
                "correctness": 0.9,
                "quality": 0.9,
                "novelty": 0.8,
                "safety": 1.0,
                "feasibility": 0.7
            },
            "decision": "accept",
            "confidence_level": "high",
            "created_at": "2024-01-01T12:00:00"
        }
    ]

    mock_context_memory.get.side_effect = [
        [sample_hypothesis],  # hypotheses
        all_reviews  # reviews
    ]

    # Get statistics
    stats = await review_manager.get_review_statistics("hyp_123")

    # Verify aggregations
    assert stats.hypothesis_id == "hyp_123"
    assert stats.review_count == 3

    # Check average scores
    assert abs(stats.average_correctness - 0.767) < 0.01  # (0.8 + 0.6 + 0.9) / 3
    assert abs(stats.average_quality - 0.8) < 0.01  # (0.7 + 0.8 + 0.9) / 3
    assert abs(stats.average_novelty - 0.8) < 0.01  # (0.9 + 0.7 + 0.8) / 3
    assert abs(stats.average_safety - 0.967) < 0.01  # (1.0 + 0.9 + 1.0) / 3
    assert abs(stats.average_feasibility - 0.7) < 0.01  # (0.6 + 0.8 + 0.7) / 3

    # Check decision counts
    assert stats.decision_counts["accept"] == 2
    assert stats.decision_counts["revise"] == 1

    # Check confidence distribution
    assert stats.confidence_distribution["high"] == 2
    assert stats.confidence_distribution["medium"] == 1


@pytest.mark.asyncio
async def test_get_review_statistics_hypothesis_not_found(
    review_manager,
    mock_context_memory
):
    """Test get_review_statistics raises ValueError if hypothesis not found."""
    mock_context_memory.get.return_value = []

    with pytest.raises(ValueError, match="Hypothesis not found: nonexistent"):
        await review_manager.get_review_statistics("nonexistent")


@pytest.mark.asyncio
async def test_get_review_statistics_no_reviews(
    review_manager,
    mock_context_memory,
    sample_hypothesis
):
    """Test get_review_statistics raises ValueError if no reviews exist."""
    mock_context_memory.get.side_effect = [
        [sample_hypothesis],  # hypotheses
        []  # reviews (empty)
    ]

    with pytest.raises(ValueError, match="No reviews found for hypothesis: hyp_123"):
        await review_manager.get_review_statistics("hyp_123")


@pytest.mark.asyncio
async def test_update_review_success(
    review_manager,
    mock_context_memory
):
    """Test update_review successfully updates a review."""
    existing_review = {
        "id": "rev_123",
        "hypothesis_id": "hyp_456",
        "narrative_feedback": "Original feedback",
        "confidence_level": "medium",
        "scores": {
            "correctness": 0.7,
            "quality": 0.6,
            "novelty": 0.8,
            "safety": 1.0,
            "feasibility": 0.5
        }
    }
    mock_context_memory.get.return_value = [existing_review]

    # Update review
    updated_review = await review_manager.update_review(
        review_id="rev_123",
        narrative_feedback="Updated feedback",
        confidence_level="high"
    )

    # Verify updates applied
    assert updated_review["narrative_feedback"] == "Updated feedback"
    assert updated_review["confidence_level"] == "high"

    # Verify saved to memory
    mock_context_memory.set.assert_called_once()
    call_args = mock_context_memory.set.call_args[0]
    assert call_args[0] == "reviews"
    assert len(call_args[1]) == 1
    assert call_args[1][0]["narrative_feedback"] == "Updated feedback"


@pytest.mark.asyncio
async def test_update_review_not_found(
    review_manager,
    mock_context_memory
):
    """Test update_review raises ValueError if review not found."""
    mock_context_memory.get.return_value = []

    with pytest.raises(ValueError, match="Review not found: nonexistent"):
        await review_manager.update_review(
            review_id="nonexistent",
            narrative_feedback="Test"
        )


@pytest.mark.asyncio
async def test_update_review_invalid_field(
    review_manager,
    mock_context_memory
):
    """Test update_review rejects invalid fields."""
    existing_review = {"id": "rev_123", "hypothesis_id": "hyp_456"}
    mock_context_memory.get.return_value = [existing_review]

    with pytest.raises(ValueError, match="Cannot update field: invalid_field"):
        await review_manager.update_review(
            review_id="rev_123",
            invalid_field="Test"
        )


@pytest.mark.asyncio
async def test_update_review_validates_scores(
    review_manager,
    mock_context_memory
):
    """Test update_review validates score updates."""
    existing_review = {
        "id": "rev_123",
        "hypothesis_id": "hyp_456",
        "scores": {
            "correctness": 0.7,
            "quality": 0.6,
            "novelty": 0.8,
            "safety": 1.0,
            "feasibility": 0.5
        }
    }
    mock_context_memory.get.return_value = [existing_review]

    # Try to update with incomplete scores
    with pytest.raises(ValueError, match="Missing required score: novelty"):
        await review_manager.update_review(
            review_id="rev_123",
            scores={"correctness": 0.9, "quality": 0.8}
        )


@pytest.mark.asyncio
async def test_update_review_validates_decision(
    review_manager,
    mock_context_memory
):
    """Test update_review validates decision values."""
    existing_review = {"id": "rev_123", "hypothesis_id": "hyp_456", "decision": "accept"}
    mock_context_memory.get.return_value = [existing_review]

    with pytest.raises(ValueError, match="Invalid decision: maybe"):
        await review_manager.update_review(
            review_id="rev_123",
            decision="maybe"
        )


@pytest.mark.asyncio
async def test_review_statistics_to_dict(sample_hypothesis):
    """Test ReviewStatistics.to_dict() serialization."""
    stats = ReviewStatistics(
        hypothesis_id="hyp_123",
        review_count=5,
        average_correctness=0.8,
        average_quality=0.7,
        average_novelty=0.9,
        average_safety=1.0,
        average_feasibility=0.6,
        average_overall=0.8,
        decision_counts={"accept": 3, "revise": 2},
        confidence_distribution={"high": 4, "medium": 1}
    )

    result = stats.to_dict()

    assert result["hypothesis_id"] == "hyp_123"
    assert result["review_count"] == 5
    assert result["average_scores"]["correctness"] == 0.8
    assert result["decision_counts"]["accept"] == 3
    assert result["confidence_distribution"]["high"] == 4
