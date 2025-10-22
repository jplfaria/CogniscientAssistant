# Architecture Comparison: AI Co-Scientist vs ACADEMY

**Status:** Active Reference
**Version:** 1.0
**Last Updated:** 2025-10-22
**ACADEMY Paper:** `specs-source/references/academy-federated-agents-2025.pdf`

## Overview

This document compares AI Co-Scientist's architecture with ACADEMY (Federated Agent Middleware), identifies patterns we can adopt, and provides guidance for potential future migration to distributed systems.

**ACADEMY** (published May 2025) is middleware for building stateful, autonomous agents across federated scientific computing infrastructure (HPC clusters, experimental facilities, distributed data repositories). It was created by researchers at Argonne National Laboratory and the University of Chicago.

## Executive Summary

**Current Decision: Do NOT adopt full ACADEMY framework**
- AI Co-Scientist targets single-machine research assistants
- ACADEMY is designed for federated HPC systems (overkill for our scale)
- Adding distributed middleware would delay Phase 16 timeline by months

**Adopted Patterns from ACADEMY:**
1. ✅ Autonomous monitoring loops (Meta-Review Agent)
2. ✅ Proxy references for large data (Context Memory optimization)
3. ✅ Explicit state separation (ephemeral vs persistent)

**Future Consideration:**
If AI Co-Scientist scales to multi-machine, long-running scientific workflows, or collaborative research infrastructure, ACADEMY provides a proven migration path.

## ACADEMY Architecture Deep Dive

### Core Problem ACADEMY Solves

Traditional agent frameworks (AutoGen, LangChain, CrewAI) fail in scientific contexts because they don't handle:
- **Heterogeneous resources**: HPC clusters + experimental facilities + data repositories
- **Asynchronous long-running processes**: Simulations taking hours/days
- **High-throughput data flows**: TB-scale datasets
- **Dynamic resource availability**: Compute nodes, instruments coming online/offline
- **Federated infrastructure**: Resources across institutions/networks

### Five Core Components

#### 1. Behavior (Agent Logic Definition)

ACADEMY separates reactive actions from autonomous behavior:

```python
class SensorMonitorAgent(Agent):
    def __init__(self):
        self.last_reading = None  # Internal state
        self.process_threshold = 1.0

    @action  # Remotely invocable by users/other agents
    async def get_last_reading(self) -> float:
        return self.last_reading

    @action
    async def set_process_threshold(self, threshold: float):
        self.process_threshold = threshold

    @loop  # Autonomous control loop (runs in separate thread)
    async def monitor_loop(self, shutdown_event):
        while not shutdown_event.is_set():
            data = await read_sensor_data()
            self.last_reading = data
            if data > self.process_threshold:
                await process_reading(data)
            await asyncio.sleep(1.0)
```

**Key Insight**: Agents aren't just request-response. They have independent control loops that run continuously.

#### 2. Agent (Execution Runtime)

- Multithreaded process executing behavior
- Manages message listening on mailbox
- Spawns control loop threads (`@loop` methods run concurrently)
- Executes actions in thread pools (concurrent request handling)
- Graceful shutdown via signaling mechanisms

#### 3. Handles (Remote Agent References)

```python
# Client-side code
agent_handle = manager.get_handle(agent_id)
result = await agent_handle.get_last_reading()  # Async RPC
await agent_handle.set_process_threshold(2.0)
```

**Handle Multiplexing**:
- Multiple handles in a process share single mailbox
- **Performance**: 41.7% throughput improvement with 52 worker agents
- Reduces threading overhead dramatically

#### 4. Exchange (Message Broker)

**Hybrid Implementation**:
- **Primary**: Direct TCP peer-to-peer messaging (low latency)
- **Fallback**: Redis object store (handles NAT, firewalls, offline agents)

Automatically chooses best transport:
- If agents can reach each other directly → TCP
- If behind firewall/NAT or offline → Redis queue
- Seamless failover without application changes

#### 5. Launcher (Deployment Abstraction)

```python
# Same code, different deployment
manager = Manager(launcher=ThreadLauncher())  # Local testing
manager = Manager(launcher=ProcessLauncher())  # Multi-process
manager = Manager(launcher=ParslLauncher())    # HPC clusters
manager = Manager(launcher=GlobusComputeLauncher())  # Federated
```

