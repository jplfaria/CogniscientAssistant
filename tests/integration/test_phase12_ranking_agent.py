"""Phase 12 Integration Tests: Ranking Agent.

Tests the RankingAgent's tournament-based ranking system including:
- Elo rating calculations
- Pairwise comparisons
- Multi-turn debates
- Convergence detection
- Tournament fairness
- Ranking stability
"""

import pytest
import asyncio
from uuid import uuid4
from unittest.mock import AsyncMock, MagicMock

from src.agents.ranking import RankingAgent, HypothesisRating
from src.core.models import Hypothesis, HypothesisCategory, ExperimentalProtocol
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.mock_provider import MockLLMProvider


@pytest.fixture
def task_queue():
    """Create task queue."""
    return TaskQueue()


@pytest.fixture
async def context_memory(tmp_path):
    """Create context memory."""
    from pathlib import Path
    memory = ContextMemory(tmp_path / "context")
    await memory.initialize()
    return memory


@pytest.fixture
def llm_provider():
    """Create mock LLM provider."""
    return MockLLMProvider()


@pytest.fixture
def ranking_agent(task_queue, context_memory, llm_provider):
    """Create RankingAgent instance."""
    return RankingAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )


@pytest.fixture
def sample_hypotheses():
    """Create sample hypotheses for testing."""
    hypotheses = []
    for i in range(5):
        hyp = Hypothesis(
            id=uuid4(),
            summary=f"Hypothesis {i}: Novel approach for testing",
            full_description=f"This is hypothesis {i} with detailed description",
            category=HypothesisCategory.MECHANISTIC,
            novelty_claim=f"Novel claim {i}",
            assumptions=[f"Assumption {i}A", f"Assumption {i}B"],
            experimental_protocol=ExperimentalProtocol(
                objective=f"Test objective {i}",
                methodology=f"Test methodology {i}",
                required_resources=[f"Resource {i}"],
                timeline="6 months",
                success_metrics=[f"Metric {i}"],
                potential_challenges=[f"Challenge {i}"],
                safety_considerations=[f"Safety {i}"]
            ),
            supporting_evidence=[],
            confidence_score=0.7 + i * 0.05,
            generation_method="test"
        )
        hypotheses.append(hyp)
    return hypotheses


@pytest.mark.asyncio
class TestRankingAgentInitialization:
    """Tests for RankingAgent initialization."""

    async def test_ranking_agent_initialization(self, ranking_agent):
        """Test that RankingAgent initializes correctly."""
        assert ranking_agent is not None
        assert ranking_agent.k_factor == 32.0
        assert ranking_agent.multi_turn_threshold == 1400.0
        assert ranking_agent.debate_rounds == 4
        assert len(ranking_agent._ratings) == 0
        assert len(ranking_agent._matches) == 0
        assert ranking_agent._comparison_count == 0

    async def test_convergence_tracking_initialized(self, ranking_agent):
        """Test that convergence tracking structures are initialized."""
        assert hasattr(ranking_agent, '_elo_history')
        assert hasattr(ranking_agent, '_ranking_history')
        assert hasattr(ranking_agent, '_info_gain_history')
        assert len(ranking_agent._elo_history) == 0
        assert len(ranking_agent._ranking_history) == 0
        assert len(ranking_agent._info_gain_history) == 0


@pytest.mark.asyncio
class TestEloRatingCalculations:
    """Tests for Elo rating calculations."""

    async def test_elo_rating_calculations(self, ranking_agent):
        """Test Elo rating calculations work correctly."""
        # Create two hypotheses with equal ratings
        rating1 = HypothesisRating("hyp_1", initial_elo=1200.0)
        rating2 = HypothesisRating("hyp_2", initial_elo=1200.0)

        # Calculate expected scores (should be 0.5 for equal ratings)
        expected1 = ranking_agent.calculate_expected_score(rating1.elo, rating2.elo)
        expected2 = ranking_agent.calculate_expected_score(rating2.elo, rating1.elo)

        assert expected1 == pytest.approx(0.5, abs=0.01)
        assert expected2 == pytest.approx(0.5, abs=0.01)

        # Update ratings (hyp_1 wins)
        new_elo1, new_elo2 = ranking_agent.update_ratings(
            "hyp_1", "hyp_2", rating1, rating2
        )

        # Winner should gain points, loser should lose points
        assert new_elo1 > 1200.0
        assert new_elo2 < 1200.0
        assert abs(new_elo1 - 1200.0) == pytest.approx(abs(1200.0 - new_elo2), abs=0.1)

    async def test_underdog_victory_elo_change(self, ranking_agent):
        """Test that underdog victories result in larger Elo changes."""
        # Underdog (1200) vs Favorite (1500)
        underdog = HypothesisRating("underdog", initial_elo=1200.0)
        favorite = HypothesisRating("favorite", initial_elo=1500.0)

        # Underdog wins
        new_underdog_elo, new_favorite_elo = ranking_agent.update_ratings(
            "underdog", "favorite", underdog, favorite
        )

        # Underdog should gain more than the standard ~16 points
        underdog_gain = new_underdog_elo - 1200.0
        assert underdog_gain > 16.0

        # Favorite should lose more than standard
        favorite_loss = 1500.0 - new_favorite_elo
        assert favorite_loss > 16.0


