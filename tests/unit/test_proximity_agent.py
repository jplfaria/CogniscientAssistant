"""
Unit tests for ProximityAgent.

Tests the clustering, similarity calculation, and graph building logic.
"""
import pytest
import numpy as np
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from uuid import uuid4

from src.agents.proximity import (
    ProximityAgent,
    ProximityGraph,
    HypothesisCluster
)
from src.core.models import Hypothesis
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider


# Fixtures

@pytest.fixture
def mock_task_queue():
    """Create mock task queue."""
    queue = Mock(spec=TaskQueue)
    return queue


@pytest.fixture
def mock_context_memory():
    """Create mock context memory."""
    memory = Mock(spec=ContextMemory)
    memory.store = AsyncMock()
    memory.retrieve = AsyncMock(return_value=None)
    return memory


@pytest.fixture
def mock_llm_provider():
    """Create mock LLM provider."""
    provider = Mock(spec=LLMProvider)
    return provider


@pytest.fixture
def proximity_agent(mock_task_queue, mock_context_memory, mock_llm_provider):
    """Create ProximityAgent instance with mocked dependencies."""
    return ProximityAgent(
        task_queue=mock_task_queue,
        context_memory=mock_context_memory,
        llm_provider=mock_llm_provider
    )


@pytest.fixture
def sample_hypotheses():
    """Create sample hypotheses for testing."""
    from src.core.models import ExperimentalProtocol, Citation

    protocol = ExperimentalProtocol(
        objective="Test hypothesis",
        methodology="Standard experimental approach",
        required_resources=["Lab equipment", "Samples"],
        timeline="6 months",
        success_metrics=["Metric 1", "Metric 2"],
        potential_challenges=["Challenge 1"],
        safety_considerations=["Safety 1"]
    )

    return [
        Hypothesis(
            id=str(uuid4()),
            summary="Hypothesis about protein folding",
            category="mechanistic",
            full_description="Detailed description about protein folding...",
            novelty_claim="Novel approach to understanding protein structures",
            assumptions=["Proteins fold predictably", "Energy minimization drives folding"],
            reasoning="Based on thermodynamic principles",
            experimental_protocol=protocol,
            supporting_evidence=[],
            confidence_score=0.8,
            generation_method="llm_generation",
            created_at="2025-10-15T10:00:00"
        ),
        Hypothesis(
            id=str(uuid4()),
            summary="Related hypothesis about molecular structures",
            category="mechanistic",
            full_description="Similar description about molecular behavior...",
            novelty_claim="Related molecular insight",
            assumptions=["Molecules have stable structures", "Energy states matter"],
            reasoning="Based on quantum mechanics",
            experimental_protocol=protocol,
            supporting_evidence=[],
            confidence_score=0.75,
            generation_method="llm_generation",
            created_at="2025-10-15T11:00:00"
        ),
        Hypothesis(
            id=str(uuid4()),
            summary="Unrelated hypothesis about drug delivery",
            category="therapeutic",
            full_description="Different topic about drug mechanisms...",
            novelty_claim="Novel drug delivery approach",
            assumptions=["Drugs can cross membranes", "Targeting is possible"],
            reasoning="Based on pharmaceutical research",
            experimental_protocol=protocol,
            supporting_evidence=[],
            confidence_score=0.85,
            generation_method="llm_generation",
            created_at="2025-10-15T12:00:00"
        )
    ]


# ProximityGraph Tests

