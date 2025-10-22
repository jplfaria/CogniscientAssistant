# ACADEMY-Inspired Patterns for AI Co-Scientist

**Status:** Active - To Be Implemented
**Version:** 1.0
**Last Updated:** 2025-10-22
**Related Docs:**
- `docs/architecture-comparison-academy.md` - Full architecture comparison
- `specs-source/references/academy-federated-agents-2025.pdf` - ACADEMY paper

## Overview

This document specifies three ACADEMY-inspired patterns that will be integrated into AI Co-Scientist to improve scalability, efficiency, and proactive behavior:

1. **Autonomous Monitoring Loops** - Continuous background monitoring for quality assurance
2. **Proxy References for Large Data** - Lazy loading to reduce memory and improve performance
3. **Explicit State Separation** - Clear distinction between ephemeral and persistent state

These patterns are adopted from ACADEMY (Federated Agent Middleware) but implemented in our single-process architecture without the full distributed systems complexity.

## Pattern 1: Autonomous Monitoring Loops

### Specification Reference
- **Primary**: Phase 15 (Meta-Review Agent) - `specs/012-meta-review-agent.md`
- **Supporting**: Phase 8 (Supervisor Agent) - `specs/008-supervisor-agent.md`

### Implementation Details

See `specs/012-meta-review-agent.md` - "Autonomous Monitoring Loops" section for full implementation.

**Key Points:**
- Meta-Review Agent runs background monitoring loop
- Checks research health every 10 minutes (configurable)
- Triggers automatic interventions (paradigm shifts, evolution, conflict resolution)
- Uses `asyncio.create_task()` for non-blocking execution
- Graceful shutdown via `asyncio.Event()`

**Testing Requirements:**
- `tests/unit/test_meta_review_monitoring.py` - Lifecycle, intervention triggers
- `tests/integration/test_phase15_autonomous_monitoring_real.py` - Real workflow testing

**Implementation Phase:** Phase 15b (after basic meta-review in 15a)

## Pattern 2: Proxy References for Large Data

### Specification Reference
- **Primary**: Phase 4 (Context Memory) - `specs/015-context-memory.md`
- **Used By**: All agent phases (9-15) that fetch hypothesis data

### Motivation

**Problem**: Agents load full hypothesis objects with all reviews, matches, and lineage upfront
- High memory usage (50+ hypotheses × 10-20 KB each = 500 KB-1 MB in memory)
- Slow operations (serialize/deserialize everything)
- Wasteful (agent may only need summary data)

**Solution**: Return lightweight proxy objects that load data on-demand

### HypothesisProxy Implementation

