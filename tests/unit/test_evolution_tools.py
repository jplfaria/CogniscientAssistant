"""Unit tests for evolution agent tool handlers."""

import pytest
from unittest.mock import AsyncMock, MagicMock
from src.tools.evolution import (
    GetHypothesisWeaknessesTool,
    SearchImprovementEvidenceTool,
    GetComplementaryHypothesesTool,
    ValidateEvolvedHypothesisTool,
    GetEvolutionPrecedentsTool
)


class MockReview:
    """Mock review object."""
    def __init__(self, review_type="novelty", weaknesses=None, strengths=None, severity="medium"):
        self.review_type = review_type
        self.weaknesses = weaknesses or []
        self.strengths = strengths or []
        self.severity = severity


class MockDebate:
    """Mock tournament debate object."""
    def __init__(self, winner_id, decision_rationale):
        self.winner_id = winner_id
        self.decision_rationale = decision_rationale


class MockHypothesis:
    """Mock hypothesis object."""
    def __init__(self, id, summary, elo_rating=1200, research_goal="test goal"):
        self.id = id
        self.summary = summary
        self.elo_rating = elo_rating
        self.research_goal = research_goal


class MockEvolution:
    """Mock evolution object."""
    def __init__(
        self,
        id,
        parent_hypothesis_id,
        evolved_hypothesis_id,
        original_summary,
        evolved_summary,
        key_improvements,
        evolution_rationale
    ):
        self.id = id
        self.parent_hypothesis_id = parent_hypothesis_id
        self.evolved_hypothesis_id = evolved_hypothesis_id
        self.original_summary = original_summary
        self.evolved_summary = evolved_summary
        self.key_improvements = key_improvements
        self.evolution_rationale = evolution_rationale


class MockPaper:
    """Mock paper object."""
    def __init__(self, title, authors, year, abstract):
        self.title = title
        self.authors = authors
        self.year = year
        self.abstract = abstract


@pytest.mark.asyncio
async def test_get_hypothesis_weaknesses_tool():
    """Test weakness extraction from reviews and debates."""
    # Setup mock context
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(
            review_type="novelty",
            weaknesses=["Limited evidence", "Unclear mechanism"],
            severity="high"
        ),
        MockReview(
            review_type="correctness",
            weaknesses=["Missing citations"],
            severity="medium"
        )
    ])
    context.get_hypothesis_debates = AsyncMock(return_value=[
        MockDebate(
            winner_id="hyp_other",
            decision_rationale="Lost due to lack of experimental protocol"
        )
    ])

    tool = GetHypothesisWeaknessesTool(context)

    # Execute without focus
    result = await tool.execute({
        "hypothesis_id": "hyp_123"
    })

    assert isinstance(result, list)
    assert len(result) > 0
    assert all("description" in w for w in result)
    assert all("severity" in w for w in result)
    assert all("source" in w for w in result)

    # High severity weaknesses should be first
    assert result[0]["severity"] == "high"


@pytest.mark.asyncio
async def test_get_hypothesis_weaknesses_with_focus():
    """Test weakness extraction with specific focus."""
    context = MagicMock()
    context.get_reviews = AsyncMock(return_value=[
        MockReview(
            review_type="novelty",
            weaknesses=["Limited novelty"],
            severity="high"
        ),
        MockReview(
            review_type="correctness",
            weaknesses=["Wrong assumption"],
            severity="medium"
        )
    ])
    context.get_hypothesis_debates = AsyncMock(return_value=[])

    tool = GetHypothesisWeaknessesTool(context)

    # Execute with novelty focus
    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "focus": "novelty"
    })

    assert isinstance(result, list)
    # Should only get novelty-related weaknesses
    assert all(w["aspect"] == "novelty" for w in result if "aspect" in w)


@pytest.mark.asyncio
async def test_search_improvement_evidence_tool():
    """Test literature search for improvement evidence."""
    # Setup mock literature client
    lit_client = MagicMock()
    lit_client.search_papers = AsyncMock(return_value=[
        MockPaper(
            title="Novel approach to X",
            authors=["Smith J", "Doe A"],
            year=2023,
            abstract="This paper describes novel approach to addressing limitation in X"
        ),
        MockPaper(
            title="Mechanism of Y",
            authors=["Brown B"],
            year=2022,
            abstract="Understanding the mechanism underlying Y process"
        )
    ])

    tool = SearchImprovementEvidenceTool(lit_client)

    # Execute search
    result = await tool.execute({
        "weakness_description": "unclear mechanism",
        "domain": "biology",
        "year_filter": "2020-2024"
    })

    assert isinstance(result, list)
    assert len(result) > 0
    assert all("title" in p for p in result)
    assert all("relevance" in p for p in result)

    # Verify search was called
    lit_client.search_papers.assert_called_once()


@pytest.mark.asyncio
async def test_get_complementary_hypotheses_mergeable():
    """Test finding mergeable complementary hypotheses."""
    context = MagicMock()

    # Mock source hypothesis
    source_hyp = MockHypothesis("hyp_123", "Target protein X", research_goal="test goal")
    context.get_hypothesis = AsyncMock(return_value=source_hyp)

    # Mock complementary hypotheses
    context.get_hypotheses_by_goal = AsyncMock(return_value=[
        MockHypothesis("hyp_456", "Inhibit pathway Y", elo_rating=1300),
        MockHypothesis("hyp_789", "Activate receptor Z", elo_rating=1250)
    ])

    # Mock reviews for strengths
    context.get_reviews = AsyncMock(return_value=[
        MockReview(strengths=["Strong evidence", "Novel approach"])
    ])

    tool = GetComplementaryHypothesesTool(context, proximity_agent=None)

    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "strategy_compatibility": "mergeable"
    })

    assert isinstance(result, list)
    assert len(result) > 0
    assert all("hypothesis_id" in h for h in result)
    assert all("summary" in h for h in result)
    assert all("elo_rating" in h for h in result)