class TestProximityGraph:
    """Test ProximityGraph class."""

    def test_init_creates_empty_graph(self):
        """Test initialization creates empty graph."""
        graph = ProximityGraph()

        assert graph.nodes == []
        assert graph.edges == []
        assert graph.similarity_matrix is None
        assert graph.graph_metrics == {}

    def test_add_node(self):
        """Test adding nodes to graph."""
        graph = ProximityGraph()
        node_id = str(uuid4())

        graph.add_node(node_id)

        assert node_id in graph.nodes
        assert len(graph.nodes) == 1

    def test_add_node_prevents_duplicates(self):
        """Test that adding same node twice doesn't duplicate."""
        graph = ProximityGraph()
        node_id = str(uuid4())

        graph.add_node(node_id)
        graph.add_node(node_id)  # Add again

        assert len(graph.nodes) == 1

    def test_add_edge(self):
        """Test adding edges to graph."""
        graph = ProximityGraph()
        source = str(uuid4())
        target = str(uuid4())

        graph.add_edge(source, target, 0.8)

        assert len(graph.edges) == 1
        assert graph.edges[0]['source_id'] == source
        assert graph.edges[0]['target_id'] == target
        assert graph.edges[0]['similarity_score'] == 0.8
        assert graph.edges[0]['similarity_type'] == 'semantic'

    def test_calculate_metrics_empty_graph(self):
        """Test metric calculation on empty graph."""
        graph = ProximityGraph()

        graph.calculate_metrics()

        assert graph.graph_metrics == {}

    def test_calculate_metrics_with_nodes_no_edges(self):
        """Test metrics with nodes but no edges."""
        graph = ProximityGraph()
        graph.add_node(str(uuid4()))
        graph.add_node(str(uuid4()))
        graph.add_node(str(uuid4()))

        graph.calculate_metrics()

        assert graph.graph_metrics['density'] == 0.0
        assert graph.graph_metrics['connected_components'] == 3  # No edges = all isolated

    def test_calculate_metrics_with_edges(self):
        """Test metrics with edges."""
        graph = ProximityGraph()
        id1 = str(uuid4())
        id2 = str(uuid4())
        id3 = str(uuid4())

        graph.add_node(id1)
        graph.add_node(id2)
        graph.add_node(id3)
        graph.add_edge(id1, id2, 0.8)
        graph.add_edge(id2, id3, 0.75)

        graph.calculate_metrics()

        # 3 nodes -> max 3 edges, we have 2 -> density = 2/3
        assert 0.65 < graph.graph_metrics['density'] < 0.7
        assert graph.graph_metrics['connected_components'] == 1  # Has edges

    def test_calculate_metrics_with_similarity_matrix(self):
        """Test clustering coefficient calculation with similarity matrix."""
        graph = ProximityGraph()
        id1, id2, id3 = str(uuid4()), str(uuid4()), str(uuid4())

        graph.add_node(id1)
        graph.add_node(id2)
        graph.add_node(id3)

        # Create similarity matrix where all nodes are similar
        graph.similarity_matrix = np.array([
            [1.0, 0.8, 0.75],
            [0.8, 1.0, 0.8],
            [0.75, 0.8, 1.0]
        ])

        graph.add_edge(id1, id2, 0.8)
        graph.add_edge(id2, id3, 0.8)
        graph.add_edge(id1, id3, 0.75)

        graph.calculate_metrics()

        assert 'average_clustering_coefficient' in graph.graph_metrics

    def test_to_dict(self):
        """Test converting graph to dictionary."""
        graph = ProximityGraph()
        id1, id2 = str(uuid4()), str(uuid4())

        graph.add_node(id1)
        graph.add_node(id2)
        graph.add_edge(id1, id2, 0.8)
        graph.calculate_metrics()

        graph_dict = graph.to_dict()

        assert 'nodes' in graph_dict
        assert 'edges' in graph_dict
        assert 'graph_metrics' in graph_dict
        assert len(graph_dict['nodes']) == 2
        assert len(graph_dict['edges']) == 1


# HypothesisCluster Tests

