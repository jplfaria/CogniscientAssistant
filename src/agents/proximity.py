"""Proximity Agent - Calculates hypothesis similarity and builds proximity graphs.

The Proximity Agent uses embedding-based similarity calculation to efficiently
analyze relationships between hypotheses. It builds proximity graphs, identifies
clusters, and uses LLM only for generating cluster summaries.

Technical Implementation:
- Embedding-based similarity: O(n) embedding calls for n hypotheses
- LLM usage: Only for cluster summaries via GenerateClusterSummary BAML function
- Caching: Embeddings cached in Context Memory
- Performance: ~5 seconds for 50 hypotheses vs hours with LLM comparisons
"""

import asyncio
import logging
from typing import Dict, List, Optional, Any, Tuple
from uuid import uuid4
from collections import defaultdict
import numpy as np

from src.core.models import Hypothesis, ResearchGoal
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.llm.base import LLMProvider
from src.llm.baml_wrapper import BAMLWrapper
from src.llm.embedding_service import EmbeddingService
from src.utils.baml_converters import python_hypothesis_to_baml

logger = logging.getLogger(__name__)


class ProximityGraph:
    """Represents a proximity graph of hypotheses with similarity edges."""

    def __init__(self):
        """Initialize empty proximity graph."""
        self.nodes: List[str] = []  # hypothesis IDs
        self.edges: List[Dict[str, Any]] = []  # edge list with weights
        self.similarity_matrix: Optional[np.ndarray] = None
        self.graph_metrics: Dict[str, float] = {}

    def add_node(self, hypothesis_id: str) -> None:
        """Add a node to the graph.

        Args:
            hypothesis_id: ID of the hypothesis to add
        """
        if hypothesis_id not in self.nodes:
            self.nodes.append(hypothesis_id)

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        similarity_score: float
    ) -> None:
        """Add an edge to the graph.

        Args:
            source_id: Source hypothesis ID
            target_id: Target hypothesis ID
            similarity_score: Similarity score (0.0 to 1.0)
        """
        self.edges.append({
            'source_id': source_id,
            'target_id': target_id,
            'similarity_score': similarity_score,
            'similarity_type': 'semantic'  # All edges are semantic via embeddings
        })

    def calculate_metrics(self) -> None:
        """Calculate graph-level metrics."""
        n = len(self.nodes)
        if n == 0:
            return

        # Calculate density
        max_edges = n * (n - 1) / 2
        self.graph_metrics['density'] = len(self.edges) / max_edges if max_edges > 0 else 0.0

        # Calculate connected components (simplified - just check if any edges exist)
        self.graph_metrics['connected_components'] = 1 if self.edges else n

        # Average clustering coefficient (simplified version)
        if self.similarity_matrix is not None:
            # For each node, count how many of its neighbors are also neighbors of each other
            clustering_coefficients = []
            threshold = 0.7  # Same threshold used for edge creation

            for i in range(n):
                # Find neighbors (nodes with similarity > threshold)
                neighbors = [j for j in range(n) if j != i and self.similarity_matrix[i, j] >= threshold]

                if len(neighbors) < 2:
                    continue

                # Count edges between neighbors
                neighbor_edges = 0
                possible_edges = len(neighbors) * (len(neighbors) - 1) / 2

                for j in range(len(neighbors)):
                    for k in range(j + 1, len(neighbors)):
                        if self.similarity_matrix[neighbors[j], neighbors[k]] >= threshold:
                            neighbor_edges += 1

                if possible_edges > 0:
                    clustering_coefficients.append(neighbor_edges / possible_edges)

            if clustering_coefficients:
                self.graph_metrics['average_clustering_coefficient'] = sum(clustering_coefficients) / len(clustering_coefficients)
            else:
                self.graph_metrics['average_clustering_coefficient'] = 0.0

    def to_dict(self) -> Dict[str, Any]:
        """Convert graph to dictionary for storage.

        Returns:
            Dictionary representation of the graph
        """
        return {
            'nodes': self.nodes,
            'edges': self.edges,
            'graph_metrics': self.graph_metrics
        }