```python
# src/context/proxy.py

from __future__ import annotations
from typing import TYPE_CHECKING, Optional, List
from dataclasses import dataclass

if TYPE_CHECKING:
    from src.context.memory import ContextMemory
    from src.models.hypothesis import Hypothesis
    from src.models.review import Review
    from src.models.tournament import TournamentMatch


@dataclass
class HypothesisSummary:
    """Minimal hypothesis information for initial comparison."""
    id: str
    title: str
    elo_rating: float
    generation_iteration: int
    created_at: str


class HypothesisProxy:
    """Lightweight reference to hypothesis with lazy loading.

    This class provides on-demand access to hypothesis data, reducing
    memory usage and improving performance for operations that don't
    need full hypothesis details.

    Inspired by ACADEMY's ProxyStore pattern for large data transfer.
    """

    def __init__(
        self,
        hypothesis_id: str,
        context_memory: 'ContextMemory',
        summary: Optional[HypothesisSummary] = None
    ):
        """Initialize proxy with hypothesis ID and context memory.

        Args:
            hypothesis_id: Unique identifier for hypothesis
            context_memory: Context memory instance for data fetching
            summary: Optional pre-loaded summary data
        """
        self.id = hypothesis_id
        self._context = context_memory
        self._summary = summary

        # Lazy-loaded data (None until fetched)
        self._hypothesis: Optional['Hypothesis'] = None
        self._reviews: Optional[List['Review']] = None
        self._matches: Optional[List['TournamentMatch']] = None
        self._lineage: Optional[List['Hypothesis']] = None
        self._cluster_id: Optional[str] = None

    async def get_summary(self) -> HypothesisSummary:
        """Get minimal summary (cached, no fetch needed if provided at init).

        Returns:
            HypothesisSummary: Basic hypothesis information
        """
        if self._summary is None:
            # Load minimal data only
            hyp = await self.get_hypothesis()
            self._summary = HypothesisSummary(
                id=hyp.id,
                title=hyp.title,
                elo_rating=hyp.elo_rating,
                generation_iteration=hyp.generation_iteration,
                created_at=hyp.created_at.isoformat()
            )
        return self._summary

    async def get_hypothesis(self) -> 'Hypothesis':
        """Lazy load full hypothesis data.

        Returns:
            Hypothesis: Complete hypothesis object
        """
        if self._hypothesis is None:
            self._hypothesis = await self._context.get_hypothesis(self.id)
        return self._hypothesis

    async def get_reviews(self) -> List['Review']:
        """Lazy load hypothesis reviews.

        Returns:
            List[Review]: All reviews for this hypothesis
        """
        if self._reviews is None:
            self._reviews = await self._context.get_reviews(self.id)
        return self._reviews

    async def get_matches(self) -> List['TournamentMatch']:
        """Lazy load tournament match history.

        Returns:
            List[TournamentMatch]: All tournament matches involving this hypothesis
        """
        if self._matches is None:
            self._matches = await self._context.get_match_history(self.id)
        return self._matches

    async def get_lineage(self) -> List['Hypothesis']:
        """Lazy load hypothesis evolution lineage.

        Returns:
            List[Hypothesis]: Ancestor hypotheses (evolved from)
        """
        if self._lineage is None:
            self._lineage = await self._context.get_hypothesis_lineage(self.id)
        return self._lineage

    async def get_cluster_id(self) -> Optional[str]:
        """Lazy load cluster assignment.

        Returns:
            Optional[str]: Cluster ID if hypothesis is clustered
        """
        if self._cluster_id is None:
            self._cluster_id = await self._context.get_hypothesis_cluster(self.id)
        return self._cluster_id

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization (summary only).

        Returns:
            dict: Serializable representation with minimal data
        """
        return {
            'id': self.id,
            'proxy': True,  # Flag indicating this is a proxy
            'summary': self._summary.__dict__ if self._summary else None
        }

    async def resolve_all(self) -> 'Hypothesis':
        """Fully resolve all lazy-loaded data.

        Useful for operations that definitely need everything.

        Returns:
            Hypothesis: Full hypothesis with all data loaded
        """
        hypothesis = await self.get_hypothesis()

        # Pre-load all related data
        await self.get_reviews()
        await self.get_matches()
        await self.get_lineage()
        await self.get_cluster_id()

        return hypothesis
```

### Context Memory Integration

```python
# src/context/memory.py

class ContextMemory:
    """Context memory with proxy support."""

    async def get_hypothesis_proxy(
        self,
        hypothesis_id: str,
        include_summary: bool = True
    ) -> HypothesisProxy:
        """Get lightweight proxy instead of full hypothesis.

        Args:
            hypothesis_id: Hypothesis identifier
            include_summary: Pre-load summary data (avoids extra fetch)

        Returns:
            HypothesisProxy: Lazy-loading proxy object
        """
        summary = None
        if include_summary:
            # Load minimal data only (from index file, not full hypothesis)
            summary = await self._get_hypothesis_summary(hypothesis_id)

        return HypothesisProxy(
            hypothesis_id=hypothesis_id,
            context_memory=self,
            summary=summary
        )

    async def _get_hypothesis_summary(self, hypothesis_id: str) -> HypothesisSummary:
        """Get hypothesis summary from index (fast, no full load).

        Args:
            hypothesis_id: Hypothesis identifier

        Returns:
            HypothesisSummary: Minimal hypothesis data
        """
        # Load from hypotheses index file (small JSON with all summaries)
        index_file = self.base_path / "hypotheses_index.json"
        if index_file.exists():
            with open(index_file, 'r') as f:
                index = json.load(f)
                if hypothesis_id in index:
                    data = index[hypothesis_id]
                    return HypothesisSummary(**data)

        # Fallback: load full hypothesis (slower)
        hyp = await self.get_hypothesis(hypothesis_id)
        return HypothesisSummary(
            id=hyp.id,
            title=hyp.title,
            elo_rating=hyp.elo_rating,
            generation_iteration=hyp.generation_iteration,
            created_at=hyp.created_at.isoformat()
        )

    async def update_hypotheses_index(self, hypothesis: 'Hypothesis'):
        """Update the summary index when hypothesis is created/modified.

        Args:
            hypothesis: Hypothesis to add/update in index
        """
        index_file = self.base_path / "hypotheses_index.json"

        # Load existing index
        if index_file.exists():
            with open(index_file, 'r') as f:
                index = json.load(f)
        else:
            index = {}

        # Update entry
        index[hypothesis.id] = {
            'id': hypothesis.id,
            'title': hypothesis.title,
            'elo_rating': hypothesis.elo_rating,
            'generation_iteration': hypothesis.generation_iteration,
            'created_at': hypothesis.created_at.isoformat()
        }

        # Save index
        with open(index_file, 'w') as f:
            json.dump(index, f, indent=2)
```