**Critical Feature**: Behavior code stays identical. Swap launcher → deploy anywhere.

### Key ACADEMY Innovations

#### 1. Pass-by-Reference for Large Data (ProxyStore)

Instead of serializing 100 MB results in messages:

```python
# Agent A generates large result
large_data = run_simulation()  # 100 MB
proxy = proxystore.put(large_data)  # Store in shared cache
return proxy  # Message contains only reference (~1 KB)

# Agent B receives reference
proxy = await agent_a_handle.run_simulation()
data = proxy.resolve()  # Fetch on-demand from cache
```

**Performance**: 78.8% latency reduction for 100 MB payloads in federated settings

#### 2. State API (Persistent Agent Memory)

```python
class ResearchAgent(Agent):
    def __init__(self):
        # Local state (in-memory, lost on restart)
        self.temp_data = []

        # Persistent state (survives restarts)
        self.state = State()
        self.state['hypothesis_cache'] = {}
        self.state['research_context'] = ResearchContext()
```

**Features**:
- Dictionary-like interface
- Automatic persistence to backend (file, Redis, database)
- Survives agent restarts/migrations
- Shared state between agent instances
- Transactional updates

#### 3. Autonomous Loops vs Request-Response

**Traditional Agent Frameworks**:
```python
# Reactive only - waits for user/agent to call
def generate_hypothesis(research_goal):
    return hypothesis
```

**ACADEMY Pattern**:
```python
class MonitoringAgent(Agent):
    @loop
    async def continuous_monitoring(self, shutdown_event):
        while not shutdown_event.is_set():
            # Agent decides when to act
            new_papers = await check_literature_updates()
            if self.should_generate_hypotheses(new_papers):
                await self.generate_from_papers(new_papers)
            await asyncio.sleep(3600)  # Check hourly
```

## Architecture Comparison

| Aspect | AI Co-Scientist (Current) | ACADEMY | Adoption Decision |
|--------|---------------------------|---------|-------------------|
| **Execution Model** | Single Python process | Distributed multi-process | ❌ No - single-machine sufficient |
| **Agent Definition** | Class methods, BAML for LLM | `@action` + `@loop` decorators | ⚠️ Partial - adopt loop pattern |
| **Communication** | Direct async calls (in-process) | Distributed message passing | ❌ No - unnecessary overhead |
| **State Management** | File-based KV store | Distributed State API | ⚠️ Partial - adopt separation pattern |
| **Deployment** | Local Python process | Pluggable launchers (HPC/cloud) | ❌ No - overkill for current scale |
| **Large Data** | JSON serialization | ProxyStore pass-by-reference | ✅ **YES** - adopt proxy pattern |
| **Agent Coordination** | Supervisor orchestrates sync | Async message passing | ❌ No - sync model works well |
| **Autonomous Behavior** | Reactive (user-triggered) | Continuous monitoring loops | ✅ **YES** - adopt for MetaReview |
| **LLM Integration** | BAML + Tool Calling | Agnostic (any LLM library) | ✅ Compatible - no conflict |
| **Persistence** | `.aicoscientist/` directory | Pluggable backends | ❌ No - file-based works |
| **Error Handling** | Try/catch, fallback logic | Distributed failure recovery | ❌ No - single-process simpler |
| **Resource Management** | OS manages single process | Launcher manages federation | ❌ No - unnecessary complexity |

## Patterns We Are Adopting

### 1. Autonomous Monitoring Loops

**Implementation**: Meta-Review Agent monitors research progress continuously

**Before (Reactive)**:
```python
class MetaReviewAgent:
    async def synthesize_findings(self):
        """Called manually by Supervisor when requested."""
        stats = await self.context_memory.get_review_statistics()
        return await self.baml.SynthesizeFindings(stats)
```