@pytest.mark.asyncio
async def test_validate_evolved_hypothesis():
    """Test validation of evolved hypothesis."""
    context = MagicMock()

    # Mock original hypothesis
    original = MockHypothesis("hyp_123", "Original hypothesis")
    context.get_hypothesis = AsyncMock(return_value=original)

    # Mock reviews with weaknesses and strengths
    context.get_reviews = AsyncMock(return_value=[
        MockReview(
            weaknesses=["Limited evidence", "Unclear mechanism"],
            strengths=["Novel approach", "Testable"]
        )
    ])

    tool = ValidateEvolvedHypothesisTool(context)

    # Evolved hypothesis that addresses weaknesses
    evolved_text = """
    This hypothesis provides strong evidence from multiple sources
    and clearly describes the mechanism through which protein X
    interacts with pathway Y. Novel approach with testable predictions.
    """

    result = await tool.execute({
        "evolved_hypothesis": evolved_text,
        "original_hypothesis_id": "hyp_123"
    })

    assert "validation_passed" in result
    assert "addressed_weaknesses" in result
    assert "unaddressed_weaknesses" in result
    assert "improvement_score" in result
    assert isinstance(result["improvement_score"], float)
    assert 0.0 <= result["improvement_score"] <= 1.0


@pytest.mark.asyncio
async def test_validate_evolved_hypothesis_with_regressions():
    """Test validation detects regressions."""
    context = MagicMock()

    original = MockHypothesis("hyp_123", "Original with strengths")
    context.get_hypothesis = AsyncMock(return_value=original)

    # Mock reviews with strengths that might be lost
    context.get_reviews = AsyncMock(return_value=[
        MockReview(
            weaknesses=["Minor issue"],
            strengths=["Novel approach", "Strong testability", "Clear protocol"]
        )
    ])

    tool = ValidateEvolvedHypothesisTool(context)

    # Evolved hypothesis that loses some strengths
    evolved_text = "Generic hypothesis without specific protocol or testing details"

    result = await tool.execute({
        "evolved_hypothesis": evolved_text,
        "original_hypothesis_id": "hyp_123"
    })

    assert "potential_regressions" in result
    # Should detect lost strengths
    assert len(result["potential_regressions"]) > 0


@pytest.mark.asyncio
async def test_get_evolution_precedents():
    """Test fetching successful evolution precedents."""
    context = MagicMock()

    # Mock evolution records
    context.get_evolutions_by_strategy = AsyncMock(return_value=[
        MockEvolution(
            id="evo_1",
            parent_hypothesis_id="hyp_old1",
            evolved_hypothesis_id="hyp_new1",
            original_summary="Old approach",
            evolved_summary="Improved approach",
            key_improvements=["Better evidence", "Clearer mechanism"],
            evolution_rationale="Added supporting literature"
        ),
        MockEvolution(
            id="evo_2",
            parent_hypothesis_id="hyp_old2",
            evolved_hypothesis_id="hyp_new2",
            original_summary="Basic idea",
            evolved_summary="Enhanced idea",
            key_improvements=["More specific"],
            evolution_rationale="Refined scope"
        )
    ])

    # Mock Elo ratings showing improvement
    async def mock_get_hypothesis(hyp_id):
        elo_map = {
            "hyp_old1": 1200,
            "hyp_new1": 1350,  # +150 improvement
            "hyp_old2": 1250,
            "hyp_new2": 1280   # +30 improvement (below threshold)
        }
        return MockHypothesis(hyp_id, "summary", elo_rating=elo_map.get(hyp_id, 1200))

    context.get_hypothesis = mock_get_hypothesis

    tool = GetEvolutionPrecedentsTool(context)

    result = await tool.execute({
        "strategy": "refine",
        "min_elo_improvement": 50.0
    })

    assert isinstance(result, list)
    # Should only include evolutions with sufficient improvement
    assert len(result) >= 1
    assert all("elo_improvement" in e for e in result)
    assert all(e["elo_improvement"] >= 50.0 for e in result)
    # Should be sorted by improvement (descending)
    if len(result) > 1:
        assert result[0]["elo_improvement"] >= result[-1]["elo_improvement"]


@pytest.mark.asyncio
async def test_get_evolution_precedents_empty():
    """Test precedents when no successful evolutions exist."""
    context = MagicMock()
    context.get_evolutions_by_strategy = AsyncMock(return_value=[])

    tool = GetEvolutionPrecedentsTool(context)

    result = await tool.execute({
        "strategy": "paradigm_shift",
        "min_elo_improvement": 100.0
    })

    assert isinstance(result, list)
    assert len(result) == 0


@pytest.mark.asyncio
async def test_weakness_tool_error_handling():
    """Test error handling in weakness extraction."""
    context = MagicMock()
    context.get_reviews = AsyncMock(side_effect=Exception("Database error"))
    context.get_hypothesis_debates = AsyncMock(return_value=[])

    tool = GetHypothesisWeaknessesTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_invalid"
    })

    assert isinstance(result, list)
    assert len(result) == 1
    assert "error" in result[0]


@pytest.mark.asyncio
async def test_complementary_hypothesis_not_found():
    """Test handling when source hypothesis not found."""
    context = MagicMock()
    context.get_hypothesis = AsyncMock(return_value=None)

    tool = GetComplementaryHypothesesTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_nonexistent",
        "strategy_compatibility": "mergeable"
    })

    assert isinstance(result, list)
    assert len(result) == 1
    assert "error" in result[0]
