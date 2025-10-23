"""Unit tests for ContextMemory proxy support and agent state management."""
import asyncio
import json
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

import pytest

from src.core.context_memory import ContextMemory
from src.context.proxy import HypothesisSummary, HypothesisProxy


class TestContextMemoryProxySupport:
    """Test ContextMemory proxy support for lazy loading."""

    @pytest.fixture
    def temp_storage_dir(self):
        """Create a temporary directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield Path(temp_dir)
        # Cleanup after test
        shutil.rmtree(temp_dir)

    @pytest.mark.asyncio
    async def test_store_hypothesis_creates_index(self, temp_storage_dir):
        """Test that storing a hypothesis creates/updates the index."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Start an iteration
        await context.start_new_iteration()

        # Store a hypothesis
        hypothesis_data = {
            "id": "hyp_001",
            "summary": "Test hypothesis summary",
            "elo_rating": 1250.0,
            "created_at": datetime.now().isoformat()
        }

        result = await context.store_hypothesis("hyp_001", hypothesis_data)
        assert result.success

        # Check that index was created
        index_file = temp_storage_dir / "aggregates" / "hypotheses_index.json"
        assert index_file.exists()

        # Check index contents
        with open(index_file, 'r') as f:
            index_data = json.load(f)

        assert "hyp_001" in index_data
        assert index_data["hyp_001"]["title"] == "Test hypothesis summary"
        assert index_data["hyp_001"]["elo_rating"] == 1250.0

    @pytest.mark.asyncio
    async def test_get_hypothesis_summary_from_index(self, temp_storage_dir):
        """Test loading hypothesis summary from index."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()
        await context.start_new_iteration()

        # Store a hypothesis
        hypothesis_data = {
            "id": "hyp_002",
            "summary": "Another test hypothesis",
            "elo_rating": 1300.0,
            "created_at": datetime.now().isoformat()
        }

        await context.store_hypothesis("hyp_002", hypothesis_data)

        # Load summary from index
        summary = await context._get_hypothesis_summary("hyp_002")

        assert summary is not None
        assert summary.id == "hyp_002"
        assert summary.title == "Another test hypothesis"
        assert summary.elo_rating == 1300.0

    @pytest.mark.asyncio
    async def test_get_hypothesis_summary_missing(self, temp_storage_dir):
        """Test loading summary for non-existent hypothesis."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Try to load summary for non-existent hypothesis
        summary = await context._get_hypothesis_summary("nonexistent")

        assert summary is None

    @pytest.mark.asyncio
    async def test_get_hypothesis_proxy_with_index(self, temp_storage_dir):
        """Test creating proxy with summary from index."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()
        await context.start_new_iteration()

        # Store a hypothesis
        hypothesis_data = {
            "id": "hyp_003",
            "summary": "Proxy test hypothesis",
            "elo_rating": 1400.0,
            "created_at": datetime.now().isoformat()
        }

        await context.store_hypothesis("hyp_003", hypothesis_data)

        # Get proxy
        proxy = await context.get_hypothesis_proxy("hyp_003")

        assert proxy is not None
        assert isinstance(proxy, HypothesisProxy)
        assert proxy.id == "hyp_003"
        assert proxy._summary is not None  # Summary should be preloaded

    @pytest.mark.asyncio
    async def test_get_hypothesis_proxy_without_index(self, temp_storage_dir):
        """Test creating proxy without index (lazy load summary)."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Get proxy for hypothesis that doesn't exist in index
        proxy = await context.get_hypothesis_proxy("hyp_new")

        assert proxy is not None
        assert isinstance(proxy, HypothesisProxy)
        assert proxy.id == "hyp_new"
        assert proxy._summary is None  # Summary not preloaded

    @pytest.mark.asyncio
    async def test_update_hypotheses_index_multiple_times(self, temp_storage_dir):
        """Test updating the same hypothesis in index multiple times."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # First update
        hypothesis_data_v1 = {
            "id": "hyp_004",
            "summary": "Version 1",
            "elo_rating": 1200.0,
            "created_at": datetime.now().isoformat()
        }

        success = await context.update_hypotheses_index("hyp_004", hypothesis_data_v1)
        assert success

        # Second update (elo changed)
        hypothesis_data_v2 = {
            "id": "hyp_004",
            "summary": "Version 1",
            "elo_rating": 1350.0,
            "created_at": hypothesis_data_v1["created_at"]
        }

        success = await context.update_hypotheses_index("hyp_004", hypothesis_data_v2)
        assert success

        # Check that index has latest version
        summary = await context._get_hypothesis_summary("hyp_004")
        assert summary.elo_rating == 1350.0

    @pytest.mark.asyncio
    async def test_get_hypothesis_full_data(self, temp_storage_dir):
        """Test retrieving full hypothesis data."""
        from src.core.models import Hypothesis
        import uuid

        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()
        await context.start_new_iteration()

        # Store a complete hypothesis using Hypothesis model
        hyp = Hypothesis(
            id=uuid.uuid4(),
            summary="Full data test",
            full_description="This is the complete description",
            category="other",
            novelty_claim="Novel test",
            assumptions=["Test assumption"],
            experimental_protocol={
                "objective": "Test",
                "methodology": "Test",
                "required_resources": ["Test"],
                "timeline": "1 week",
                "success_metrics": ["Test"],
                "potential_challenges": ["Test"],
                "safety_considerations": ["Test"]
            },
            supporting_evidence=[],
            confidence_score=0.85,
            generation_method="test",
            elo_rating=1250.0
        )

        await context.store_hypothesis(str(hyp.id), hyp.model_dump())

        # Retrieve full data
        retrieved = await context.get_hypothesis(str(hyp.id))

        assert retrieved is not None
        assert str(retrieved.id) == str(hyp.id)
        assert retrieved.summary == "Full data test"
        assert retrieved.full_description == "This is the complete description"
        assert retrieved.confidence_score == 0.85

    @pytest.mark.asyncio
    async def test_get_hypothesis_nonexistent(self, temp_storage_dir):
        """Test retrieving non-existent hypothesis."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Try to retrieve non-existent hypothesis
        retrieved = await context.get_hypothesis("nonexistent")

        assert retrieved is None

    @pytest.mark.asyncio
    async def test_get_reviews_empty(self, temp_storage_dir):
        """Test retrieving reviews when none exist."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Get reviews for hypothesis (none exist)
        reviews = await context.get_reviews("hyp_001")

        assert reviews == []

    @pytest.mark.asyncio
    async def test_get_match_history_empty(self, temp_storage_dir):
        """Test retrieving match history when none exist."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Get match history (none exists)
        matches = await context.get_match_history("hyp_001")

        assert matches == []

    @pytest.mark.asyncio
    async def test_get_hypothesis_lineage_empty(self, temp_storage_dir):
        """Test retrieving lineage when hypothesis has no parents."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()
        await context.start_new_iteration()

        # Store a hypothesis with no parents
        hypothesis_data = {
            "id": "hyp_006",
            "summary": "No parents",
            "elo_rating": 1200.0,
            "created_at": datetime.now().isoformat()
        }

        await context.store_hypothesis("hyp_006", hypothesis_data)

        # Get lineage (should be empty)
        lineage = await context.get_hypothesis_lineage("hyp_006")

        assert lineage == []

    @pytest.mark.asyncio
    @pytest.mark.skip(reason="parent_ids field not yet added to Hypothesis model - will be implemented in Phase 13 (Evolution Agent)")
    async def test_get_hypothesis_lineage_with_parents(self, temp_storage_dir):
        """Test retrieving lineage when hypothesis has parents."""
        from src.core.models import Hypothesis
        import uuid

        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()
        await context.start_new_iteration()

        # Store parent hypothesis
        parent_id = uuid.uuid4()
        parent = Hypothesis(
            id=parent_id,
            summary="Parent hypothesis",
            full_description="Parent description",
            category="other",
            novelty_claim="Novel parent",
            assumptions=["Parent assumption"],
            experimental_protocol={
                "objective": "Parent test",
                "methodology": "Test",
                "required_resources": ["Test"],
                "timeline": "1 week",
                "success_metrics": ["Test"],
                "potential_challenges": ["Test"],
                "safety_considerations": ["Test"]
            },
            supporting_evidence=[],
            confidence_score=0.8,
            generation_method="test",
            elo_rating=1200.0
        )

        await context.store_hypothesis(str(parent.id), parent.model_dump())

        # Store child hypothesis with parent reference
        child = Hypothesis(
            id=uuid.uuid4(),
            summary="Child hypothesis",
            full_description="Child description",
            category="other",
            novelty_claim="Novel child",
            assumptions=["Child assumption"],
            experimental_protocol={
                "objective": "Child test",
                "methodology": "Test",
                "required_resources": ["Test"],
                "timeline": "1 week",
                "success_metrics": ["Test"],
                "potential_challenges": ["Test"],
                "safety_considerations": ["Test"]
            },
            supporting_evidence=[],
            confidence_score=0.85,
            generation_method="test",
            elo_rating=1250.0,
            parent_ids=[str(parent_id)]
        )

        await context.store_hypothesis(str(child.id), child.model_dump())

        # Get lineage
        lineage = await context.get_hypothesis_lineage(str(child.id))

        assert len(lineage) == 1
        assert str(lineage[0].id) == str(parent_id)

    @pytest.mark.asyncio
    async def test_get_hypothesis_cluster_none(self, temp_storage_dir):
        """Test retrieving cluster when hypothesis is not clustered."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Get cluster (none exists)
        cluster_id = await context.get_hypothesis_cluster("hyp_001")

        assert cluster_id is None