**After (Autonomous)**:
```python
class MetaReviewAgent:
    def __init__(self, context_memory, supervisor):
        self.context_memory = context_memory
        self.supervisor = supervisor
        self.monitoring_task = None
        self._shutdown_event = asyncio.Event()

    async def start_monitoring(self):
        """Start autonomous monitoring loop."""
        if self.monitoring_task is None:
            self.monitoring_task = asyncio.create_task(self._monitoring_loop())

    async def stop_monitoring(self):
        """Gracefully stop monitoring loop."""
        self._shutdown_event.set()
        if self.monitoring_task:
            await self.monitoring_task

    async def _monitoring_loop(self):
        """Continuously monitor research health and intervene proactively."""
        while not self._shutdown_event.is_set():
            try:
                await self._check_research_health()
            except Exception as e:
                logger.error(f"Monitoring error: {e}")

            # Check every 10 minutes
            try:
                await asyncio.wait_for(
                    self._shutdown_event.wait(),
                    timeout=600
                )
            except asyncio.TimeoutError:
                pass

    async def _check_research_health(self):
        """Check for issues and trigger interventions."""
        stats = await self.context_memory.get_review_statistics()

        # Detect stagnation
        if stats.get('hours_since_last_good_hypothesis', 0) > 4:
            logger.warning("Research stagnation detected")
            await self.supervisor.suggest_paradigm_shift()

        # Detect quality issues
        if stats.get('avg_review_score', 1.0) < 0.3:
            logger.warning("Low hypothesis quality detected")
            await self.evolution_agent.trigger_mass_evolution()

        # Detect conflicting evidence
        conflicts = stats.get('conflicting_reviews_count', 0)
        if conflicts > 5:
            logger.info(f"Found {conflicts} conflicting reviews")
            await self._synthesize_conflict_resolution()
```

**Benefits**:
- Proactive system management
- Automatic quality assurance
- Reduced user intervention
- Continuous improvement loop

**Specification Update**: Phase 15 (Meta-Review Agent)

### 2. Proxy References for Large Data

**Implementation**: Context Memory returns lightweight proxies instead of full objects

**Before (Full Serialization)**:
```python
class RankingAgent:
    async def compare_hypotheses(self, hyp_a_id: str, hyp_b_id: str):
        # Fetch everything upfront
        hyp_a = await self.context_memory.get_hypothesis(hyp_a_id)
        hyp_b = await self.context_memory.get_hypothesis(hyp_b_id)
        reviews_a = await self.context_memory.get_reviews(hyp_a_id)
        reviews_b = await self.context_memory.get_reviews(hyp_b_id)
        matches_a = await self.context_memory.get_match_history(hyp_a_id)
        matches_b = await self.context_memory.get_match_history(hyp_b_id)

        # Pass everything to BAML (could be 10-50 KB serialized)
        return await self.baml.CompareHypotheses(
            hyp_a, reviews_a, matches_a,
            hyp_b, reviews_b, matches_b
        )
```

**After (Proxy Pattern)**:
```python
class HypothesisProxy:
    """Lightweight reference to hypothesis with on-demand loading."""

    def __init__(self, hypothesis_id: str, context_memory):
        self.id = hypothesis_id
        self._context_memory = context_memory
        self._hypothesis = None
        self._reviews = None
        self._matches = None

    async def get_hypothesis(self) -> Hypothesis:
        """Lazy load hypothesis data."""
        if self._hypothesis is None:
            self._hypothesis = await self._context_memory.get_hypothesis(self.id)
        return self._hypothesis

    async def get_reviews(self) -> List[Review]:
        """Lazy load reviews."""
        if self._reviews is None:
            self._reviews = await self._context_memory.get_reviews(self.id)
        return self._reviews

    async def get_matches(self) -> List[TournamentMatch]:
        """Lazy load match history."""
        if self._matches is None:
            self._matches = await self._context_memory.get_match_history(self.id)
        return self._matches

    def to_summary(self) -> dict:
        """Minimal summary for initial comparison."""
        return {
            'id': self.id,
            # Add cached basic info if available
        }

class ContextMemory:
    async def get_hypothesis_proxy(self, hypothesis_id: str) -> HypothesisProxy:
        """Return lightweight proxy instead of full object."""
        return HypothesisProxy(hypothesis_id, self)

class RankingAgent:
    async def compare_hypotheses(self, hyp_a_id: str, hyp_b_id: str):
        # Get proxies (lightweight)
        proxy_a = await self.context_memory.get_hypothesis_proxy(hyp_a_id)
        proxy_b = await self.context_memory.get_hypothesis_proxy(hyp_b_id)

        # Tool calling can fetch on-demand
        # Agent decides what data it actually needs
        comparison = await self.compare_with_tools(proxy_a, proxy_b)
        return comparison
```

