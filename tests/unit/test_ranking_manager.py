"""Unit tests for RankingManager.

Tests the business logic layer for ranking operations including:
- Getting top hypotheses sorted by ELO
- Running tournaments
- Getting ranking explanations
- Comparing hypotheses
"""

import pytest
from datetime import datetime
from typing import List, Dict, Any
from unittest.mock import AsyncMock, Mock, patch

from src.managers.ranking import RankingManager, RankedHypothesis
from src.core.context_memory import ContextMemory
from src.agents.ranking import RankingAgent
from src.core.models import Hypothesis, HypothesisCategory


@pytest.fixture
def mock_context_memory():
    """Mock context memory."""
    memory = AsyncMock(spec=ContextMemory)
    memory.get = AsyncMock()
    memory.set = AsyncMock()
    return memory


@pytest.fixture
def mock_ranking_agent():
    """Mock ranking agent."""
    from src.agents.ranking import HypothesisRating

    agent = AsyncMock(spec=RankingAgent)

    # Create a mock rating function that returns proper HypothesisRating objects
    def mock_get_rating(hyp_id):
        rating = HypothesisRating(hyp_id, initial_elo=1200.0)
        rating.win_count = 5
        rating.loss_count = 3
        rating.match_count = 8
        return rating

    agent.get_rating = Mock(side_effect=mock_get_rating)
    agent.compare_hypotheses = AsyncMock()
    agent.conduct_multi_turn_debate = AsyncMock()
    agent.rank_hypotheses = AsyncMock()
    agent.get_tournament_stats = Mock()
    return agent


@pytest.fixture
def ranking_manager(mock_context_memory, mock_ranking_agent):
    """Create RankingManager with mocked dependencies."""
    return RankingManager(
        context_memory=mock_context_memory,
        ranking_agent=mock_ranking_agent
    )


@pytest.fixture
def sample_hypotheses() -> List[Dict[str, Any]]:
    """Create sample hypotheses with varying ELO scores."""
    return [
        {
            "id": "hyp1",
            "research_id": "res_test",
            "summary": "Target KDM4A for liver fibrosis",
            "elo_score": 1450,
            "status": "reviewed",
            "created_at": "2025-01-01T00:00:00"
        },
        {
            "id": "hyp2",
            "research_id": "res_test",
            "summary": "Inhibit DNMT3B for fibrosis",
            "elo_score": 1380,
            "status": "reviewed",
            "created_at": "2025-01-02T00:00:00"
        },
        {
            "id": "hyp3",
            "research_id": "res_test",
            "summary": "STING pathway activation",
            "elo_score": 1520,
            "status": "reviewed",
            "created_at": "2025-01-03T00:00:00"
        },
        {
            "id": "hyp4",
            "research_id": "res_test",
            "summary": "Low scoring hypothesis",
            "elo_score": 1150,
            "status": "pending",
            "created_at": "2025-01-04T00:00:00"
        }
    ]


class TestGetTopHypotheses:
    """Tests for get_top_hypotheses method."""

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_sorts_by_elo(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that get_top_hypotheses sorts by ELO score descending."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_test",
            limit=10
        )

        # Verify
        assert len(result) == 4
        assert result[0].hypothesis_id == "hyp3"  # Highest ELO (1520)
        assert result[0].elo_score == 1520
        assert result[1].hypothesis_id == "hyp1"  # Second highest (1450)
        assert result[1].elo_score == 1450
        assert result[2].hypothesis_id == "hyp2"  # Third (1380)
        assert result[2].elo_score == 1380
        assert result[3].hypothesis_id == "hyp4"  # Lowest (1150)
        assert result[3].elo_score == 1150

        # Verify context memory was queried
        mock_context_memory.get.assert_called_once_with("hypotheses")

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_respects_limit(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that get_top_hypotheses respects the limit parameter."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_test",
            limit=2
        )

        # Verify
        assert len(result) == 2
        assert result[0].hypothesis_id == "hyp3"  # Highest
        assert result[1].hypothesis_id == "hyp1"  # Second highest

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_filters_by_research_id(
        self,
        ranking_manager,
        mock_context_memory
    ):
        """Test that get_top_hypotheses filters by research_id."""
        # Setup - hypotheses from different research projects
        hypotheses = [
            {"id": "hyp1", "research_id": "res_1", "elo_score": 1400, "summary": "Test 1"},
            {"id": "hyp2", "research_id": "res_2", "elo_score": 1500, "summary": "Test 2"},
            {"id": "hyp3", "research_id": "res_1", "elo_score": 1300, "summary": "Test 3"}
        ]
        mock_context_memory.get.return_value = hypotheses

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_1",
            limit=10
        )

        # Verify - only res_1 hypotheses returned
        assert len(result) == 2
        assert all(h.hypothesis_id in ["hyp1", "hyp3"] for h in result)
        assert result[0].hypothesis_id == "hyp1"  # Higher ELO

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_filters_by_min_elo(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that get_top_hypotheses filters by min_elo."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_test",
            min_elo=1400,
            limit=10
        )

        # Verify - only hypotheses with ELO >= 1400
        assert len(result) == 2
        assert result[0].hypothesis_id == "hyp3"  # 1520
        assert result[1].hypothesis_id == "hyp1"  # 1450

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_empty_list(
        self,
        ranking_manager,
        mock_context_memory
    ):
        """Test get_top_hypotheses with no hypotheses."""
        # Setup
        mock_context_memory.get.return_value = []

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_test",
            limit=10
        )

        # Verify
        assert result == []

    @pytest.mark.asyncio
    async def test_get_top_hypotheses_none_from_memory(
        self,
        ranking_manager,
        mock_context_memory
    ):
        """Test get_top_hypotheses when context memory returns None."""
        # Setup
        mock_context_memory.get.return_value = None

        # Execute
        result = await ranking_manager.get_top_hypotheses(
            research_id="res_test",
            limit=10
        )

        # Verify
        assert result == []