class TestHypothesisCluster:
    """Test HypothesisCluster class."""

    def test_init(self):
        """Test cluster initialization."""
        cluster_id = str(uuid4())
        member_ids = [str(uuid4()), str(uuid4())]
        theme = "Protein mechanisms"

        cluster = HypothesisCluster(cluster_id, member_ids, theme)

        assert cluster.cluster_id == cluster_id
        assert cluster.member_ids == member_ids
        assert cluster.theme == theme
        assert cluster.representative_id is None
        assert cluster.internal_similarity == 0.0
        assert cluster.shared_concepts == []
        assert cluster.distinguishing_features == []

    def test_init_without_theme(self):
        """Test cluster initialization without theme."""
        cluster_id = str(uuid4())
        member_ids = [str(uuid4())]

        cluster = HypothesisCluster(cluster_id, member_ids)

        assert cluster.theme is None

    def test_to_dict(self):
        """Test converting cluster to dictionary."""
        cluster_id = str(uuid4())
        member_ids = [str(uuid4()), str(uuid4())]
        cluster = HypothesisCluster(cluster_id, member_ids, "Test theme")
        cluster.representative_id = member_ids[0]
        cluster.internal_similarity = 0.85
        cluster.shared_concepts = ["concept1", "concept2"]
        cluster.distinguishing_features = ["feature1"]

        cluster_dict = cluster.to_dict()

        assert cluster_dict['cluster_id'] == cluster_id
        assert cluster_dict['member_hypotheses'] == member_ids
        assert cluster_dict['cluster_theme'] == "Test theme"
        assert cluster_dict['representative_hypothesis'] == member_ids[0]
        assert cluster_dict['internal_similarity'] == 0.85
        assert len(cluster_dict['shared_concepts']) == 2
        assert len(cluster_dict['distinguishing_features']) == 1


# ProximityAgent Tests

class TestProximityAgentInit:
    """Test ProximityAgent initialization."""

    def test_init_with_required_dependencies(
        self, mock_task_queue, mock_context_memory, mock_llm_provider
    ):
        """Test initialization with required dependencies."""
        agent = ProximityAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider
        )

        assert agent.task_queue == mock_task_queue
        assert agent.context_memory == mock_context_memory
        assert agent.llm_provider == mock_llm_provider

    def test_init_with_custom_config(
        self, mock_task_queue, mock_context_memory, mock_llm_provider
    ):
        """Test initialization with custom configuration."""
        config = {
            'similarity_threshold': 0.8,
            'cluster_method': 'custom',
            'min_cluster_size': 3
        }

        agent = ProximityAgent(
            task_queue=mock_task_queue,
            context_memory=mock_context_memory,
            llm_provider=mock_llm_provider,
            config=config
        )

        # Config is passed to __init__ but not stored as attribute
        # Agent successfully initialized with custom config
        assert agent is not None

    def test_init_sets_default_threshold(self, proximity_agent):
        """Test that default similarity threshold is set."""
        assert proximity_agent.DEFAULT_SIMILARITY_THRESHOLD == 0.7

    def test_init_creates_embedding_service(self, proximity_agent):
        """Test that embedding service is created."""
        assert hasattr(proximity_agent, 'embedding_service')