**Benefits**:
- Reduced memory usage (don't load unnecessary data)
- Faster initial operations (load on-demand)
- Better cache utilization (only cache what's used)
- Complements existing tool calling (tools fetch through proxy)

**Specification Update**: Phase 4 (Context Memory)

### 3. Explicit State Separation

**Implementation**: Clear distinction between ephemeral and persistent state

**Before (Mixed State)**:
```python
class GenerationAgent:
    def __init__(self, context_memory):
        self.context_memory = context_memory
        self.cache = {}  # Is this persistent or ephemeral?
        self.config = {}  # What happens on restart?
```

**After (Explicit Separation)**:
```python
class GenerationAgent:
    def __init__(self, context_memory):
        # Ephemeral state (reset on restart, not shared)
        self.cache = {}  # In-memory cache for performance
        self.request_count = 0  # Session statistics
        self.temp_data = []  # Temporary processing data

        # Persistent state (survives restart, potentially shared)
        self.context_memory = context_memory
        agent_state = context_memory.get_agent_state('generation')
        self.generation_count = agent_state.get('total_generated', 0)
        self.strategy_stats = agent_state.get('strategy_performance', {})

    async def save_state(self):
        """Persist important state to context memory."""
        await self.context_memory.update_agent_state('generation', {
            'total_generated': self.generation_count,
            'strategy_performance': self.strategy_stats
        })

class ContextMemory:
    async def get_agent_state(self, agent_name: str) -> dict:
        """Get persistent state for an agent."""
        state_file = self.base_path / f"agent_state_{agent_name}.json"
        if state_file.exists():
            with open(state_file, 'r') as f:
                return json.load(f)
        return {}

    async def update_agent_state(self, agent_name: str, state: dict):
        """Save persistent state for an agent."""
        state_file = self.base_path / f"agent_state_{agent_name}.json"
        with open(state_file, 'w') as f:
            json.dump(state, f, indent=2)
```

**Benefits**:
- Clear expectations about what persists
- Easier debugging (know where state lives)
- Better testing (can reset ephemeral state)
- Preparation for potential distributed deployment

**Specification Update**: All agent phases (9-15)

## When Should We Consider Full ACADEMY Adoption?

### Current State: Single-Machine Architecture
- User runs `aicoscientist` CLI on their laptop/workstation
- All agents execute in single Python process
- Context stored in local `.aicoscientist/` directory
- Perfect for individual researchers

### Triggers for ACADEMY Migration

#### 1. Multi-Machine Scaling
**Scenario**: User wants to run hypothesis generation across cloud VMs
```python
# Current: All on local machine (20 hypotheses → 5 minutes)
hypotheses = await generation_agent.generate_batch(goal, count=20)

# ACADEMY: Distributed across 5 VMs (20 hypotheses → 1 minute)
gen_handles = [
    manager.launch(GenerationAgent, launcher=AWSLauncher(region='us-east-1')),
    manager.launch(GenerationAgent, launcher=AWSLauncher(region='us-west-2')),
    manager.launch(GenerationAgent, launcher=GCPLauncher(zone='us-central1')),
    # ... 5 agents total
]
results = await asyncio.gather(*[h.generate_batch(goal, count=4) for h in gen_handles])
```

#### 2. Long-Running Research Workflows
**Scenario**: Cancer research requiring days/weeks of continuous work
```python
# ACADEMY pattern: Agents survive restarts, migrate between machines
class LongRunningResearch(Agent):
    @loop
    async def continuous_research(self, shutdown_event):
        while not shutdown_event.is_set():
            # Generate hypotheses
            hypotheses = await self.generate_batch()

            # Run simulations (could take hours)
            for hyp in hypotheses:
                results = await self.run_molecular_simulation(hyp)
                await self.process_results(results)

            # Evolve based on results
            await self.evolve_hypotheses()

            await asyncio.sleep(3600)  # Continue every hour
```

**Benefits**: Agent state persists across:
- Machine restarts
- Network interruptions
- Resource migrations (move from laptop to HPC cluster mid-research)

#### 3. Collaborative Scientific Infrastructure
**Scenario**: Multiple researchers sharing agent infrastructure
```python
# Research team at institution
# Each researcher has agents, share context/results

# Researcher A launches generation agents
await manager_a.launch(GenerationAgent, research_goal_a)

# Researcher B launches ranking agents (can access A's hypotheses)
await manager_b.launch(RankingAgent, shared_context=True)

# Shared Meta-Review agent monitors entire team
meta_agent = await manager.launch(
    MetaReviewAgent,
    launcher=InstitutionHPCLauncher(),
    shared=True
)
```

#### 4. Integration with HPC Systems
**Scenario**: Trigger simulations on supercomputers
```python
class SimulationAgent(Agent):
    @action
    async def run_protein_folding(self, hypothesis: Hypothesis):
        # Submit job to HPC cluster
        job = await self.hpc_launcher.submit(
            script="alphafold_simulation.sh",
            input_file=hypothesis.protein_sequence,
            nodes=128,
            walltime="24:00:00"
        )

        # Wait for completion (could be hours/days)
        results = await job.wait()

        # Process results and update hypothesis
        await self.context_memory.update_hypothesis(
            hypothesis.id,
            simulation_results=results
        )
```

### Migration Path

If we decide to adopt ACADEMY in the future:

#### Phase 1: Patterns (CURRENT - Phase 16-17)
- ✅ Adopt autonomous loops
- ✅ Adopt proxy references
- ✅ Adopt state separation
- Keep single-process architecture

#### Phase 2: Preparation (Future)
- Add `@action` decorators to agent methods (documentation only)
- Formalize agent interfaces
- Extract launcher abstraction (Thread/Process only)
- Add exchange abstraction (in-memory only)

#### Phase 3: Hybrid Deployment (Future)
- Implement ACADEMY launchers
- Support both local and distributed modes
- User chooses deployment at runtime:
  ```bash
  # Local mode (current)
  aicoscientist research "cure cancer"

  # Distributed mode (ACADEMY)
  aicoscientist research "cure cancer" --distributed --workers 10
  ```

#### Phase 4: Full Federation (Future)
- Integrate with institutional HPC systems
- Support multi-user shared infrastructure
- Enable collaborative research workflows

## Key Differences to Maintain

Even if we adopt ACADEMY, we should maintain these AI Co-Scientist advantages:

### 1. BAML Integration
**AI Co-Scientist**: BAML provides type-safe structured outputs
**ACADEMY**: Agnostic to LLM library

**Keep**: BAML is critical for reliable hypothesis/review generation

### 2. Tool Calling for Token Efficiency
**AI Co-Scientist**: Tools reduce token usage 40-90%
**ACADEMY**: No built-in tool calling framework

**Keep**: Our tool calling infrastructure is valuable

### 3. Scientific Research Focus
**AI Co-Scientist**: Hypothesis generation, review, evolution
**ACADEMY**: General scientific computing (simulations, experiments)

**Keep**: Our domain-specific agent types and workflows

### 4. User Experience
**AI Co-Scientist**: Simple CLI, chat interface, immediate results
**ACADEMY**: Complex deployment, distributed systems expertise required

**Keep**: Simplicity for single researchers

## References

- **ACADEMY Paper**: Pauloski et al. (2025) "Empowering Scientific Workflows with Federated Agents"
  - Location: `specs-source/references/academy-federated-agents-2025.pdf`
  - arXiv: https://arxiv.org/abs/2505.05428v2
- **ACADEMY GitHub**: https://github.com/academy-agents/academy
- **ACADEMY Docs**: http://docs.academy-agents.org/
- **ProxyStore**: https://github.com/proxystore/proxystore (large data transfer optimization)

## Conclusion

**Current Decision**: Adopt ACADEMY patterns (loops, proxies, state separation) without full framework.

**Future Path**: If AI Co-Scientist scales to multi-machine, long-running, or collaborative workflows, ACADEMY provides a proven migration path with minimal code changes (thanks to adopted patterns).

**Timeline**:
- **Phase 16-17 (Current)**: Implement adopted patterns in single-process architecture
- **Phase 18+ (Future)**: Monitor user needs for distributed deployment
- **Phase TBD**: Evaluate full ACADEMY adoption if distributed features are requested

This approach gives us the benefits of ACADEMY's design patterns while maintaining the simplicity and focus that makes AI Co-Scientist accessible to individual researchers.