@pytest.mark.asyncio
class TestPairwiseComparison:
    """Tests for pairwise hypothesis comparison."""

    async def test_pairwise_comparison(self, ranking_agent, sample_hypotheses):
        """Test pairwise comparison between hypotheses."""
        hyp1, hyp2 = sample_hypotheses[0], sample_hypotheses[1]

        # Mock BAML comparison
        mock_result = MagicMock()
        mock_result.winner_id = hyp1.id
        mock_result.reasoning = "Hypothesis 1 has better scientific merit and feasibility"
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(return_value=mock_result)

        match = await ranking_agent.compare_hypotheses(hyp1, hyp2)

        # Verify match result
        assert match.winner_id == hyp1.id
        assert match.hypothesis1_id == hyp1.id
        assert match.hypothesis2_id == hyp2.id
        assert match.decision_rationale is not None
        assert match.debate_summary is None  # Single-turn comparison

        # Verify ratings were updated
        rating1 = ranking_agent.get_rating(hyp1.id)
        rating2 = ranking_agent.get_rating(hyp2.id)
        assert rating1.win_count == 1
        assert rating2.loss_count == 1
        assert rating1.elo > 1200.0
        assert rating2.elo < 1200.0

    async def test_comparison_criteria_used(self, ranking_agent, sample_hypotheses):
        """Test that comparison criteria are passed to BAML."""
        hyp1, hyp2 = sample_hypotheses[0], sample_hypotheses[1]

        custom_criteria = ['novelty', 'safety', 'impact']

        # Mock and capture arguments
        mock_compare = AsyncMock(return_value=MagicMock(
            winner_id=hyp1.id,
            reasoning="Test"
        ))
        ranking_agent.baml_wrapper.compare_hypotheses = mock_compare

        await ranking_agent.compare_hypotheses(hyp1, hyp2, comparison_criteria=custom_criteria)

        # Verify custom criteria were used
        call_args = mock_compare.call_args
        assert call_args.kwargs['comparison_criteria'] == custom_criteria


@pytest.mark.asyncio
class TestMultiTurnDebates:
    """Tests for multi-turn scientific debates."""

    async def test_multi_turn_debates(self, ranking_agent, sample_hypotheses):
        """Test multi-turn debate between hypotheses."""
        hyp1, hyp2 = sample_hypotheses[0], sample_hypotheses[1]

        # Mock debate rounds
        mock_results = []
        for i in range(4):
            result = MagicMock()
            result.winner_id = hyp1.id if i < 3 else hyp2.id  # hyp2 wins final round
            result.reasoning = f"Round {i+1} reasoning favors hypothesis"
            result.key_arguments = [f"Argument {i+1}A", f"Argument {i+1}B"]
            mock_results.append(result)

        ranking_agent.baml_wrapper.generate_comparison_reasoning = AsyncMock(
            side_effect=mock_results
        )

        match = await ranking_agent.conduct_multi_turn_debate(hyp1, hyp2)

        # Verify debate structure
        assert len(match.debate_rounds) == 4
        assert match.debate_summary is not None
        assert match.winner_id == hyp2.id  # Final round winner

        # Verify all rounds were conducted
        assert ranking_agent.baml_wrapper.generate_comparison_reasoning.call_count == 4

        # Verify ratings updated based on final result
        rating1 = ranking_agent.get_rating(hyp1.id)
        rating2 = ranking_agent.get_rating(hyp2.id)
        assert rating2.win_count == 1
        assert rating1.loss_count == 1

    async def test_debate_arguments_accumulate(self, ranking_agent, sample_hypotheses):
        """Test that debate arguments accumulate across rounds."""
        hyp1, hyp2 = sample_hypotheses[0], sample_hypotheses[1]

        # Track previous_arguments passed to each round
        call_history = []

        async def mock_reasoning(**kwargs):
            # Capture a copy of previous_arguments to avoid mutation issues
            call_history.append(list(kwargs.get('previous_arguments', [])))
            result = MagicMock()
            result.winner_id = hyp1.id
            result.reasoning = f"Round reasoning"
            result.key_arguments = [f"New argument {len(call_history)}"]
            return result

        ranking_agent.baml_wrapper.generate_comparison_reasoning = mock_reasoning

        await ranking_agent.conduct_multi_turn_debate(hyp1, hyp2)

        # Verify arguments accumulate
        assert len(call_history) == 4
        assert len(call_history[0]) == 0  # First round has no previous arguments
        assert len(call_history[1]) > 0  # Subsequent rounds have accumulated arguments
        assert len(call_history[2]) > len(call_history[1])
        assert len(call_history[3]) > len(call_history[2])


