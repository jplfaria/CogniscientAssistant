"""Unit tests for meta-review agent tool handlers."""

import pytest
from unittest.mock import AsyncMock, MagicMock
from src.tools.meta_review import (
    GetReviewStatisticsTool,
    GetReviewsByPatternTool
)


class MockReview:
    """Mock review object."""
    def __init__(
        self,
        hypothesis_id="hyp_123",
        review_type="novelty",
        identified_issues=None,
        novelty_score=0.7,
        correctness_score=0.8,
        testability_score=0.75,
        critique=""
    ):
        self.hypothesis_id = hypothesis_id
        self.review_type = review_type
        self.identified_issues = identified_issues or []
        self.novelty_score = novelty_score
        self.correctness_score = correctness_score
        self.testability_score = testability_score
        self.critique = critique


@pytest.mark.asyncio
async def test_get_review_statistics_by_pattern():
    """Test review statistics computation grouped by pattern."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(
            identified_issues=["blood-brain barrier", "limited evidence"],
            novelty_score=0.6,
            correctness_score=0.7
        ),
        MockReview(
            identified_issues=["blood-brain barrier", "unclear mechanism"],
            novelty_score=0.5,
            correctness_score=0.6
        ),
        MockReview(
            identified_issues=["unclear mechanism"],
            novelty_score=0.8,
            correctness_score=0.9
        )
    ])

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "pattern"
    })

    assert result["total_reviews"] == 3
    assert "pattern_frequencies" in result
    assert "average_scores" in result

    # Check pattern frequencies
    patterns = result["pattern_frequencies"]
    assert len(patterns) > 0

    # Blood-brain barrier should be most frequent (2/3 = 66.7%)
    bbb_pattern = next(p for p in patterns if "blood-brain" in p["pattern"])
    assert bbb_pattern["count"] == 2
    assert abs(bbb_pattern["percentage"] - 66.7) < 0.1

    # Check average scores
    avg_scores = result["average_scores"]
    assert "novelty" in avg_scores
    assert "correctness" in avg_scores
    assert 0 <= avg_scores["novelty"] <= 1
    assert 0 <= avg_scores["correctness"] <= 1


@pytest.mark.asyncio
async def test_get_review_statistics_by_review_type():
    """Test review statistics grouped by review type."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(review_type="novelty", novelty_score=0.6),
        MockReview(review_type="novelty", novelty_score=0.8),
        MockReview(review_type="correctness", correctness_score=0.9),
        MockReview(review_type="testability", testability_score=0.7)
    ])

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "review_type"
    })

    assert result["total_reviews"] == 4
    assert "review_type_distribution" in result
    assert "average_scores_by_type" in result

    # Check distribution
    distribution = result["review_type_distribution"]
    assert distribution["novelty"] == 2
    assert distribution["correctness"] == 1
    assert distribution["testability"] == 1


@pytest.mark.asyncio
async def test_get_review_statistics_by_hypothesis():
    """Test review statistics grouped by hypothesis."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(hypothesis_id="hyp_1", correctness_score=0.8),
        MockReview(hypothesis_id="hyp_1", correctness_score=0.9),
        MockReview(hypothesis_id="hyp_2", correctness_score=0.6)
    ])

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "hypothesis"
    })

    assert result["total_reviews"] == 3
    assert result["hypotheses_reviewed"] == 2
    assert "reviews_per_hypothesis" in result

    # Check per-hypothesis stats
    per_hyp = result["reviews_per_hypothesis"]
    assert per_hyp["hyp_1"]["count"] == 2
    assert per_hyp["hyp_2"]["count"] == 1
    assert 0 <= per_hyp["hyp_1"]["avg_score"] <= 1


@pytest.mark.asyncio
async def test_get_review_statistics_empty():
    """Test statistics with no reviews."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[])

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "pattern"
    })

    assert result["total_reviews"] == 0
    assert "message" in result