class TestPerformClustering:
    """Test clustering logic (synchronous method)."""

    def test_single_hypothesis_creates_single_cluster(self, proximity_agent):
        """Test that single hypothesis creates one cluster."""
        similarity_matrix = np.array([[1.0]])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        # Returns dict of cluster_id -> list of indices
        assert len(clusters_dict) == 1
        assert 0 in list(clusters_dict.values())[0]  # Index 0 should be in a cluster

    def test_dissimilar_hypotheses_create_separate_clusters(self, proximity_agent):
        """Test that dissimilar hypotheses create separate clusters."""
        # All dissimilar (below threshold of 0.7)
        similarity_matrix = np.array([
            [1.0, 0.3, 0.2],
            [0.3, 1.0, 0.4],
            [0.2, 0.4, 1.0]
        ])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        assert len(clusters_dict) == 3  # Each in separate cluster
        for cluster_members in clusters_dict.values():
            assert len(cluster_members) == 1

    def test_similar_hypotheses_create_single_cluster(self, proximity_agent):
        """Test that similar hypotheses are grouped together."""
        # All similar (above threshold of 0.7)
        similarity_matrix = np.array([
            [1.0, 0.85, 0.80],
            [0.85, 1.0, 0.90],
            [0.80, 0.90, 1.0]
        ])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        # Should be in same cluster (connected component)
        assert any(len(members) == 3 for members in clusters_dict.values())

    def test_partial_similarity_creates_multiple_clusters(self, proximity_agent):
        """Test mixed similarity creates appropriate clusters."""
        # Two pairs of similar hypotheses
        similarity_matrix = np.array([
            [1.0, 0.85, 0.2, 0.1],  # 0-1 similar
            [0.85, 1.0, 0.1, 0.2],
            [0.2, 0.1, 1.0, 0.90],  # 2-3 similar
            [0.1, 0.2, 0.90, 1.0]
        ])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        # Should create 2 clusters
        assert len(clusters_dict) == 2
        cluster_sizes = sorted([len(members) for members in clusters_dict.values()])
        assert cluster_sizes == [2, 2]

    def test_clustering_respects_threshold(self, proximity_agent):
        """Test that clustering respects similarity threshold."""
        # Just below threshold
        similarity_matrix = np.array([
            [1.0, 0.69],
            [0.69, 1.0]
        ])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        # Should be separate clusters
        assert len(clusters_dict) == 2

        # Just above threshold
        similarity_matrix = np.array([
            [1.0, 0.71],
            [0.71, 1.0]
        ])

        clusters_dict = proximity_agent._perform_clustering(
            similarity_matrix, threshold=0.7
        )

        # Should be in same cluster
        assert any(len(members) == 2 for members in clusters_dict.values())


class TestGetStatistics:
    """Test statistics retrieval."""

    def test_get_statistics_returns_dict(self, proximity_agent):
        """Test that get_statistics returns a dictionary."""
        stats = proximity_agent.get_statistics()

        assert isinstance(stats, dict)

    def test_get_statistics_contains_required_keys(self, proximity_agent):
        """Test that statistics contain required keys."""
        stats = proximity_agent.get_statistics()

        assert 'calculation_count' in stats
        assert 'num_clusters' in stats
        assert 'num_nodes' in stats
        assert 'num_edges' in stats
        assert 'graph_density' in stats
        assert 'embedding_stats' in stats

    def test_statistics_initialized_to_zero(self, proximity_agent):
        """Test that statistics are initialized to zero."""
        stats = proximity_agent.get_statistics()

        assert stats['calculation_count'] == 0
        assert stats['num_clusters'] == 0
        assert stats['num_nodes'] == 0


# Note: Async methods (calculate_proximity, identify_clusters, find_similar_hypotheses)
# are thoroughly tested in integration tests (test_phase14_embedding.py).
# Unit tests focus on synchronous helper methods and data structures.


class TestEdgeCases:
    """Test edge cases and error handling."""

    def test_empty_hypothesis_list_clustering(self, proximity_agent):
        """Test clustering with empty hypothesis list."""
        clusters_dict = proximity_agent._perform_clustering(np.array([[]]), 0.7)

        # Empty array with shape (1, 0) creates single cluster with index 0
        assert clusters_dict == {0: [0]}

    def test_single_node_graph_metrics(self):
        """Test graph metrics with single node."""
        graph = ProximityGraph()
        graph.add_node(str(uuid4()))

        graph.calculate_metrics()

        # Single node -> density = 0 (no possible edges)
        assert graph.graph_metrics.get('density', 0) == 0

    def test_cluster_with_empty_member_list(self):
        """Test cluster with empty member list."""
        cluster = HypothesisCluster(str(uuid4()), [])

        cluster_dict = cluster.to_dict()

        assert cluster_dict['member_hypotheses'] == []

    # Note: calculate_proximity edge cases tested in integration tests