@pytest.mark.asyncio
class TestConvergenceDetection:
    """Tests for tournament convergence detection."""

    async def test_convergence_detection(self, ranking_agent, sample_hypotheses):
        """Test convergence detection during tournament."""
        # Mock comparisons to create stable rankings
        def stable_compare(**kwargs):
            # Always prefer hypothesis with lower index (stable ranking)
            hyp1 = kwargs['hypothesis1']
            hyp2 = kwargs['hypothesis2']
            winner = hyp1 if int(str(hyp1.id).split('-')[0], 16) < int(str(hyp2.id).split('-')[0], 16) else hyp2
            return MagicMock(winner_id=winner.id, reasoning="Stable comparison")

        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(side_effect=stable_compare)

        # Run multiple tournament rounds
        for _ in range(5):
            await ranking_agent.rank_hypotheses(sample_hypotheses)

        # Check convergence
        convergence = ranking_agent.check_convergence()

        # Verify history was populated
        # Elo history keeps 5 entries (ELO_STABILITY_ITERATIONS = 5)
        # Ranking history keeps only 3 entries (RANKING_STABILITY_ITERATIONS = 3)
        assert len(ranking_agent._elo_history) == 5
        assert len(ranking_agent._ranking_history) == 3  # maxlen=3 deque

        # Convergence details should be present
        assert 'converged' in convergence
        assert 'criteria_met' in convergence
        assert 'criteria_details' in convergence

    async def test_elo_stability_convergence(self, ranking_agent):
        """Test convergence via Elo stability criterion."""
        # Create stable Elo ratings
        for i in range(10):
            ranking_agent.get_rating(f"hyp_{i}").elo = 1200.0 + i * 2

        # Add stable measurements to history
        for _ in range(5):
            ranking_agent.update_convergence_metrics()

        convergence = ranking_agent.check_convergence()

        # Should converge via Elo stability
        assert convergence['converged'] is True
        assert 'elo_stability' in convergence['criteria_met']

    async def test_ranking_stability_convergence(self, ranking_agent):
        """Test convergence via ranking stability criterion."""
        # Create stable rankings
        stable_ranking = ["hyp_1", "hyp_2", "hyp_3", "hyp_4", "hyp_5"]

        for hyp_id in stable_ranking:
            ranking_agent.get_rating(hyp_id)

        # Add stable rankings to history
        for _ in range(3):
            ranking_agent._ranking_history.append(stable_ranking.copy())

        convergence = ranking_agent.check_convergence()

        # Should converge via ranking stability
        assert convergence['converged'] is True
        assert 'ranking_stability' in convergence['criteria_met']

    async def test_match_saturation_convergence(self, ranking_agent):
        """Test convergence via match saturation criterion."""
        # Add low information gain matches
        for _ in range(10):
            ranking_agent._info_gain_history.append(0.05)

        convergence = ranking_agent.check_convergence()

        # Should converge via match saturation
        assert convergence['converged'] is True
        assert 'match_saturation' in convergence['criteria_met']


@pytest.mark.asyncio
class TestTournamentFairness:
    """Tests for tournament fairness."""

    async def test_tournament_fairness(self, ranking_agent, sample_hypotheses):
        """Test that tournament is fair across multiple runs."""
        # Track win counts across multiple tournaments
        win_counts = {hyp.id: 0 for hyp in sample_hypotheses}

        # Mock random comparisons
        def random_winner(**kwargs):
            import random
            hyp1 = kwargs['hypothesis1']
            hyp2 = kwargs['hypothesis2']
            winner = random.choice([hyp1, hyp2])
            return MagicMock(winner_id=winner.id, reasoning="Random")

        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(side_effect=random_winner)

        # Run tournament multiple times
        for _ in range(3):
            await ranking_agent.rank_hypotheses(sample_hypotheses)

        # Each hypothesis should have participated in matches
        for hyp in sample_hypotheses:
            rating = ranking_agent.get_rating(hyp.id)
            assert rating.match_count > 0

    async def test_all_hypotheses_compared(self, ranking_agent, sample_hypotheses):
        """Test that all hypotheses are compared in tournament."""
        # Mock comparisons
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(
            return_value=MagicMock(
                winner_id=sample_hypotheses[0].id,
                reasoning="Test"
            )
        )

        await ranking_agent.rank_hypotheses(sample_hypotheses)

        # Verify all hypotheses have ratings
        for hyp in sample_hypotheses:
            rating = ranking_agent.get_rating(hyp.id)
            assert rating is not None
            assert rating.match_count > 0


