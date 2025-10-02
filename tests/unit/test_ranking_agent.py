"""Unit tests for RankingAgent."""

import pytest
import math
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, Mock, patch
from uuid import uuid4

from src.agents.ranking import RankingAgent, HypothesisRating, TournamentMatch
from src.core.models import Hypothesis, HypothesisCategory, ExperimentalProtocol
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.mock_provider import MockLLMProvider


@pytest.fixture
def mock_task_queue():
    """Create mock task queue."""
    return MagicMock(spec=TaskQueue)


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = MagicMock(spec=ContextMemory)
    memory.store = AsyncMock()
    memory.retrieve = AsyncMock(return_value=None)
    return memory


@pytest.fixture
def mock_llm_provider():
    """Create mock LLM provider."""
    return MockLLMProvider()


@pytest.fixture
def ranking_agent(mock_task_queue, mock_context_memory, mock_llm_provider):
    """Create RankingAgent instance."""
    return RankingAgent(
        task_queue=mock_task_queue,
        context_memory=mock_context_memory,
        llm_provider=mock_llm_provider
    )


@pytest.fixture
def sample_hypothesis():
    """Create sample hypothesis."""
    return Hypothesis(
        id=uuid4(),
        summary="Test hypothesis",
        full_description="This is a test hypothesis",
        category=HypothesisCategory.MECHANISTIC,
        novelty_claim="Novel approach",
        assumptions=["Assumption 1", "Assumption 2"],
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


class TestHypothesisRating:
    """Tests for HypothesisRating class."""

    def test_initialization(self):
        """Test rating initialization with defaults."""
        rating = HypothesisRating("hyp_123")

        assert rating.hypothesis_id == "hyp_123"
        assert rating.elo == 1200.0
        assert rating.win_count == 0
        assert rating.loss_count == 0
        assert rating.match_count == 0
        assert len(rating.match_history) == 0

    def test_initialization_custom_elo(self):
        """Test rating initialization with custom Elo."""
        rating = HypothesisRating("hyp_123", initial_elo=1500.0)

        assert rating.elo == 1500.0

    def test_win_rate_no_matches(self):
        """Test win rate calculation with no matches."""
        rating = HypothesisRating("hyp_123")

        assert rating.win_rate == 0.0

    def test_win_rate_with_matches(self):
        """Test win rate calculation with matches."""
        rating = HypothesisRating("hyp_123")
        rating.win_count = 3
        rating.loss_count = 2
        rating.match_count = 5

        assert rating.win_rate == 0.6

    def test_to_dict(self):
        """Test conversion to dictionary."""
        rating = HypothesisRating("hyp_123")
        rating.win_count = 2
        rating.match_count = 3
        rating.match_history = ["match_1", "match_2"]

        result = rating.to_dict()

        assert result['hypothesis_id'] == "hyp_123"
        assert result['elo'] == 1200.0
        assert result['win_count'] == 2
        assert result['match_count'] == 3
        assert result['win_rate'] == 2/3
        assert len(result['match_history']) == 2


class TestTournamentMatch:
    """Tests for TournamentMatch class."""

    def test_initialization_single_turn(self):
        """Test match initialization for single-turn comparison."""
        match = TournamentMatch(
            match_id="match_123",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",
            decision_rationale="Better scientific merit"
        )

        assert match.match_id == "match_123"
        assert match.hypothesis1_id == "hyp_1"
        assert match.hypothesis2_id == "hyp_2"
        assert match.winner_id == "hyp_1"
        assert match.decision_rationale == "Better scientific merit"
        assert match.debate_summary is None
        assert len(match.debate_rounds) == 0

    def test_initialization_multi_turn(self):
        """Test match initialization for multi-turn debate."""
        debate_rounds = [
            {'round': 1, 'winner_id': 'hyp_1', 'reasoning': 'Round 1 reasoning'},
            {'round': 2, 'winner_id': 'hyp_2', 'reasoning': 'Round 2 reasoning'}
        ]

        match = TournamentMatch(
            match_id="match_123",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",
            decision_rationale="Better overall",
            debate_summary="Debate summary",
            debate_rounds=debate_rounds
        )

        assert match.debate_summary == "Debate summary"
        assert len(match.debate_rounds) == 2

    def test_to_dict(self):
        """Test conversion to dictionary."""
        match = TournamentMatch(
            match_id="match_123",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",
            decision_rationale="Better scientific merit"
        )

        result = match.to_dict()

        assert result['match_id'] == "match_123"
        assert result['hypothesis1_id'] == "hyp_1"
        assert result['hypothesis2_id'] == "hyp_2"
        assert result['winner_id'] == "hyp_1"
        assert result['decision_rationale'] == "Better scientific merit"


class TestRankingAgent:
    """Tests for RankingAgent class."""

    def test_initialization(self, ranking_agent):
        """Test agent initialization."""
        assert ranking_agent.k_factor == 32.0
        assert ranking_agent.multi_turn_threshold == 1400.0
        assert ranking_agent.debate_rounds == 4
        assert len(ranking_agent._ratings) == 0
        assert len(ranking_agent._matches) == 0
        assert ranking_agent._comparison_count == 0

    def test_initialization_with_config(self, mock_task_queue, mock_context_memory, mock_llm_provider):
        """Test agent initialization with custom config."""
        config = {
            'k_factor': 24.0,
            'multi_turn_threshold': 1500.0,
            'debate_rounds': 5
        }

        agent = RankingAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider,
            config=config
        )

        assert agent.k_factor == 24.0
        assert agent.multi_turn_threshold == 1500.0
        assert agent.debate_rounds == 5

    def test_get_rating_new_hypothesis(self, ranking_agent):
        """Test getting rating for new hypothesis."""
        rating = ranking_agent.get_rating("hyp_123")

        assert rating.hypothesis_id == "hyp_123"
        assert rating.elo == 1200.0
        assert "hyp_123" in ranking_agent._ratings

    def test_get_rating_existing_hypothesis(self, ranking_agent):
        """Test getting rating for existing hypothesis."""
        # Create initial rating
        first_rating = ranking_agent.get_rating("hyp_123")
        first_rating.elo = 1350.0

        # Get rating again
        second_rating = ranking_agent.get_rating("hyp_123")

        assert second_rating is first_rating
        assert second_rating.elo == 1350.0

    def test_calculate_expected_score_equal_ratings(self, ranking_agent):
        """Test expected score calculation for equal ratings."""
        expected = ranking_agent.calculate_expected_score(1200.0, 1200.0)

        assert expected == pytest.approx(0.5, abs=0.001)

    def test_calculate_expected_score_higher_rating(self, ranking_agent):
        """Test expected score calculation when A has higher rating."""
        expected = ranking_agent.calculate_expected_score(1400.0, 1200.0)

        # Higher rated player should have >0.5 probability of winning
        assert expected > 0.5
        assert expected == pytest.approx(0.76, abs=0.01)

    def test_calculate_expected_score_lower_rating(self, ranking_agent):
        """Test expected score calculation when A has lower rating."""
        expected = ranking_agent.calculate_expected_score(1200.0, 1400.0)

        # Lower rated player should have <0.5 probability of winning
        assert expected < 0.5
        assert expected == pytest.approx(0.24, abs=0.01)

    def test_update_ratings_basic(self, ranking_agent):
        """Test basic rating update after a match."""
        winner_rating = HypothesisRating("hyp_1", initial_elo=1200.0)
        loser_rating = HypothesisRating("hyp_2", initial_elo=1200.0)

        new_winner_elo, new_loser_elo = ranking_agent.update_ratings(
            "hyp_1", "hyp_2", winner_rating, loser_rating
        )

        # With equal ratings, winner gains 16 points, loser loses 16 points
        assert new_winner_elo == pytest.approx(1216.0, abs=1.0)
        assert new_loser_elo == pytest.approx(1184.0, abs=1.0)
        assert winner_rating.win_count == 1
        assert winner_rating.match_count == 1
        assert loser_rating.loss_count == 1
        assert loser_rating.match_count == 1

    def test_update_ratings_underdog_wins(self, ranking_agent):
        """Test rating update when lower-rated hypothesis wins."""
        winner_rating = HypothesisRating("hyp_1", initial_elo=1200.0)
        loser_rating = HypothesisRating("hyp_2", initial_elo=1400.0)

        new_winner_elo, new_loser_elo = ranking_agent.update_ratings(
            "hyp_1", "hyp_2", winner_rating, loser_rating
        )

        # Underdog wins, so gains more points
        points_gained = new_winner_elo - 1200.0
        points_lost = 1400.0 - new_loser_elo

        assert points_gained > 16.0  # More than average gain
        assert points_lost > 16.0  # More than average loss
        assert abs(points_gained - points_lost) < 0.1  # Symmetric

    def test_update_ratings_favorite_wins(self, ranking_agent):
        """Test rating update when higher-rated hypothesis wins."""
        winner_rating = HypothesisRating("hyp_1", initial_elo=1400.0)
        loser_rating = HypothesisRating("hyp_2", initial_elo=1200.0)

        new_winner_elo, new_loser_elo = ranking_agent.update_ratings(
            "hyp_1", "hyp_2", winner_rating, loser_rating
        )

        # Favorite wins, so gains fewer points
        points_gained = new_winner_elo - 1400.0
        points_lost = 1200.0 - new_loser_elo

        assert points_gained < 16.0  # Less than average gain
        assert points_lost < 16.0  # Less than average loss

    @pytest.mark.asyncio
    async def test_compare_hypotheses(self, ranking_agent, sample_hypothesis):
        """Test single-turn hypothesis comparison."""
        hyp1 = sample_hypothesis
        hyp2 = Hypothesis(
            id=uuid4(),
            summary="Another hypothesis",
            full_description="Different approach",
            category=HypothesisCategory.THERAPEUTIC,
            novelty_claim="Different novelty",
            assumptions=["Different assumptions"],
            experimental_protocol=ExperimentalProtocol(
                objective="Different objective",
                methodology="Different methodology",
                required_resources=["Resource 1"],
                timeline="3 months",
                success_metrics=["Metric 1"],
                potential_challenges=["Challenge 1"],
                safety_considerations=["Safety 1"]
            ),
            supporting_evidence=[],
            confidence_score=0.7,
            generation_method="test"
        )

        # Mock BAML wrapper
        mock_result = MagicMock()
        mock_result.winner_id = hyp1.id
        mock_result.reasoning = "Hypothesis 1 has better scientific merit"
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(return_value=mock_result)

        match = await ranking_agent.compare_hypotheses(hyp1, hyp2)

        assert match.winner_id == hyp1.id
        assert match.hypothesis1_id == hyp1.id
        assert match.hypothesis2_id == hyp2.id
        assert match.debate_summary is None  # Single-turn has no debate
        assert ranking_agent._comparison_count == 1

        # Verify ratings were updated
        rating1 = ranking_agent.get_rating(hyp1.id)
        rating2 = ranking_agent.get_rating(hyp2.id)
        assert rating1.win_count == 1
        assert rating2.loss_count == 1

    @pytest.mark.asyncio
    async def test_conduct_multi_turn_debate(self, ranking_agent, sample_hypothesis):
        """Test multi-turn debate between hypotheses."""
        hyp1 = sample_hypothesis
        hyp2 = Hypothesis(
            id=uuid4(),
            summary="Another hypothesis",
            full_description="Different approach",
            category=HypothesisCategory.THERAPEUTIC,
            novelty_claim="Different novelty",
            assumptions=["Different assumptions"],
            experimental_protocol=ExperimentalProtocol(
                objective="Different objective",
                methodology="Different methodology",
                required_resources=["Resource 1"],
                timeline="3 months",
                success_metrics=["Metric 1"],
                potential_challenges=["Challenge 1"],
                safety_considerations=["Safety 1"]
            ),
            supporting_evidence=[],
            confidence_score=0.7,
            generation_method="test"
        )

        # Mock BAML wrapper to return results for each round
        mock_results = []
        for i in range(4):
            result = MagicMock()
            result.winner_id = hyp1.id if i % 2 == 0 else hyp2.id
            result.reasoning = f"Round {i+1} reasoning"
            result.key_arguments = [f"Argument {i+1}"]
            mock_results.append(result)

        ranking_agent.baml_wrapper.generate_comparison_reasoning = AsyncMock(
            side_effect=mock_results
        )

        match = await ranking_agent.conduct_multi_turn_debate(hyp1, hyp2)

        # Verify match structure
        assert match.winner_id == hyp2.id  # Last round winner
        assert len(match.debate_rounds) == 4
        assert match.debate_summary is not None

        # Verify all rounds were conducted
        assert ranking_agent.baml_wrapper.generate_comparison_reasoning.call_count == 4

        # Verify ratings were updated
        rating1 = ranking_agent.get_rating(hyp1.id)
        rating2 = ranking_agent.get_rating(hyp2.id)
        assert rating2.win_count == 1  # hyp2 won
        assert rating1.loss_count == 1

    @pytest.mark.asyncio
    async def test_rank_hypotheses_small_set(self, ranking_agent):
        """Test ranking a small set of hypotheses."""
        hypotheses = [
            Hypothesis(
                summary=f"Hypothesis {i}",
                full_description=f"Description {i}",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim=f"Novelty {i}",
                assumptions=[f"Assumption {i}"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Objective {i}",
                    methodology=f"Methodology {i}",
                    required_resources=["Resource 1"],
                    timeline="6 months",
                    success_metrics=["Metric 1"],
                    potential_challenges=["Challenge 1"],
                    safety_considerations=["Safety 1"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="test"
            )
            for i in range(3)
        ]

        # Mock comparisons to always prefer first hypothesis
        async def mock_compare(hypothesis1, hypothesis2, comparison_criteria=None, debate_context=None):
            result = MagicMock()
            # Always prefer hypothesis1 (simpler than parsing IDs)
            result.winner_id = hypothesis1.id
            result.reasoning = "Mock reasoning"
            return result

        ranking_agent.baml_wrapper.compare_hypotheses = mock_compare

        ranked = await ranking_agent.rank_hypotheses(hypotheses)

        # Verify all hypotheses are ranked
        assert len(ranked) == 3

        # Verify sorted by Elo (descending)
        elos = [rating.elo for _, rating in ranked]
        assert elos == sorted(elos, reverse=True)

    @pytest.mark.asyncio
    async def test_rank_hypotheses_with_max_comparisons(self, ranking_agent):
        """Test ranking with comparison limit."""
        hypotheses = [
            Hypothesis(
                summary=f"Hypothesis {i}",
                full_description=f"Description {i}",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim=f"Novelty {i}",
                assumptions=[f"Assumption {i}"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Objective {i}",
                    methodology=f"Methodology {i}",
                    required_resources=["Resource 1"],
                    timeline="6 months",
                    success_metrics=["Metric 1"],
                    potential_challenges=["Challenge 1"],
                    safety_considerations=["Safety 1"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="test"
            )
            for i in range(5)
        ]

        # Mock comparisons
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(
            return_value=MagicMock(winner_id="hyp_0", reasoning="Mock")
        )

        await ranking_agent.rank_hypotheses(hypotheses, max_comparisons=3)

        # Verify only 3 comparisons were made
        assert ranking_agent._comparison_count == 3

    @pytest.mark.asyncio
    async def test_rank_hypotheses_triggers_multi_turn(self, ranking_agent):
        """Test that high-rated hypotheses trigger multi-turn debates."""
        # Create hypotheses with high initial ratings
        hypotheses = []
        for i in range(2):
            hyp = Hypothesis(
                summary=f"Hypothesis {i}",
                full_description=f"Description {i}",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim=f"Novelty {i}",
                assumptions=[f"Assumption {i}"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Objective {i}",
                    methodology=f"Methodology {i}",
                    required_resources=["Resource 1"],
                    timeline="6 months",
                    success_metrics=["Metric 1"],
                    potential_challenges=["Challenge 1"],
                    safety_considerations=["Safety 1"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="test"
            )
            hypotheses.append(hyp)
            # Set high initial rating to trigger multi-turn
            ranking_agent.get_rating(hyp.id).elo = 1500.0

        # Mock multi-turn debate - winner needs to be valid hypothesis ID
        def mock_reasoning_side_effect(*args, **kwargs):
            result = MagicMock()
            result.winner_id = hypotheses[0].id  # Use actual hypothesis ID
            result.reasoning = "Round reasoning"
            result.key_arguments = ["Argument"]
            return result

        ranking_agent.baml_wrapper.generate_comparison_reasoning = AsyncMock(
            side_effect=mock_reasoning_side_effect
        )

        await ranking_agent.rank_hypotheses(hypotheses)

        # Verify multi-turn was called (4 rounds)
        assert ranking_agent.baml_wrapper.generate_comparison_reasoning.call_count == 4

    def test_get_tournament_stats_empty(self, ranking_agent):
        """Test tournament stats with no data."""
        stats = ranking_agent.get_tournament_stats()

        assert stats['total_hypotheses'] == 0
        assert stats['total_matches'] == 0
        assert stats['avg_elo'] == 0.0

    def test_get_tournament_stats_with_data(self, ranking_agent):
        """Test tournament stats with data."""
        # Create some ratings
        ranking_agent.get_rating("hyp_1").elo = 1300.0
        ranking_agent.get_rating("hyp_2").elo = 1250.0
        ranking_agent.get_rating("hyp_3").elo = 1150.0

        # Add some matches
        ranking_agent._matches = [
            TournamentMatch("m1", "hyp_1", "hyp_2", "hyp_1", "Reason"),
            TournamentMatch("m2", "hyp_2", "hyp_3", "hyp_2", "Reason", debate_summary="Debate")
        ]
        ranking_agent._comparison_count = 2

        stats = ranking_agent.get_tournament_stats()

        assert stats['total_hypotheses'] == 3
        assert stats['total_matches'] == 2
        assert stats['avg_elo'] == pytest.approx(1233.33, abs=0.01)
        assert stats['top_elo'] == 1300.0
        assert stats['bottom_elo'] == 1150.0
        assert stats['single_turn_count'] == 1
        assert stats['multi_turn_count'] == 1


class TestConvergenceDetection:
    """Tests for convergence detection functionality."""

    def test_calculate_elo_stability_no_ratings(self, ranking_agent):
        """Test Elo stability calculation with no ratings."""
        stability = ranking_agent._calculate_elo_stability()

        assert stability == float('inf')

    def test_calculate_elo_stability_single_hypothesis(self, ranking_agent):
        """Test Elo stability with single hypothesis."""
        ranking_agent.get_rating("hyp_1").elo = 1300.0

        stability = ranking_agent._calculate_elo_stability()

        assert stability == float('inf')

    def test_calculate_elo_stability_stable_ratings(self, ranking_agent):
        """Test Elo stability with stable top 20% ratings."""
        # Create 10 hypotheses with stable top 20% (top 2)
        for i in range(10):
            ranking_agent.get_rating(f"hyp_{i}").elo = 1200.0 + i * 10

        # Top 20% = top 2 hypotheses with Elo 1290 and 1280
        # Std dev should be small
        stability = ranking_agent._calculate_elo_stability()

        assert stability < 10.0  # Should be ~7.07

    def test_calculate_elo_stability_unstable_ratings(self, ranking_agent):
        """Test Elo stability with unstable top 20% ratings."""
        # Create 10 hypotheses with large variance in top 20%
        ratings = [1500, 1200, 1180, 1160, 1140, 1120, 1100, 1080, 1060, 1040]
        for i, elo in enumerate(ratings):
            ranking_agent.get_rating(f"hyp_{i}").elo = elo

        # Top 20% = top 2 with Elo 1500 and 1200
        # Std dev should be large
        stability = ranking_agent._calculate_elo_stability()

        assert stability > 100.0

    def test_calculate_ranking_correlation_identical(self, ranking_agent):
        """Test ranking correlation for identical rankings."""
        ranking1 = ["hyp_1", "hyp_2", "hyp_3"]
        ranking2 = ["hyp_1", "hyp_2", "hyp_3"]

        correlation = ranking_agent._calculate_ranking_correlation(ranking1, ranking2)

        assert correlation == 1.0

    def test_calculate_ranking_correlation_reversed(self, ranking_agent):
        """Test ranking correlation for reversed rankings."""
        ranking1 = ["hyp_1", "hyp_2", "hyp_3"]
        ranking2 = ["hyp_3", "hyp_2", "hyp_1"]

        correlation = ranking_agent._calculate_ranking_correlation(ranking1, ranking2)

        assert correlation == -1.0

    def test_calculate_ranking_correlation_partial_match(self, ranking_agent):
        """Test ranking correlation with partial match."""
        ranking1 = ["hyp_1", "hyp_2", "hyp_3", "hyp_4"]
        ranking2 = ["hyp_2", "hyp_1", "hyp_5", "hyp_6"]

        # Only hyp_1 and hyp_2 are common, and they're swapped
        correlation = ranking_agent._calculate_ranking_correlation(ranking1, ranking2)

        assert correlation == -1.0  # Two items reversed = perfect negative correlation

    def test_calculate_ranking_correlation_no_common(self, ranking_agent):
        """Test ranking correlation with no common hypotheses."""
        ranking1 = ["hyp_1", "hyp_2", "hyp_3"]
        ranking2 = ["hyp_4", "hyp_5", "hyp_6"]

        correlation = ranking_agent._calculate_ranking_correlation(ranking1, ranking2)

        assert correlation == 0.0

    def test_calculate_information_gain_equal_ratings(self, ranking_agent):
        """Test information gain when hypotheses have equal ratings."""
        # Create a match between equal-rated hypotheses
        ranking_agent.get_rating("hyp_1").elo = 1200.0
        ranking_agent.get_rating("hyp_2").elo = 1200.0

        match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",
            decision_rationale="Test"
        )

        info_gain = ranking_agent._calculate_information_gain(match)

        # Equal ratings means ~50% expected, so info gain should be ~1 bit
        assert 0.5 < info_gain < 1.5

    def test_calculate_information_gain_underdog_wins(self, ranking_agent):
        """Test information gain when underdog wins."""
        # Create a match where underdog wins
        ranking_agent.get_rating("hyp_1").elo = 1200.0
        ranking_agent.get_rating("hyp_2").elo = 1500.0

        match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",  # Underdog wins
            decision_rationale="Upset"
        )

        info_gain = ranking_agent._calculate_information_gain(match)

        # Unexpected result = high information gain
        assert info_gain > 1.0

    def test_calculate_information_gain_favorite_wins(self, ranking_agent):
        """Test information gain when favorite wins."""
        # Create a match where favorite wins
        ranking_agent.get_rating("hyp_1").elo = 1500.0
        ranking_agent.get_rating("hyp_2").elo = 1200.0

        match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",  # Favorite wins
            decision_rationale="Expected"
        )

        info_gain = ranking_agent._calculate_information_gain(match)

        # Expected result = low information gain
        assert info_gain < 1.0

    def test_update_convergence_metrics(self, ranking_agent):
        """Test convergence metrics update."""
        # Setup some ratings
        ranking_agent.get_rating("hyp_1").elo = 1300.0
        ranking_agent.get_rating("hyp_2").elo = 1250.0

        # Create a match
        match = TournamentMatch(
            match_id="match_1",
            hypothesis1_id="hyp_1",
            hypothesis2_id="hyp_2",
            winner_id="hyp_1",
            decision_rationale="Test"
        )
        ranking_agent._matches.append(match)

        ranking_agent.update_convergence_metrics()

        # Verify histories are updated
        assert len(ranking_agent._elo_history) == 1
        assert len(ranking_agent._ranking_history) == 1
        assert len(ranking_agent._info_gain_history) == 1

    def test_check_convergence_not_converged(self, ranking_agent):
        """Test convergence check when not converged."""
        result = ranking_agent.check_convergence()

        assert result['converged'] is False
        assert len(result['criteria_met']) == 0

    def test_check_convergence_elo_stability(self, ranking_agent):
        """Test convergence detection via Elo stability."""
        # Create stable ratings
        for i in range(10):
            ranking_agent.get_rating(f"hyp_{i}").elo = 1200.0 + i * 2

        # Add 5 stable measurements
        for _ in range(5):
            ranking_agent._elo_history.append(1.5)  # Stable std dev

        result = ranking_agent.check_convergence()

        assert result['converged'] is True
        assert 'elo_stability' in result['criteria_met']

    def test_check_convergence_ranking_stability(self, ranking_agent):
        """Test convergence detection via ranking stability."""
        # Create stable ranking history
        stable_ranking = ["hyp_1", "hyp_2", "hyp_3"]

        for i in range(3):
            ranking_agent._ranking_history.append(stable_ranking.copy())

        # Need ratings to exist
        for hyp_id in stable_ranking:
            ranking_agent.get_rating(hyp_id)

        result = ranking_agent.check_convergence()

        assert result['converged'] is True
        assert 'ranking_stability' in result['criteria_met']

    def test_check_convergence_match_saturation(self, ranking_agent):
        """Test convergence detection via match saturation."""
        # Create low information gain history
        for _ in range(10):
            ranking_agent._info_gain_history.append(0.05)  # Below threshold

        result = ranking_agent.check_convergence()

        assert result['converged'] is True
        assert 'match_saturation' in result['criteria_met']

    def test_check_convergence_multiple_criteria(self, ranking_agent):
        """Test convergence when multiple criteria are met."""
        # Setup Elo stability
        for _ in range(5):
            ranking_agent._elo_history.append(30.0)

        # Setup ranking stability
        stable_ranking = ["hyp_1", "hyp_2", "hyp_3"]
        for i in range(3):
            ranking_agent._ranking_history.append(stable_ranking.copy())

        # Setup match saturation
        for _ in range(10):
            ranking_agent._info_gain_history.append(0.05)

        # Need ratings to exist
        for hyp_id in stable_ranking:
            ranking_agent.get_rating(hyp_id)

        result = ranking_agent.check_convergence()

        assert result['converged'] is True
        assert len(result['criteria_met']) == 3
        assert 'elo_stability' in result['criteria_met']
        assert 'ranking_stability' in result['criteria_met']
        assert 'match_saturation' in result['criteria_met']

    def test_check_convergence_criteria_details(self, ranking_agent):
        """Test that convergence check provides detailed criteria information."""
        result = ranking_agent.check_convergence()

        # Verify all criteria are present in details
        assert 'elo_stability' in result['criteria_details']
        assert 'ranking_stability' in result['criteria_details']
        assert 'match_saturation' in result['criteria_details']

        # Verify each criterion has required fields
        for criterion in result['criteria_details'].values():
            assert 'met' in criterion
            assert 'threshold' in criterion

    @pytest.mark.asyncio
    async def test_rank_hypotheses_updates_convergence(self, ranking_agent):
        """Test that rank_hypotheses updates convergence metrics."""
        hypotheses = [
            Hypothesis(
                summary=f"Hypothesis {i}",
                full_description=f"Description {i}",
                category=HypothesisCategory.MECHANISTIC,
                novelty_claim=f"Novelty {i}",
                assumptions=[f"Assumption {i}"],
                experimental_protocol=ExperimentalProtocol(
                    objective=f"Objective {i}",
                    methodology=f"Methodology {i}",
                    required_resources=["Resource 1"],
                    timeline="6 months",
                    success_metrics=["Metric 1"],
                    potential_challenges=["Challenge 1"],
                    safety_considerations=["Safety 1"]
                ),
                supporting_evidence=[],
                confidence_score=0.75,
                generation_method="test"
            )
            for i in range(3)
        ]

        # Mock comparisons
        ranking_agent.baml_wrapper.compare_hypotheses = AsyncMock(
            return_value=MagicMock(
                winner_id=hypotheses[0].id,
                reasoning="Mock"
            )
        )

        # Initially, no convergence metrics
        assert len(ranking_agent._elo_history) == 0

        await ranking_agent.rank_hypotheses(hypotheses)

        # Verify convergence metrics were updated
        assert len(ranking_agent._elo_history) > 0
        assert len(ranking_agent._ranking_history) > 0