### Agent Usage Pattern

```python
# Example: RankingAgent using proxies

class RankingAgent:
    """Ranking agent with proxy-based data loading."""

    async def compare_hypotheses(
        self,
        hypothesis_a_id: str,
        hypothesis_b_id: str
    ) -> ComparisonResult:
        """Compare hypotheses using proxy pattern.

        Tools can fetch data on-demand through proxy.
        """
        # Get proxies (lightweight - just IDs and summaries)
        proxy_a = await self.context.get_hypothesis_proxy(hypothesis_a_id)
        proxy_b = await self.context.get_hypothesis_proxy(hypothesis_b_id)

        # Tool calling with proxies
        # LLM decides what data it actually needs
        comparison = await self._compare_with_tools(proxy_a, proxy_b)

        return comparison

    async def _compare_with_tools(
        self,
        proxy_a: HypothesisProxy,
        proxy_b: HypothesisProxy
    ) -> ComparisonResult:
        """Comparison with tools that fetch through proxy.

        Tools call proxy methods to get data on-demand.
        """
        from baml_client import b

        # Pass proxy IDs to BAML
        # Tools registered with ability to access proxies
        return await b.CompareHypothesesWithTools(
            hypothesis_a_id=proxy_a.id,
            hypothesis_b_id=proxy_b.id
        )
```

### Tool Handler with Proxy Support

```python
# src/tools/hypothesis_tools.py

class GetHypothesisDetailsTool(ToolHandler):
    """Get hypothesis details with proxy-aware loading."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Fetch hypothesis data on-demand.

        Args:
            parameters: {
                'hypothesis_id': str,
                'include_reviews': bool = False,
                'include_matches': bool = False,
                'summary_only': bool = False
            }

        Returns:
            dict: Hypothesis data (minimal or full based on parameters)
        """
        hyp_id = parameters['hypothesis_id']
        summary_only = parameters.get('summary_only', False)

        if summary_only:
            # Return just summary (fast)
            proxy = await self.context.get_hypothesis_proxy(hyp_id)
            summary = await proxy.get_summary()
            return summary.__dict__
        else:
            # Fetch full hypothesis
            proxy = await self.context.get_hypothesis_proxy(hyp_id, include_summary=False)
            hypothesis = await proxy.get_hypothesis()

            result = hypothesis.to_dict()

            # Optionally include related data
            if parameters.get('include_reviews', False):
                reviews = await proxy.get_reviews()
                result['reviews'] = [r.to_dict() for r in reviews]

            if parameters.get('include_matches', False):
                matches = await proxy.get_matches()
                result['matches'] = [m.to_dict() for m in matches]

            return result
```

### Benefits

1. **Memory Efficiency**: Load only data actually needed (50-80% reduction)
2. **Performance**: Faster operations (summary-only comparisons ~5x faster)
3. **Scalability**: Handle 100+ hypotheses without memory issues
4. **Flexibility**: Agents choose granularity of data loading

### Testing Requirements

```python
# tests/unit/test_hypothesis_proxy.py

@pytest.mark.asyncio
async def test_hypothesis_proxy_lazy_loading():
    """Test that proxy delays loading until accessed."""
    context = MockContextMemory()
    proxy = HypothesisProxy("hyp_abc123", context)

    # No data loaded yet
    assert proxy._hypothesis is None
    assert proxy._reviews is None

    # Access triggers load
    hyp = await proxy.get_hypothesis()
    assert hyp is not None
    assert proxy._hypothesis is hyp  # Cached

    # Second access uses cache (no fetch)
    hyp2 = await proxy.get_hypothesis()
    assert hyp2 is hyp  # Same object

@pytest.mark.asyncio
async def test_proxy_summary_only():
    """Test summary-only access (no full load)."""
    context = MockContextMemory()
    proxy = await context.get_hypothesis_proxy("hyp_abc123", include_summary=True)

    # Summary available without full load
    summary = await proxy.get_summary()
    assert summary.id == "hyp_abc123"
    assert summary.title is not None

    # Full hypothesis not loaded
    assert proxy._hypothesis is None
```

### Implementation Phase

- **Phase 4b** (after basic ContextMemory in 4a): Implement HypothesisProxy
- **Phase 9+**: Update all agents to use proxies instead of full objects