class TestContextMemoryAgentState:
    """Test ContextMemory agent state management."""

    @pytest.fixture
    def temp_storage_dir(self):
        """Create a temporary directory for testing."""
        temp_dir = tempfile.mkdtemp()
        yield Path(temp_dir)
        # Cleanup after test
        shutil.rmtree(temp_dir)

    @pytest.mark.asyncio
    async def test_set_and_get_agent_state(self, temp_storage_dir):
        """Test setting and getting agent state."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Set agent state
        state_data = {
            "last_focus_area": "epigenetics",
            "iteration": 5,
            "generated_count": 10
        }

        success = await context.set_agent_state("generation", state_data)
        assert success

        # Get agent state
        retrieved_state = await context.get_agent_state("generation")

        assert retrieved_state is not None
        assert retrieved_state["last_focus_area"] == "epigenetics"
        assert retrieved_state["iteration"] == 5
        assert retrieved_state["generated_count"] == 10
        assert "updated_at" in retrieved_state

    @pytest.mark.asyncio
    async def test_get_nonexistent_agent_state(self, temp_storage_dir):
        """Test getting agent state that doesn't exist."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Get non-existent state
        state = await context.get_agent_state("nonexistent")

        assert state is None

    @pytest.mark.asyncio
    async def test_set_agent_state_with_id(self, temp_storage_dir):
        """Test setting agent state with specific agent ID."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Set state for specific agent instance
        state_data = {
            "status": "active",
            "processed": 25
        }

        success = await context.set_agent_state("reflection", state_data, "refl_001")
        assert success

        # Get state by agent ID
        retrieved = await context.get_agent_state("reflection", "refl_001")

        assert retrieved is not None
        assert retrieved["status"] == "active"
        assert retrieved["processed"] == 25
        assert retrieved["agent_id"] == "refl_001"

    @pytest.mark.asyncio
    async def test_update_agent_state(self, temp_storage_dir):
        """Test updating existing agent state."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Set initial state
        initial_state = {"counter": 0}
        await context.set_agent_state("ranking", initial_state)

        # Update state
        updated_state = {"counter": 5}
        success = await context.set_agent_state("ranking", updated_state)
        assert success

        # Verify update
        retrieved = await context.get_agent_state("ranking")
        assert retrieved["counter"] == 5

    @pytest.mark.asyncio
    async def test_clear_agent_state(self, temp_storage_dir):
        """Test clearing agent state."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Set state
        state_data = {"data": "to be cleared"}
        await context.set_agent_state("evolution", state_data)

        # Verify state exists
        state = await context.get_agent_state("evolution")
        assert state is not None

        # Clear state
        success = await context.clear_agent_state("evolution")
        assert success

        # Verify state is gone
        state = await context.get_agent_state("evolution")
        assert state is None

    @pytest.mark.asyncio
    async def test_clear_nonexistent_agent_state(self, temp_storage_dir):
        """Test clearing agent state that doesn't exist."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Try to clear non-existent state
        success = await context.clear_agent_state("nonexistent")

        # Should return False since nothing was deleted
        assert not success

    @pytest.mark.asyncio
    async def test_multiple_agents_different_states(self, temp_storage_dir):
        """Test that different agents maintain separate states."""
        context = ContextMemory(storage_path=temp_storage_dir)
        await context.initialize()

        # Set state for multiple agents
        await context.set_agent_state("generation", {"focus": "area_a"})
        await context.set_agent_state("reflection", {"focus": "area_b"})
        await context.set_agent_state("ranking", {"focus": "area_c"})

        # Retrieve each state
        gen_state = await context.get_agent_state("generation")
        refl_state = await context.get_agent_state("reflection")
        rank_state = await context.get_agent_state("ranking")

        # Verify states are different
        assert gen_state["focus"] == "area_a"
        assert refl_state["focus"] == "area_b"
        assert rank_state["focus"] == "area_c"

    @pytest.mark.asyncio
    async def test_agent_state_persists_across_instances(self, temp_storage_dir):
        """Test that agent state persists across ContextMemory instances."""
        # Create first instance and set state
        context1 = ContextMemory(storage_path=temp_storage_dir)
        await context1.initialize()
        await context1.set_agent_state("meta_review", {"version": 1})

        # Create second instance and retrieve state
        context2 = ContextMemory(storage_path=temp_storage_dir)
        await context2.initialize()
        state = await context2.get_agent_state("meta_review")

        assert state is not None
        assert state["version"] == 1