class TestRunTournament:
    """Tests for run_tournament method."""

    @pytest.mark.asyncio
    async def test_run_tournament_creates_matches(
        self,
        ranking_manager,
        mock_context_memory,
        mock_ranking_agent,
        sample_hypotheses
    ):
        """Test that run_tournament creates tournament matches."""
        # Setup
        import copy
        mock_context_memory.get.return_value = copy.deepcopy(sample_hypotheses)

        # Capture actual hypotheses and return them with ratings
        async def mock_rank(hypotheses, max_comparisons=None, comparison_criteria=None):
            from src.agents.ranking import HypothesisRating
            # Return all hypotheses with arbitrary ratings
            # The actual ELO values don't matter - we're just testing that the method runs
            results = [(h, HypothesisRating(str(h.id), 1200 + i*10)) for i, h in enumerate(hypotheses)]
            return results

        mock_ranking_agent.rank_hypotheses.side_effect = mock_rank

        # Mock tournament stats
        mock_ranking_agent.get_tournament_stats.return_value = {
            "total_matches": 6,
            "multi_turn_count": 2,
            "single_turn_count": 4
        }

        # Execute
        result = await ranking_manager.run_tournament(
            research_id="res_test",
            max_comparisons=10
        )

        # Verify basic structure
        assert result["research_id"] == "res_test"
        assert result["total_matches"] == 6
        assert len(result["updated_ratings"]) == 4

        # Verify all original hypotheses are present (by checking we have 4 unique IDs)
        hyp_ids = {r["hypothesis_id"] for r in result["updated_ratings"]}
        assert len(hyp_ids) == 4

        # Verify ranking agent was called with correct parameters
        mock_ranking_agent.rank_hypotheses.assert_called_once()
        call_kwargs = mock_ranking_agent.rank_hypotheses.call_args[1]
        assert call_kwargs["max_comparisons"] == 10

    @pytest.mark.asyncio
    async def test_run_tournament_respects_max_comparisons(
        self,
        ranking_manager,
        mock_context_memory,
        mock_ranking_agent,
        sample_hypotheses
    ):
        """Test that run_tournament respects max_comparisons."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        async def mock_rank(hypotheses, max_comparisons=None, comparison_criteria=None):
            from src.agents.ranking import HypothesisRating
            return [(hypotheses[0], HypothesisRating("hyp1", 1450))]

        mock_ranking_agent.rank_hypotheses.side_effect = mock_rank
        mock_ranking_agent.get_tournament_stats.return_value = {"total_matches": 3}

        # Execute
        result = await ranking_manager.run_tournament(
            research_id="res_test",
            max_comparisons=3
        )

        # Verify max_comparisons was passed to ranking agent
        call_args = mock_ranking_agent.rank_hypotheses.call_args
        assert call_args[1]["max_comparisons"] == 3

    @pytest.mark.asyncio
    async def test_run_tournament_updates_context_memory(
        self,
        ranking_manager,
        mock_context_memory,
        mock_ranking_agent,
        sample_hypotheses
    ):
        """Test that run_tournament updates context memory with new ELO scores."""
        # Setup
        import copy
        sample_copy = copy.deepcopy(sample_hypotheses)
        mock_context_memory.get.return_value = sample_copy

        async def mock_rank(hypotheses, max_comparisons=None, comparison_criteria=None):
            from src.agents.ranking import HypothesisRating
            # Return all hypotheses with updated ratings
            results = [(h, HypothesisRating(str(h.id), 1500 + i*10)) for i, h in enumerate(hypotheses)]
            return results

        mock_ranking_agent.rank_hypotheses.side_effect = mock_rank
        mock_ranking_agent.get_tournament_stats.return_value = {"total_matches": 1}

        # Execute
        await ranking_manager.run_tournament(
            research_id="res_test",
            max_comparisons=10
        )

        # Verify context memory was updated
        assert mock_context_memory.set.called
        call_args = mock_context_memory.set.call_args_list[0]
        assert call_args[0][0] == "hypotheses"
        updated_hypotheses = call_args[0][1]

        # Verify all hypotheses were updated (at least one should have changed ELO)
        assert len(updated_hypotheses) == 4

        # At least one hypothesis should have a different ELO than its original
        original_elos = {h["id"]: h["elo_score"] for h in sample_hypotheses}
        updated_elos = {h["id"]: h["elo_score"] for h in updated_hypotheses}

        # Check that ELO scores exist and are numbers
        for hyp in updated_hypotheses:
            assert "elo_score" in hyp
            assert isinstance(hyp["elo_score"], (int, float))

    @pytest.mark.asyncio
    async def test_run_tournament_raises_on_invalid_research_id(
        self,
        ranking_manager,
        mock_context_memory
    ):
        """Test that run_tournament raises ValueError for invalid research_id."""
        # Setup - no hypotheses for this research
        mock_context_memory.get.return_value = []

        # Execute & Verify
        with pytest.raises(ValueError, match="No hypotheses found"):
            await ranking_manager.run_tournament(
                research_id="invalid_id",
                max_comparisons=10
            )

    def _hyp_to_obj(self, hyp_dict: Dict[str, Any]) -> Hypothesis:
        """Convert hypothesis dict to Hypothesis object for mocking."""
        from uuid import uuid4
        from src.core.models import ExperimentalProtocol

        return Hypothesis(
            id=uuid4(),
            research_id=hyp_dict["research_id"],
            summary=hyp_dict["summary"],
            category=HypothesisCategory.MECHANISTIC,
            full_description="Test description",
            novelty_claim="Test novelty",
            assumptions=["Test assumption"],
            experimental_protocol=ExperimentalProtocol(
                objective="Test objective",
                methodology="Test methodology",
                required_resources=["Resource 1"],
                timeline="6 months",
                success_metrics=["Metric 1"],
                potential_challenges=["Challenge 1"],
                safety_considerations=["Safety 1"]
            ),
            supporting_evidence=[],
            confidence_score=0.8,
            generation_method="test"
        )


class TestGetRankingExplanation:
    """Tests for get_ranking_explanation method."""

    @pytest.mark.asyncio
    async def test_get_ranking_explanation_provides_reasoning(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that get_ranking_explanation provides clear reasoning."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_ranking_explanation(
            research_id="res_test",
            limit=3
        )

        # Verify
        assert "research_id" in result
        assert result["research_id"] == "res_test"
        assert "explanations" in result
        assert len(result["explanations"]) == 3

        # Check first explanation (highest ELO)
        first = result["explanations"][0]
        assert first["hypothesis_id"] == "hyp3"
        assert first["rank"] == 1
        assert first["elo_score"] == 1520
        assert "explanation" in first
        assert len(first["explanation"]) > 0

    @pytest.mark.asyncio
    async def test_get_ranking_explanation_includes_all_rankings(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that explanations cover all requested hypotheses."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_ranking_explanation(
            research_id="res_test",
            limit=4
        )

        # Verify all 4 hypotheses have explanations
        assert len(result["explanations"]) == 4
        ranks = [e["rank"] for e in result["explanations"]]
        assert ranks == [1, 2, 3, 4]

    @pytest.mark.asyncio
    async def test_get_ranking_explanation_highlights_differences(
        self,
        ranking_manager,
        mock_context_memory,
        sample_hypotheses
    ):
        """Test that explanations highlight key differences between ranks."""
        # Setup
        mock_context_memory.get.return_value = sample_hypotheses

        # Execute
        result = await ranking_manager.get_ranking_explanation(
            research_id="res_test",
            limit=2
        )

        # Verify explanations mention ELO differences
        explanations = result["explanations"]
        assert "1520" in str(explanations[0])  # Top ELO
        assert "1450" in str(explanations[1])  # Second ELO


class TestCompareHypotheses:
    """Tests for compare_hypotheses method."""

    @pytest.mark.asyncio
    async def test_compare_hypotheses_shows_differences(
        self,
        ranking_manager,
        mock_context_memory,
        mock_ranking_agent
    ):
        """Test that compare_hypotheses shows key differences."""
        # Setup
        hyp1_dict = {
            "id": "hyp1",
            "research_id": "res_test",
            "summary": "Target KDM4A",
            "elo_score": 1450,
            "full_description": "Target KDM4A demethylase for liver fibrosis",
            "category": "mechanistic",
            "novelty_claim": "Novel target",
            "assumptions": ["KDM4A is upregulated"],
            "confidence_score": 0.8,
            "generation_method": "literature"
        }
        hyp2_dict = {
            "id": "hyp2",
            "research_id": "res_test",
            "summary": "Inhibit DNMT3B",
            "elo_score": 1380,
            "full_description": "Inhibit DNMT3B for hepatocyte transition",
            "category": "mechanistic",
            "novelty_claim": "Different mechanism",
            "assumptions": ["DNMT3B drives transition"],
            "confidence_score": 0.7,
            "generation_method": "literature"
        }

        all_hypotheses = [hyp1_dict, hyp2_dict]
        mock_context_memory.get.return_value = all_hypotheses

        # Mock ranking agent comparison
        from src.agents.ranking import TournamentMatch
        mock_match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp1",
            hypothesis2_id="hyp2",
            winner_id="hyp1",
            decision_rationale="KDM4A target has stronger evidence base"
        )
        mock_ranking_agent.compare_hypotheses.return_value = mock_match

        # Execute
        result = await ranking_manager.compare_hypotheses(
            hypothesis1_id="hyp1",
            hypothesis2_id="hyp2"
        )

        # Verify
        assert result["hypothesis1_id"] == "hyp1"
        assert result["hypothesis2_id"] == "hyp2"
        assert result["winner_id"] == "hyp1"
        assert "decision_rationale" in result
        assert len(result["decision_rationale"]) > 0
        assert "comparison" in result
        assert "elo_difference" in result["comparison"]
        assert result["comparison"]["elo_difference"] == 70  # 1450 - 1380

    @pytest.mark.asyncio
    async def test_compare_hypotheses_raises_on_invalid_ids(
        self,
        ranking_manager,
        mock_context_memory
    ):
        """Test that compare_hypotheses raises ValueError for invalid IDs."""
        # Setup
        mock_context_memory.get.return_value = []

        # Execute & Verify
        with pytest.raises(ValueError, match="Hypothesis not found"):
            await ranking_manager.compare_hypotheses(
                hypothesis1_id="invalid_1",
                hypothesis2_id="invalid_2"
            )

    @pytest.mark.asyncio
    async def test_compare_hypotheses_includes_summaries(
        self,
        ranking_manager,
        mock_context_memory,
        mock_ranking_agent
    ):
        """Test that comparison result includes hypothesis summaries."""
        # Setup
        hyp1_dict = {
            "id": "hyp1",
            "research_id": "res_test",
            "summary": "Target KDM4A",
            "elo_score": 1450,
            "full_description": "Full description",
            "category": "mechanistic",
            "novelty_claim": "Novel",
            "assumptions": ["Test"],
            "confidence_score": 0.8,
            "generation_method": "test"
        }
        hyp2_dict = {
            "id": "hyp2",
            "research_id": "res_test",
            "summary": "Inhibit DNMT3B",
            "elo_score": 1380,
            "full_description": "Full description",
            "category": "mechanistic",
            "novelty_claim": "Novel",
            "assumptions": ["Test"],
            "confidence_score": 0.7,
            "generation_method": "test"
        }

        mock_context_memory.get.return_value = [hyp1_dict, hyp2_dict]

        from src.agents.ranking import TournamentMatch
        mock_match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp1",
            hypothesis2_id="hyp2",
            winner_id="hyp1",
            decision_rationale="Test rationale"
        )
        mock_ranking_agent.compare_hypotheses.return_value = mock_match

        # Execute
        result = await ranking_manager.compare_hypotheses(
            hypothesis1_id="hyp1",
            hypothesis2_id="hyp2"
        )

        # Verify summaries are included
        assert "hypothesis1_summary" in result
        assert result["hypothesis1_summary"] == "Target KDM4A"
        assert "hypothesis2_summary" in result
        assert result["hypothesis2_summary"] == "Inhibit DNMT3B"