## Pattern 3: Explicit State Separation

### Specification Reference
- **Applies To**: All agent phases (8-15)

### Motivation

**Problem**: Ambiguous state management in agent classes
- Unclear what persists across restarts
- Hard to test (don't know what to reset)
- Difficult to debug (where is state stored?)

**Solution**: Explicit separation of ephemeral vs persistent state

### Agent State Structure

```python
# All agents follow this pattern

class AgentBase:
    """Base class for agents with explicit state separation."""

    def __init__(self, context_memory: ContextMemory, agent_name: str):
        self.context = context_memory
        self.agent_name = agent_name

        # === EPHEMERAL STATE (reset on restart, not shared) ===
        self.cache: dict = {}  # In-memory performance cache
        self.request_count: int = 0  # Session statistics
        self.temp_data: List = []  # Temporary processing data

        # === PERSISTENT STATE (survives restart, potentially shared) ===
        # Load from context memory
        persistent = self.context.get_agent_state(agent_name)
        self.total_processed: int = persistent.get('total_processed', 0)
        self.performance_metrics: dict = persistent.get('metrics', {})
        self.configuration: dict = persistent.get('config', {})

    async def save_state(self):
        """Persist important state to context memory."""
        await self.context.update_agent_state(self.agent_name, {
            'total_processed': self.total_processed,
            'metrics': self.performance_metrics,
            'config': self.configuration
        })

    def reset_ephemeral_state(self):
        """Reset ephemeral state (for testing or restart)."""
        self.cache = {}
        self.request_count = 0
        self.temp_data = []
```

### Context Memory Agent State Management

```python
# src/context/memory.py

class ContextMemory:
    """Context memory with agent state management."""

    def get_agent_state(self, agent_name: str) -> dict:
        """Get persistent state for an agent.

        Args:
            agent_name: Name of agent (e.g., 'generation_agent')

        Returns:
            dict: Persistent state data
        """
        state_file = self.base_path / f"agent_state_{agent_name}.json"
        if state_file.exists():
            with open(state_file, 'r') as f:
                return json.load(f)
        return {}

    async def update_agent_state(self, agent_name: str, state: dict):
        """Save persistent state for an agent.

        Args:
            agent_name: Name of agent
            state: State data to persist
        """
        state_file = self.base_path / f"agent_state_{agent_name}.json"

        # Merge with existing state
        existing = self.get_agent_state(agent_name)
        existing.update(state)

        # Save atomically
        temp_file = state_file.with_suffix('.tmp')
        with open(temp_file, 'w') as f:
            json.dump(existing, f, indent=2)
        temp_file.replace(state_file)

        logger.debug(f"Saved state for {agent_name}")
```

### Example: GenerationAgent with State Separation

```python
# src/agents/generation_agent.py

class GenerationAgent:
    """Hypothesis generation agent with explicit state management."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

        # === EPHEMERAL STATE ===
        # These are reset every time the agent restarts
        # Used for performance optimization, temporary calculations
        self.cache: dict = {}  # In-memory cache for recent results
        self.request_count: int = 0  # How many requests this session
        self.temp_papers: List = []  # Temporary literature search results

        # === PERSISTENT STATE ===
        # These survive across restarts and track long-term performance
        agent_state = self.context.get_agent_state('generation_agent')

        self.total_generated: int = agent_state.get('total_generated', 0)
        self.strategy_stats: dict = agent_state.get('strategy_performance', {
            'literature_based': {'count': 0, 'avg_elo': 0},
            'debate': {'count': 0, 'avg_elo': 0},
            'assumptions': {'count': 0, 'avg_elo': 0},
            'expansion': {'count': 0, 'avg_elo': 0}
        })
        self.cumulative_avg_elo: float = agent_state.get('cumulative_avg_elo', 0.0)

    async def generate_hypothesis(
        self,
        research_goal: str,
        strategy: str = "literature_based"
    ) -> Hypothesis:
        """Generate hypothesis and update both ephemeral and persistent state."""
        from baml_client import b

        # Use ephemeral cache if available
        cache_key = f"{research_goal}:{strategy}"
        if cache_key in self.cache:
            logger.debug("Using cached generation")
            return self.cache[cache_key]

        # Generate hypothesis
        hypothesis = await b.GenerateHypothesis(
            research_goal=research_goal,
            strategy=strategy
        )

        # Update ephemeral state
        self.cache[cache_key] = hypothesis
        self.request_count += 1

        # Update persistent state
        self.total_generated += 1
        self.strategy_stats[strategy]['count'] += 1

        # Save persistent state periodically
        if self.total_generated % 10 == 0:
            await self.save_state()

        return hypothesis

    async def save_state(self):
        """Persist important state to context memory."""
        await self.context.update_agent_state('generation_agent', {
            'total_generated': self.total_generated,
            'strategy_performance': self.strategy_stats,
            'cumulative_avg_elo': self.cumulative_avg_elo
        })

    def reset_cache(self):
        """Reset ephemeral state (for testing or memory management)."""
        self.cache = {}
        self.temp_papers = []
        self.request_count = 0
```

### Benefits

1. **Clarity**: Obvious what persists vs what's temporary
2. **Testability**: Easy to reset ephemeral state between tests
3. **Debugging**: Know where to look for state issues
4. **Performance**: Conscious decisions about what to persist
5. **Future-Proof**: Preparation for distributed deployment (clear state boundaries)

### Testing Requirements

```python
# tests/unit/test_agent_state_separation.py

def test_ephemeral_state_not_persisted():
    """Test that ephemeral state is not saved."""
    context = MockContextMemory()
    agent = GenerationAgent(context)

    # Modify ephemeral state
    agent.cache['test'] = 'value'
    agent.request_count = 5

    # Save state
    agent.save_state()

    # Create new agent instance
    agent2 = GenerationAgent(context)

    # Ephemeral state reset
    assert agent2.cache == {}
    assert agent2.request_count == 0

def test_persistent_state_survives():
    """Test that persistent state is saved and loaded."""
    context = MockContextMemory()
    agent = GenerationAgent(context)

    # Modify persistent state
    agent.total_generated = 100
    agent.strategy_stats['literature_based']['count'] = 50

    # Save state
    agent.save_state()

    # Create new agent instance
    agent2 = GenerationAgent(context)

    # Persistent state loaded
    assert agent2.total_generated == 100
    assert agent2.strategy_stats['literature_based']['count'] == 50
```

### Implementation Phase

- **Phase 4c** (after ContextMemory): Add agent state management methods
- **Phase 8+**: Update all agents to follow explicit state separation pattern

## Implementation Timeline

### Phase 4b-c: Context Memory Enhancements
- [ ] Implement HypothesisProxy class
- [ ] Add proxy support to ContextMemory
- [ ] Create hypotheses_index.json for fast summaries
- [ ] Add agent state management (get_agent_state, update_agent_state)
- [ ] Write unit tests for proxy and state management

### Phase 8+: Agent Updates (State Separation)
- [ ] Update SupervisorAgent with explicit state separation
- [ ] Update GenerationAgent with explicit state separation
- [ ] Update ReflectionAgent with explicit state separation
- [ ] Update RankingAgent with explicit state separation
- [ ] Update EvolutionAgent with explicit state separation
- [ ] Update ProximityAgent with explicit state separation

### Phase 9+: Agent Updates (Proxy Usage)
- [ ] Update GenerationAgent to use proxies
- [ ] Update ReflectionAgent to use proxies
- [ ] Update RankingAgent to use proxies (major benefit)
- [ ] Update EvolutionAgent to use proxies (major benefit)
- [ ] Update ProximityAgent to use proxies
- [ ] Update tool handlers to work with proxies

### Phase 15b: Autonomous Monitoring
- [ ] Implement autonomous monitoring loop in MetaReviewAgent
- [ ] Add monitoring configuration to config files
- [ ] Integrate with SupervisorAgent for interventions
- [ ] Write unit and integration tests for monitoring

## Success Metrics

### Proxy References
- **Memory Reduction**: 50-80% reduction in hypothesis data loaded
- **Performance**: 3-5x faster for summary-only operations
- **Scalability**: Handle 100+ hypotheses without memory issues

### State Separation
- **Clarity**: 100% of agent state clearly marked ephemeral or persistent
- **Testability**: All agents can reset ephemeral state for testing
- **Reliability**: No unexpected state persistence issues

### Autonomous Monitoring
- **Detection Rate**: >90% of quality issues detected automatically
- **Intervention Quality**: >85% of interventions improve research trajectory
- **User Satisfaction**: Reduced manual intervention required

## References

- **ACADEMY Paper**: `specs-source/references/academy-federated-agents-2025.pdf`
- **Architecture Comparison**: `docs/architecture-comparison-academy.md`
- **BAML vs Tool Calling**: `docs/baml-vs-tool-calling.md`
- **Context Memory Spec**: `specs/015-context-memory.md`
- **Meta-Review Spec**: `specs/012-meta-review-agent.md`