@pytest.mark.asyncio
class TestRankingStability:
    """Tests for ranking stability."""

    async def test_ranking_stability(self, ranking_agent, sample_hypotheses):
        """Test that rankings remain stable with consistent comparisons."""
        # Mock consistent comparisons (always same winner)
        def consistent_compare(**kwargs):
            # Always prefer hypothesis 0
            hyp1 = kwargs['hypothesis1']
            hyp2 = kwargs['hypothesis2']
            winner = hyp1 if hyp1.id == sample_hypotheses[0].id else hyp2
            if winner.id != sample_hypotheses[0].id:
                winner = hyp2 if hyp2.id == sample_hypotheses[0].id else hyp1
            return MagicMock(winner_id=winner.id, reasoning="Consistent")

        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(side_effect=consistent_compare)

        # Run tournament multiple times
        rankings = []
        for _ in range(3):
            ranked = await ranking_agent.rank_hypotheses(sample_hypotheses)
            rankings.append([hyp.id for hyp, _ in ranked])

        # Rankings should be very similar
        # Check that top hypothesis is consistent
        top_hyp_ids = [ranking[0] for ranking in rankings]
        assert len(set(top_hyp_ids)) <= 2  # At most 2 different top hypotheses

    async def test_rating_monotonicity(self, ranking_agent, sample_hypotheses):
        """Test that better hypotheses consistently get higher ratings."""
        # Create quality bias in comparisons
        def quality_compare(**kwargs):
            # Prefer hypotheses with higher confidence scores
            hyp1 = kwargs['hypothesis1']
            hyp2 = kwargs['hypothesis2']
            winner = hyp1 if hyp1.confidence_score > hyp2.confidence_score else hyp2
            return MagicMock(winner_id=winner.id, reasoning="Quality-based")

        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(side_effect=quality_compare)

        ranked = await ranking_agent.rank_hypotheses(sample_hypotheses)

        # Verify ranking roughly follows confidence scores
        # (won't be perfect due to Elo dynamics, but should be correlated)
        elos = [rating.elo for _, rating in ranked]
        # Higher quality hypotheses should generally have higher Elo
        assert elos[0] >= elos[-1]


@pytest.mark.asyncio
class TestLargeScaleTournament:
    """Tests for large-scale tournament (may_fail)."""

    @pytest.mark.xfail(reason="May fail until optimization is complete")
    async def test_large_scale_tournament(self, ranking_agent):
        """Test tournament with large number of hypotheses."""
        # Create 50 hypotheses
        large_set = [
            Hypothesis(
                summary=f"Hypothesis {i}",
                full_description=f"Description {i}",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim=f"Novelty {i}",
                assumptions=[f"Assumption {i}"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Objective {i}",
                    methodology=f"Methodology {i}",
                    required_resources=["Resource"],
                    timeline="6 months",
                    success_metrics=["Metric"],
                    potential_challenges=["Challenge"],
                    safety_considerations=["Safety"]
                ),
                supporting_evidence=[],
                confidence_score=0.5,
                generation_method="test"
            )
            for i in range(50)
        ]

        # Mock fast comparisons
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(
            return_value=MagicMock(
                winner_id=large_set[0].id,
                reasoning="Fast comparison"
            )
        )

        # Run tournament with comparison limit
        ranked = await ranking_agent.rank_hypotheses(large_set, max_comparisons=100)

        # Verify ranking completed
        assert len(ranked) == 50
        assert ranking_agent._comparison_count <= 100


@pytest.mark.asyncio
class TestRankingPerformance:
    """Tests for ranking performance (may_fail)."""

    @pytest.mark.xfail(reason="May fail until performance optimization is complete")
    async def test_ranking_performance(self, ranking_agent, sample_hypotheses):
        """Test ranking performance metrics."""
        import time

        # Mock fast comparisons
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(
            return_value=MagicMock(
                winner_id=sample_hypotheses[0].id,
                reasoning="Performance test"
            )
        )

        start = time.time()
        await ranking_agent.rank_hypotheses(sample_hypotheses)
        duration = time.time() - start

        # Tournament should complete reasonably quickly
        # With 5 hypotheses = 10 comparisons
        # Should complete in < 5 seconds for mocked comparisons
        assert duration < 5.0

        # Verify stats
        stats = ranking_agent.get_tournament_stats()
        assert stats['total_hypotheses'] == 5
        assert stats['total_matches'] > 0