@pytest.mark.asyncio
async def test_get_review_statistics_invalid_group_by():
    """Test statistics with invalid group_by option."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(identified_issues=["test"])
    ])

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "invalid_option"
    })

    assert "error" in result
    assert "valid_options" in result


@pytest.mark.asyncio
async def test_get_reviews_by_pattern_summary():
    """Test fetching reviews by pattern (summary mode)."""
    context = MagicMock()
    context.get_all_reviews = AsyncMock(return_value=[
        MockReview(
            hypothesis_id="hyp_1",
            identified_issues=["blood-brain barrier", "unclear mechanism"],
            novelty_score=0.6
        ),
        MockReview(
            hypothesis_id="hyp_2",
            identified_issues=["blood-brain barrier"],
            correctness_score=0.8
        ),
        MockReview(
            hypothesis_id="hyp_3",
            identified_issues=["other issue"],
            novelty_score=0.9
        )
    ])

    tool = GetReviewsByPatternTool(context)

    result = await tool.execute({
        "pattern_keyword": "blood-brain",
        "min_frequency": 2,
        "include_full_text": False
    })

    assert isinstance(result, list)
    assert len(result) == 2  # Two reviews match

    # Check summary structure
    for review in result:
        assert "hypothesis_id" in review
        assert "pattern_summary" in review
        assert "scores" in review
        assert "novelty" in review["scores"]


@pytest.mark.asyncio
async def test_get_reviews_by_pattern_full_text():
    """Test fetching reviews by pattern (full text mode)."""
    context = MagicMock()
    context.get_all_reviews = AsyncMock(return_value=[
        MockReview(
            hypothesis_id="hyp_1",
            review_type="novelty",
            identified_issues=["blood-brain barrier"],
            critique="This hypothesis faces blood-brain barrier challenges..."
        ),
        MockReview(
            hypothesis_id="hyp_2",
            review_type="correctness",
            identified_issues=["blood-brain barrier"],
            critique="The blood-brain barrier limitation is significant..."
        )
    ])

    tool = GetReviewsByPatternTool(context)

    result = await tool.execute({
        "pattern_keyword": "blood-brain",
        "min_frequency": 1,
        "include_full_text": True
    })

    assert isinstance(result, list)
    assert len(result) == 2

    # Check full text structure
    for review in result:
        assert "hypothesis_id" in review
        assert "review_type" in review
        assert "full_critique" in review
        assert "pattern_mentions" in review
        assert len(review["full_critique"]) > 0


@pytest.mark.asyncio
async def test_get_reviews_by_pattern_below_threshold():
    """Test pattern search with insufficient matches."""
    context = MagicMock()
    context.get_all_reviews = AsyncMock(return_value=[
        MockReview(identified_issues=["rare pattern"]),
        MockReview(identified_issues=["other issue"])
    ])

    tool = GetReviewsByPatternTool(context)

    result = await tool.execute({
        "pattern_keyword": "rare pattern",
        "min_frequency": 5
    })

    assert isinstance(result, list)
    assert len(result) == 1
    assert "message" in result[0]
    assert "below threshold" in result[0]["message"].lower()


@pytest.mark.asyncio
async def test_get_reviews_by_pattern_case_insensitive():
    """Test pattern matching is case-insensitive."""
    context = MagicMock()
    context.get_all_reviews = AsyncMock(return_value=[
        MockReview(identified_issues=["Blood-Brain Barrier"]),
        MockReview(identified_issues=["BLOOD-BRAIN BARRIER"]),
        MockReview(identified_issues=["blood-brain barrier"])
    ])

    tool = GetReviewsByPatternTool(context)

    result = await tool.execute({
        "pattern_keyword": "BlOoD-bRaIn",
        "min_frequency": 2,
        "include_full_text": False
    })

    assert isinstance(result, list)
    assert len(result) == 3  # All three should match


@pytest.mark.asyncio
async def test_get_review_statistics_error_handling():
    """Test error handling in statistics computation."""
    context = MagicMock()
    context.get_reviews = AsyncMock(side_effect=Exception("Database error"))

    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "group_by": "pattern"
    })

    assert "error" in result
    assert "Database error" in result["error"]


@pytest.mark.asyncio
async def test_get_reviews_by_pattern_error_handling():
    """Test error handling in pattern search."""
    context = MagicMock()
    context.get_all_reviews = AsyncMock(side_effect=Exception("Query failed"))

    tool = GetReviewsByPatternTool(context)

    result = await tool.execute({
        "pattern_keyword": "test",
        "min_frequency": 1
    })

    assert isinstance(result, list)
    assert len(result) == 1
    assert "error" in result[0]