class HypothesisCluster:
    """Represents a cluster of similar hypotheses."""

    def __init__(
        self,
        cluster_id: str,
        member_ids: List[str],
        theme: Optional[str] = None
    ):
        """Initialize cluster.

        Args:
            cluster_id: Unique cluster identifier
            member_ids: List of hypothesis IDs in this cluster
            theme: Optional cluster theme
        """
        self.cluster_id = cluster_id
        self.member_ids = member_ids
        self.theme = theme
        self.representative_id: Optional[str] = None
        self.internal_similarity: float = 0.0
        self.shared_concepts: List[str] = []
        self.distinguishing_features: List[str] = []

    def to_dict(self) -> Dict[str, Any]:
        """Convert cluster to dictionary for storage.

        Returns:
            Dictionary representation of the cluster
        """
        return {
            'cluster_id': self.cluster_id,
            'member_hypotheses': self.member_ids,
            'cluster_theme': self.theme,
            'representative_hypothesis': self.representative_id,
            'internal_similarity': self.internal_similarity,
            'shared_concepts': self.shared_concepts,
            'distinguishing_features': self.distinguishing_features
        }


class ProximityAgent:
    """Agent responsible for calculating hypothesis similarity and clustering.

    Uses embedding-based similarity calculation for efficiency:
    - Embeddings via OpenAI text-embedding-3-small (1536 dims) through Argo
    - Fallback to local sentence-transformers if Argo unavailable
    - LLM used ONLY for cluster summaries via GenerateClusterSummary BAML function
    """

    # Default clustering parameters
    DEFAULT_SIMILARITY_THRESHOLD = 0.7  # Minimum similarity for edge creation
    DEFAULT_CLUSTER_METHOD = "hierarchical"

    def __init__(
        self,
        task_queue: TaskQueue,
        context_memory: ContextMemory,
        llm_provider: LLMProvider,
        config: Optional[Dict[str, Any]] = None
    ):
        """Initialize ProximityAgent with dependencies.

        Args:
            task_queue: Task queue for receiving proximity tasks
            context_memory: Context memory for storing/retrieving proximity data
            llm_provider: LLM provider for cluster summaries
            config: Optional configuration parameters
        """
        self.task_queue = task_queue
        self.context_memory = context_memory
        self.llm_provider = llm_provider

        # Configuration
        config = config or {}
        self.similarity_threshold = config.get('similarity_threshold', self.DEFAULT_SIMILARITY_THRESHOLD)
        self.clustering_method = config.get('clustering_method', self.DEFAULT_CLUSTER_METHOD)

        # Initialize embedding service
        self.embedding_service = EmbeddingService(context_memory=context_memory)

        # Initialize BAML wrapper for cluster summaries
        self.baml_wrapper = BAMLWrapper(provider=llm_provider)

        # State tracking
        self._proximity_graph: Optional[ProximityGraph] = None
        self._clusters: List[HypothesisCluster] = []
        self._calculation_count = 0

        logger.info("ProximityAgent initialized with embedding-based similarity")

    async def calculate_proximity(
        self,
        hypotheses: List[Hypothesis],
        research_goal: ResearchGoal,
        similarity_threshold: Optional[float] = None,
        update_existing: bool = False
    ) -> ProximityGraph:
        """Calculate proximity graph for a set of hypotheses.

        Uses embedding-based similarity for efficient calculation:
        - O(n) embedding calls for n hypotheses
        - O(n²) math operations for similarity matrix
        - Significantly faster than LLM-based comparison

        Args:
            hypotheses: List of hypotheses to analyze
            research_goal: Research goal for context
            similarity_threshold: Minimum similarity for edge creation (default: 0.7)
            update_existing: Whether to update existing graph or create new

        Returns:
            ProximityGraph with nodes, edges, and metrics
        """
        if len(hypotheses) < 2:
            logger.warning("Need at least 2 hypotheses for proximity calculation")
            return ProximityGraph()

        similarity_threshold = similarity_threshold or self.similarity_threshold

        # Create or update graph
        if update_existing and self._proximity_graph:
            graph = self._proximity_graph
        else:
            graph = ProximityGraph()

        # Add all hypotheses as nodes
        for hyp in hypotheses:
            graph.add_node(str(hyp.id))

        # Prepare hypothesis data for embedding
        hyp_data = [(str(hyp.id), hyp.full_description) for hyp in hypotheses]

        logger.info(f"Calculating embeddings for {len(hypotheses)} hypotheses...")

        # Calculate similarity matrix using embeddings
        similarity_matrix = await self.embedding_service.batch_similarity(
            hypotheses=hyp_data,
            use_cache=True
        )

        graph.similarity_matrix = similarity_matrix

        # Create edges based on threshold
        for i in range(len(hypotheses)):
            for j in range(i + 1, len(hypotheses)):
                similarity = similarity_matrix[i, j]

                if similarity >= similarity_threshold:
                    graph.add_edge(
                        source_id=str(hypotheses[i].id),
                        target_id=str(hypotheses[j].id),
                        similarity_score=float(similarity)
                    )

        # Calculate graph metrics
        graph.calculate_metrics()

        self._proximity_graph = graph
        self._calculation_count += 1

        logger.info(
            f"Proximity graph calculated: {len(graph.nodes)} nodes, "
            f"{len(graph.edges)} edges, density={graph.graph_metrics.get('density', 0):.3f}"
        )

        # Store in context memory
        await self._store_proximity_graph(graph)

        return graph

    async def identify_clusters(
        self,
        hypotheses: List[Hypothesis],
        research_goal: ResearchGoal,
        proximity_graph: Optional[ProximityGraph] = None
    ) -> List[HypothesisCluster]:
        """Identify clusters of similar hypotheses.

        Uses similarity matrix from proximity graph to perform clustering.
        Then generates LLM-based summaries for each cluster.

        Args:
            hypotheses: List of hypotheses to cluster
            research_goal: Research goal for context
            proximity_graph: Optional pre-computed proximity graph

        Returns:
            List of HypothesisCluster objects with summaries
        """
        # Use existing graph or calculate new one
        if proximity_graph is None:
            proximity_graph = await self.calculate_proximity(hypotheses, research_goal)

        if proximity_graph.similarity_matrix is None:
            logger.warning("No similarity matrix available for clustering")
            return []

        # Perform clustering using similarity matrix
        cluster_assignments = self._perform_clustering(
            proximity_graph.similarity_matrix,
            threshold=self.similarity_threshold
        )

        # Create cluster objects
        clusters = []
        hyp_id_map = {str(hyp.id): hyp for hyp in hypotheses}

        for cluster_idx, member_indices in cluster_assignments.items():
            cluster_id = f"cluster_{uuid4().hex[:8]}"
            member_ids = [str(hypotheses[i].id) for i in member_indices]

            cluster = HypothesisCluster(
                cluster_id=cluster_id,
                member_ids=member_ids
            )

            # Calculate internal similarity
            if len(member_indices) > 1:
                internal_sims = []
                for i in range(len(member_indices)):
                    for j in range(i + 1, len(member_indices)):
                        sim = proximity_graph.similarity_matrix[member_indices[i], member_indices[j]]
                        internal_sims.append(sim)
                cluster.internal_similarity = float(np.mean(internal_sims))
            else:
                cluster.internal_similarity = 1.0

            clusters.append(cluster)

        logger.info(f"Identified {len(clusters)} clusters")

        # Generate summaries for each cluster using BAML
        for cluster in clusters:
            cluster_hyps = [hyp_id_map[hid] for hid in cluster.member_ids if hid in hyp_id_map]
            await self._generate_cluster_summary(cluster, cluster_hyps, research_goal)

        self._clusters = clusters

        # Store in context memory
        await self._store_clusters(clusters)

        return clusters

    def _perform_clustering(
        self,
        similarity_matrix: np.ndarray,
        threshold: float
    ) -> Dict[int, List[int]]:
        """Perform clustering on similarity matrix.

        Uses a simple threshold-based clustering approach:
        - Create connected components based on similarity threshold
        - Each component becomes a cluster

        Args:
            similarity_matrix: n x n similarity matrix
            threshold: Minimum similarity for cluster membership

        Returns:
            Dictionary mapping cluster_idx -> list of hypothesis indices
        """
        n = similarity_matrix.shape[0]
        visited = set()
        clusters = {}
        cluster_idx = 0

        def dfs(node: int, cluster_members: List[int]) -> None:
            """Depth-first search to find connected component."""
            visited.add(node)
            cluster_members.append(node)

            for neighbor in range(n):
                if neighbor not in visited and similarity_matrix[node, neighbor] >= threshold:
                    dfs(neighbor, cluster_members)

        # Find all connected components
        for i in range(n):
            if i not in visited:
                cluster_members = []
                dfs(i, cluster_members)
                clusters[cluster_idx] = cluster_members
                cluster_idx += 1

        return clusters

    async def _generate_cluster_summary(
        self,
        cluster: HypothesisCluster,
        hypotheses: List[Hypothesis],
        research_goal: ResearchGoal
    ) -> None:
        """Generate LLM-based summary for a cluster.

        This is the ONLY place where the Proximity Agent uses LLM.

        Args:
            cluster: Cluster to summarize
            hypotheses: Hypotheses in the cluster
            research_goal: Research goal for context
        """
        if len(hypotheses) == 0:
            return

        try:
            # Convert hypotheses to BAML format
            baml_hypotheses = [python_hypothesis_to_baml(hyp) for hyp in hypotheses]

            # Call BAML function to generate cluster summary
            summary = await self.baml_wrapper.generate_cluster_summary(
                cluster_hypotheses=baml_hypotheses,
                research_goal=research_goal.description,
                cluster_id=cluster.cluster_id
            )

            # Update cluster with summary information
            cluster.theme = summary.theme
            cluster.representative_id = summary.representative_hypothesis_id
            cluster.internal_similarity = summary.internal_similarity
            cluster.shared_concepts = summary.shared_concepts
            cluster.distinguishing_features = summary.distinguishing_features

            logger.info(f"Generated summary for cluster {cluster.cluster_id}: {cluster.theme}")

        except Exception as e:
            logger.error(f"Failed to generate cluster summary: {e}")
            # Provide fallback summary
            cluster.theme = f"Cluster of {len(hypotheses)} related hypotheses"
            cluster.representative_id = cluster.member_ids[0] if cluster.member_ids else None

    async def find_similar_hypotheses(
        self,
        query_hypothesis: Hypothesis,
        candidate_hypotheses: List[Hypothesis],
        top_k: int = 10,
        threshold: float = 0.0
    ) -> List[Tuple[str, float]]:
        """Find hypotheses most similar to a query hypothesis.

        Args:
            query_hypothesis: Hypothesis to compare against
            candidate_hypotheses: Candidates to search
            top_k: Number of top results to return
            threshold: Minimum similarity threshold

        Returns:
            List of (hypothesis_id, similarity_score) tuples, sorted descending
        """
        query_data = (str(query_hypothesis.id), query_hypothesis.full_description)
        candidate_data = [(str(h.id), h.full_description) for h in candidate_hypotheses]

        results = await self.embedding_service.find_similar(
            query_id=query_data[0],
            query_text=query_data[1],
            candidates=candidate_data,
            top_k=top_k,
            threshold=threshold,
            use_cache=True
        )

        return results

    async def _store_proximity_graph(self, graph: ProximityGraph) -> None:
        """Store proximity graph in context memory.

        Args:
            graph: Proximity graph to store
        """
        try:
            await self.context_memory.set('proximity_graph', graph.to_dict())
        except Exception as e:
            logger.error(f"Failed to store proximity graph: {e}")

    async def _store_clusters(self, clusters: List[HypothesisCluster]) -> None:
        """Store clusters in context memory.

        Args:
            clusters: List of clusters to store
        """
        try:
            cluster_data = [c.to_dict() for c in clusters]
            await self.context_memory.set('hypothesis_clusters', cluster_data)
        except Exception as e:
            logger.error(f"Failed to store clusters: {e}")

    def get_statistics(self) -> Dict[str, Any]:
        """Get proximity agent statistics.

        Returns:
            Dictionary with usage statistics
        """
        embedding_stats = self.embedding_service.get_stats()

        return {
            'calculation_count': self._calculation_count,
            'num_clusters': len(self._clusters),
            'num_nodes': len(self._proximity_graph.nodes) if self._proximity_graph else 0,
            'num_edges': len(self._proximity_graph.edges) if self._proximity_graph else 0,
            'graph_density': self._proximity_graph.graph_metrics.get('density', 0.0) if self._proximity_graph else 0.0,
            'embedding_stats': embedding_stats
        }
