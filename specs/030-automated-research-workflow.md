# Specification 030: Automated Research Workflow Loop

**Status:** Draft
**Version:** 1.0
**Last Updated:** 2025-10-21
**Dependencies:** 003-research-workflow.md, 008-supervisor-agent.md

## Overview

This specification defines the automated research workflow loop that continuously generates, reviews, ranks, evolves, and synthesizes hypotheses until convergence criteria are met. The system uses Prefect for workflow orchestration, providing pause/resume capabilities, progress streaming, and intelligent convergence detection.

## Motivation

**Current Limitation:** Research workflow requires manual execution of each phase:
```bash
aicoscientist research start "goal"              # Manual
aicoscientist hypothesis generate --count 10     # Manual
aicoscientist hypothesis review hyp_*            # Manual for each
aicoscientist hypothesis rank                    # Manual
aicoscientist hypothesis evolve top_5            # Manual for top 5
aicoscientist research meta-review               # Manual
# Repeat manually if not satisfied...
```

Scientists must manually orchestrate the entire loop and decide when to stop.

**Solution:** Automated research loop that:
- Runs complete workflow cycles automatically
- Streams progress in real-time
- Detects convergence intelligently
- Supports pause/resume/redirect
- Provides transparent status updates

**Example:**
```bash
aicoscientist research start "liver fibrosis treatments" --auto-loop --target-hypotheses 100
# System automatically runs: Generate → Review → Rank → Evolve → MetaReview
# Repeats until: 100 hypotheses reached AND Elo ratings stabilized
# User can monitor progress, pause, or redirect at any time
```

## Architecture

### Workflow Orchestration

```
┌─────────────────────────────────────────────────────────┐
│              Automated Research Loop                     │
│  (Prefect Flow - Long-Running, Pausable)                │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Iteration Cycle      │
         │  (Repeatable)         │
         └───────────┬───────────┘
                     │
                     ├──> 1. Generate Hypotheses (Batch)
                     │         │
                     │         └──> [GenerationAgent Task]
                     │
                     ├──> 2. Review Hypotheses (Parallel)
                     │         │
                     │         └──> [ReflectionAgent Tasks]
                     │
                     ├──> 3. Rank Hypotheses (Tournament)
                     │         │
                     │         └──> [RankingAgent Task]
                     │
                     ├──> 4. Evolve Top Hypotheses (Parallel)
                     │         │
                     │         └──> [EvolutionAgent Tasks]
                     │
                     ├──> 5. Clustering & Synthesis
                     │         │
                     │         ├──> [ProximityAgent Task]
                     │         └──> [MetaReviewAgent Task]
                     │
                     └──> 6. Check Convergence
                               │
                               ├─> Converged? → END
                               └─> Not Converged? → Next Iteration
```

### Technology: Prefect

**Why Prefect (not Temporal, Airflow, or Luigi):**

**Prefect Advantages:**
1. **Native Python**: No separate DSL, pure Python decorators
2. **Event-driven**: Dynamic workflows based on runtime state
3. **Task Mapping**: Built-in parallel task execution
4. **Incremental Progress**: Tasks emit events as they run
5. **Pause/Resume**: Long-running flows can be paused and resumed
6. **Simple Deployment**: No separate cluster needed
7. **Rich UI**: Built-in dashboard for monitoring

**Comparison:**
- **Temporal**: Go-based, requires separate cluster, overkill for single-process workflows
- **Airflow**: DAG-based (not dynamic), heavyweight, designed for batch ETL
- **Luigi**: No built-in pause/resume, limited real-time updates

**Prefect Aligns With:**
- Python-first codebase
- Real-time progress streaming needs
- Pause/resume/redirect requirements
- Single-process deployment model

## Convergence Detection

### Multi-Criteria Convergence

The loop continues until ALL criteria are met:

**Criterion 1: Hypothesis Count Target**
```python
def check_hypothesis_count(research_id: str, target: int) -> bool:
    """Check if target hypothesis count reached."""
    hypotheses = context_memory.get_hypotheses(research_id)
    return len(hypotheses) >= target
```

**Criterion 2: Elo Rating Stability**
```python
def check_elo_stability(
    research_id: str,
    window_size: int = 3,
    max_delta: float = 50.0
) -> bool:
    """Check if top Elo ratings have stabilized."""

    # Get Elo history for top hypotheses
    elo_history = context_memory.get_elo_history(
        research_id=research_id,
        top_n=10
    )

    # Check last N iterations
    if len(elo_history) < window_size:
        return False

    recent = elo_history[-window_size:]

    # Calculate max delta across window
    for i in range(1, len(recent)):
        prev_elos = recent[i-1]
        curr_elos = recent[i]

        for hyp_id in prev_elos:
            if hyp_id in curr_elos:
                delta = abs(curr_elos[hyp_id] - prev_elos[hyp_id])
                if delta > max_delta:
                    return False  # Still changing too much

    return True  # Stable!
```

**Criterion 3: Stagnation Detection**
```python
def check_for_stagnation(
    research_id: str,
    window_size: int = 5,
    min_improvement: float = 0.05
) -> bool:
    """Check if no significant improvement in recent iterations."""

    # Get quality metrics history
    metrics_history = context_memory.get_metrics_history(
        research_id=research_id
    )

    if len(metrics_history) < window_size:
        return False

    recent = metrics_history[-window_size:]

    # Check for improvement
    first_avg_score = recent[0]["average_score"]
    last_avg_score = recent[-1]["average_score"]

    improvement = (last_avg_score - first_avg_score) / first_avg_score

    # Stagnated if < 5% improvement over window
    return improvement < min_improvement
```

**Criterion 4: Iteration Limit**
```python
def check_iteration_limit(
    research_id: str,
    max_iterations: int = 10
) -> bool:
    """Safety limit on iterations."""
    iteration = context_memory.get_iteration_count(research_id)
    return iteration >= max_iterations
```

**Combined Convergence Check:**
```python
def check_convergence(
    research_id: str,
    config: ConvergenceConfig
) -> tuple[bool, str]:
    """
    Check all convergence criteria.

    Returns:
        (converged, reason)
    """

    # Check if target reached
    if not check_hypothesis_count(research_id, config.target_hypotheses):
        return False, "Target hypothesis count not reached"

    # Check Elo stability
    if not check_elo_stability(
        research_id,
        window_size=config.elo_stability_window,
        max_delta=config.elo_max_delta
    ):
        return False, "Elo ratings still fluctuating"

    # Check for stagnation (could be good convergence)
    if check_for_stagnation(
        research_id,
        window_size=config.stagnation_window,
        min_improvement=config.min_improvement
    ):
        return True, "Converged: No significant improvement detected"

    # Check iteration limit (safety)
    if check_iteration_limit(research_id, config.max_iterations):
        return True, "Converged: Maximum iterations reached"

    # All criteria met (normal convergence)
    if check_elo_stability(research_id) and check_hypothesis_count(research_id, config.target_hypotheses):
        return True, "Converged: Target reached and Elo stable"

    return False, "Convergence criteria not met"
```

## Workflow Implementation

### Prefect Flow Definition

**File:** `src/workflows/research_loop.py`

```python
from prefect import flow, task
from prefect.task_runners import ConcurrentTaskRunner
from typing import List
import asyncio

from src.core.models import ResearchGoal, Hypothesis, Review
from src.core.context_memory import ContextMemory
from src.agents.generation import GenerationAgent
from src.agents.reflection import ReflectionAgent
from src.agents.ranking import RankingAgent
from src.agents.evolution import EvolutionAgent
from src.agents.proximity import ProximityAgent
from src.agents.meta_review import MetaReviewAgent


@dataclass
class ConvergenceConfig:
    """Configuration for convergence detection."""
    target_hypotheses: int = 100
    elo_stability_window: int = 3
    elo_max_delta: float = 50.0
    stagnation_window: int = 5
    min_improvement: float = 0.05
    max_iterations: int = 10
    hypotheses_per_iteration: int = 10
    top_n_to_evolve: int = 5


@dataclass
class IterationMetrics:
    """Metrics for a single iteration."""
    iteration: int
    hypotheses_generated: int
    reviews_completed: int
    top_elo_score: float
    average_score: float
    cluster_count: int
    timestamp: datetime


@task(name="generate_hypotheses")
async def generate_hypotheses_task(
    research_goal: ResearchGoal,
    count: int,
    generation_agent: GenerationAgent
) -> List[Hypothesis]:
    """Generate batch of hypotheses."""

    hypotheses = []
    for i in range(count):
        hypothesis = await generation_agent.generate_hypothesis(
            research_goal=research_goal,
            generation_method="literature_based"
        )
        hypotheses.append(hypothesis)

    return hypotheses


@task(name="review_hypotheses")
async def review_hypotheses_task(
    hypotheses: List[Hypothesis],
    reflection_agent: ReflectionAgent
) -> List[Review]:
    """Review hypotheses in parallel."""

    # Create review tasks
    review_tasks = [
        reflection_agent.review_hypothesis(hyp)
        for hyp in hypotheses
    ]

    # Execute in parallel
    reviews = await asyncio.gather(*review_tasks)

    return reviews


@task(name="rank_hypotheses")
async def rank_hypotheses_task(
    research_id: str,
    ranking_agent: RankingAgent
) -> dict:
    """Run tournament ranking."""

    results = await ranking_agent.run_tournament(
        research_id=research_id,
        rounds=3
    )

    return results


@task(name="evolve_top_hypotheses")
async def evolve_top_hypotheses_task(
    research_id: str,
    top_n: int,
    evolution_agent: EvolutionAgent
) -> List[Hypothesis]:
    """Evolve top N hypotheses."""

    # Get top hypotheses by Elo
    context_memory = ContextMemory()
    hypotheses = await context_memory.get_hypotheses(research_id)

    # Sort by Elo
    hypotheses.sort(key=lambda h: h.elo_rating, reverse=True)
    top_hypotheses = hypotheses[:top_n]

    # Evolve in parallel
    evolution_tasks = [
        evolution_agent.evolve_hypothesis(
            hypothesis=hyp,
            strategy="refinement"
        )
        for hyp in top_hypotheses
    ]

    evolved = await asyncio.gather(*evolution_tasks)

    return evolved


@task(name="cluster_and_synthesize")
async def cluster_and_synthesize_task(
    research_id: str,
    proximity_agent: ProximityAgent,
    meta_review_agent: MetaReviewAgent
) -> dict:
    """Cluster hypotheses and create synthesis."""

    # Cluster
    clusters = await proximity_agent.cluster_hypotheses(
        research_id=research_id,
        method="semantic"
    )

    # Synthesize
    synthesis = await meta_review_agent.synthesize_clusters(
        research_id=research_id,
        clusters=clusters
    )

    return {
        "clusters": clusters,
        "synthesis": synthesis
    }


@task(name="check_convergence")
async def check_convergence_task(
    research_id: str,
    config: ConvergenceConfig
) -> tuple[bool, str]:
    """Check if workflow has converged."""
    return check_convergence(research_id, config)


@task(name="emit_progress")
async def emit_progress_task(
    research_id: str,
    iteration: int,
    stage: str,
    message: str
) -> None:
    """Emit progress event for UI streaming."""

    context_memory = ContextMemory()
    await context_memory.emit_progress_event(
        research_id=research_id,
        event_type="progress",
        data={
            "iteration": iteration,
            "stage": stage,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
    )


@flow(
    name="automated_research_loop",
    task_runner=ConcurrentTaskRunner(),
    persist_result=True
)
async def automated_research_loop(
    research_goal: ResearchGoal,
    config: ConvergenceConfig
) -> dict:
    """
    Automated research workflow loop.

    Runs continuous cycles of:
    1. Generate hypotheses
    2. Review hypotheses
    3. Rank hypotheses
    4. Evolve top hypotheses
    5. Cluster and synthesize
    6. Check convergence

    Returns:
        Final research summary with metrics
    """

    # Initialize agents
    context_memory = ContextMemory()
    task_queue = TaskQueue()
    llm_provider = ArgoLLMProvider()

    generation_agent = GenerationAgent(task_queue, context_memory, llm_provider)
    reflection_agent = ReflectionAgent(task_queue, context_memory, llm_provider)
    ranking_agent = RankingAgent(task_queue, context_memory, llm_provider)
    evolution_agent = EvolutionAgent(task_queue, context_memory, llm_provider)
    proximity_agent = ProximityAgent(task_queue, context_memory, llm_provider)
    meta_review_agent = MetaReviewAgent(task_queue, context_memory, llm_provider)

    research_id = research_goal.id
    iteration = 0
    iteration_metrics = []

    # Main loop
    while True:
        iteration += 1

        await emit_progress_task(
            research_id=research_id,
            iteration=iteration,
            stage="starting",
            message=f"Starting iteration {iteration}"
        )

        # Stage 1: Generate hypotheses
        await emit_progress_task(
            research_id, iteration, "generation",
            f"Generating {config.hypotheses_per_iteration} hypotheses..."
        )

        hypotheses = await generate_hypotheses_task(
            research_goal=research_goal,
            count=config.hypotheses_per_iteration,
            generation_agent=generation_agent
        )

        # Stage 2: Review hypotheses
        await emit_progress_task(
            research_id, iteration, "review",
            f"Reviewing {len(hypotheses)} hypotheses..."
        )

        reviews = await review_hypotheses_task(
            hypotheses=hypotheses,
            reflection_agent=reflection_agent
        )

        # Stage 3: Rank hypotheses
        await emit_progress_task(
            research_id, iteration, "ranking",
            "Running tournament ranking..."
        )

        ranking_results = await rank_hypotheses_task(
            research_id=research_id,
            ranking_agent=ranking_agent
        )

        # Stage 4: Evolve top hypotheses
        await emit_progress_task(
            research_id, iteration, "evolution",
            f"Evolving top {config.top_n_to_evolve} hypotheses..."
        )

        evolved = await evolve_top_hypotheses_task(
            research_id=research_id,
            top_n=config.top_n_to_evolve,
            evolution_agent=evolution_agent
        )

        # Stage 5: Cluster and synthesize
        await emit_progress_task(
            research_id, iteration, "synthesis",
            "Clustering and synthesizing findings..."
        )

        synthesis_results = await cluster_and_synthesize_task(
            research_id=research_id,
            proximity_agent=proximity_agent,
            meta_review_agent=meta_review_agent
        )

        # Collect iteration metrics
        all_hypotheses = await context_memory.get_hypotheses(research_id)
        all_hypotheses.sort(key=lambda h: h.elo_rating, reverse=True)

        metrics = IterationMetrics(
            iteration=iteration,
            hypotheses_generated=len(hypotheses),
            reviews_completed=len(reviews),
            top_elo_score=all_hypotheses[0].elo_rating if all_hypotheses else 0,
            average_score=sum(h.elo_rating for h in all_hypotheses) / len(all_hypotheses) if all_hypotheses else 0,
            cluster_count=len(synthesis_results["clusters"]),
            timestamp=datetime.now()
        )
        iteration_metrics.append(metrics)

        # Stage 6: Check convergence
        await emit_progress_task(
            research_id, iteration, "convergence",
            "Checking convergence criteria..."
        )

        converged, reason = await check_convergence_task(
            research_id=research_id,
            config=config
        )

        if converged:
            await emit_progress_task(
                research_id, iteration, "complete",
                f"Research complete! Reason: {reason}"
            )
            break

        await emit_progress_task(
            research_id, iteration, "continuing",
            f"Continuing to next iteration. Reason: {reason}"
        )

    # Return final summary
    return {
        "research_id": research_id,
        "total_iterations": iteration,
        "total_hypotheses": len(all_hypotheses),
        "top_hypothesis": all_hypotheses[0].dict() if all_hypotheses else None,
        "convergence_reason": reason,
        "iteration_metrics": [m.__dict__ for m in iteration_metrics],
        "final_synthesis": synthesis_results["synthesis"]
    }
```

### Pause/Resume/Redirect Controls

**File:** `src/workflows/workflow_control.py`

```python
from prefect import get_run_logger
from prefect.context import FlowRunContext
from src.core.context_memory import ContextMemory


class WorkflowController:
    """Controls running workflow (pause/resume/redirect)."""

    def __init__(self, research_id: str):
        self.research_id = research_id
        self.context_memory = ContextMemory()

    async def pause(self) -> None:
        """Pause workflow after current iteration."""

        await self.context_memory.set_control_signal(
            research_id=self.research_id,
            signal="pause"
        )

    async def resume(self) -> None:
        """Resume paused workflow."""

        await self.context_memory.set_control_signal(
            research_id=self.research_id,
            signal="resume"
        )

    async def stop(self) -> None:
        """Stop workflow completely."""

        await self.context_memory.set_control_signal(
            research_id=self.research_id,
            signal="stop"
        )

    async def redirect(
        self,
        new_focus: str,
        exclude_topics: List[str] = None
    ) -> None:
        """Redirect research focus during loop."""

        # Update research goal
        research_goal = await self.context_memory.get_research_goal(
            self.research_id
        )

        # Modify constraints
        if exclude_topics:
            research_goal.constraints.extend([
                f"Exclude: {topic}" for topic in exclude_topics
            ])

        research_goal.description = f"{research_goal.description}. New focus: {new_focus}"

        # Save updated goal
        await self.context_memory.update_research_goal(research_goal)

        # Signal workflow to pick up changes
        await self.context_memory.set_control_signal(
            research_id=self.research_id,
            signal="redirect",
            data={"new_focus": new_focus, "exclude": exclude_topics}
        )


# Integration in flow
async def check_control_signals(research_id: str) -> str:
    """Check for control signals (pause/stop/redirect)."""

    context_memory = ContextMemory()
    signal = await context_memory.get_control_signal(research_id)

    if signal == "pause":
        logger = get_run_logger()
        logger.info("Pausing workflow...")
        # Prefect will handle pause state
        raise PAUSE("Workflow paused by user")

    elif signal == "stop":
        logger = get_run_logger()
        logger.info("Stopping workflow...")
        return "stopped"

    elif signal == "redirect":
        logger = get_run_logger()
        logger.info("Research redirected by user")
        # Flow will continue with updated goal
        return "redirected"

    return "continue"
```

**Usage:**
```python
# In flow, check control signals between stages
@flow
async def automated_research_loop(...):
    while True:
        # ... run iteration ...

        # Check for control signals
        control = await check_control_signals(research_id)

        if control == "stopped":
            break
        elif control == "redirected":
            # Reload research goal with new focus
            research_goal = await context_memory.get_research_goal(research_id)

        # Check convergence
        # ...
```

## CLI Integration

**File:** `src/cli.py`

Add automated loop commands:

```python
@cli.group()
def workflow():
    """Workflow orchestration commands."""
    pass


@workflow.command()
@click.argument("research_id")
@click.option("--target", default=100, help="Target hypothesis count")
@click.option("--max-iterations", default=10, help="Maximum iterations")
@click.option("--per-iteration", default=10, help="Hypotheses per iteration")
def start(research_id: str, target: int, max_iterations: int, per_iteration: int):
    """Start automated research loop."""

    from src.workflows.research_loop import automated_research_loop, ConvergenceConfig

    # Load research goal
    context_memory = ContextMemory()
    research_goal = asyncio.run(context_memory.get_research_goal(research_id))

    # Configure convergence
    config = ConvergenceConfig(
        target_hypotheses=target,
        max_iterations=max_iterations,
        hypotheses_per_iteration=per_iteration
    )

    # Run workflow
    click.echo(f"Starting automated research loop for {research_id}")
    click.echo(f"Target: {target} hypotheses, Max iterations: {max_iterations}")

    result = asyncio.run(
        automated_research_loop(
            research_goal=research_goal,
            config=config
        )
    )

    click.echo(f"\n✅ Research complete!")
    click.echo(f"Iterations: {result['total_iterations']}")
    click.echo(f"Hypotheses: {result['total_hypotheses']}")
    click.echo(f"Reason: {result['convergence_reason']}")


@workflow.command()
@click.argument("research_id")
def pause(research_id: str):
    """Pause running workflow."""

    controller = WorkflowController(research_id)
    asyncio.run(controller.pause())

    click.echo(f"Pausing workflow for {research_id}...")


@workflow.command()
@click.argument("research_id")
def resume(research_id: str):
    """Resume paused workflow."""

    controller = WorkflowController(research_id)
    asyncio.run(controller.resume())

    click.echo(f"Resuming workflow for {research_id}...")


@workflow.command()
@click.argument("research_id")
def stop(research_id: str):
    """Stop running workflow."""

    controller = WorkflowController(research_id)
    asyncio.run(controller.stop())

    click.echo(f"Stopping workflow for {research_id}...")


@workflow.command()
@click.argument("research_id")
@click.option("--focus", required=True, help="New research focus")
@click.option("--exclude", multiple=True, help="Topics to exclude")
def redirect(research_id: str, focus: str, exclude: tuple):
    """Redirect research focus during workflow."""

    controller = WorkflowController(research_id)
    asyncio.run(controller.redirect(
        new_focus=focus,
        exclude_topics=list(exclude)
    ))

    click.echo(f"Redirecting {research_id} to: {focus}")
    if exclude:
        click.echo(f"Excluding: {', '.join(exclude)}")
```

**Usage:**
```bash
# Start automated loop
aicoscientist workflow start res_abc123 --target 100 --max-iterations 10

# Monitor progress (in chat interface or status command)
aicoscientist research status res_abc123 --watch

# Pause during execution
aicoscientist workflow pause res_abc123

# Resume
aicoscientist workflow resume res_abc123

# Redirect focus
aicoscientist workflow redirect res_abc123 \
    --focus "HDAC inhibitors" \
    --exclude "gene therapy" \
    --exclude "viral vectors"

# Stop completely
aicoscientist workflow stop res_abc123
```

## Progress Streaming

**Integration with Chat Interface:**

The workflow emits progress events that are streamed to the chat interface via `AgentActivityStream`:

```python
# Workflow emits events
await context_memory.emit_progress_event(
    research_id=research_id,
    event_type="progress",
    data={
        "iteration": 3,
        "stage": "generation",
        "message": "Generating 10 hypotheses...",
        "progress": 0.3  # 30% complete
    }
)

# Chat interface receives via stream
class AgentActivityStream:
    async def _poll_activity(self):
        while self.running:
            # Get progress events
            events = await self.context_memory.get_progress_events(
                research_id=self.research_id,
                since=self.last_check
            )

            # Send to UI callback
            for event in events:
                self.callback({
                    "agent": "WorkflowOrchestrator",
                    "message": event["message"],
                    "timestamp": event["timestamp"],
                    "level": "info"
                })
```

**User sees in chat:**
```
> Start automated research on liver fibrosis

I've started automated research res_abc123!
Running continuous workflow...

[Agent Activity Panel]
▼ WorkflowOrchestrator
  [10:23:45] Starting iteration 1
  [10:23:46] Generating 10 hypotheses...
  [10:24:15] Reviewing 10 hypotheses...
  [10:25:30] Running tournament ranking...
  [10:25:45] Evolving top 5 hypotheses...
  [10:26:00] Clustering and synthesizing...
  [10:26:10] Checking convergence... Not yet.
  [10:26:11] Starting iteration 2
  [10:26:12] Generating 10 hypotheses...
  ...
```

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_convergence.py`

```python
import pytest
from src.workflows.convergence import (
    check_hypothesis_count,
    check_elo_stability,
    check_for_stagnation,
    check_convergence
)


def test_hypothesis_count_check():
    """Test hypothesis count criterion."""
    # Mock context memory with 50 hypotheses
    assert check_hypothesis_count("res_123", target=100) == False
    # Mock with 120 hypotheses
    assert check_hypothesis_count("res_123", target=100) == True


def test_elo_stability():
    """Test Elo stability detection."""
    # Mock history with stable Elo ratings
    # Should return True when Elo changes < 50 over 3 iterations
    assert check_elo_stability("res_123", window_size=3, max_delta=50.0) == True

    # Mock history with unstable Elo ratings
    # Should return False when Elo changes > 50
    assert check_elo_stability("res_456", window_size=3, max_delta=50.0) == False


def test_stagnation_detection():
    """Test stagnation detection."""
    # Mock history with <5% improvement
    assert check_for_stagnation("res_123", window_size=5, min_improvement=0.05) == True

    # Mock history with >5% improvement
    assert check_for_stagnation("res_456", window_size=5, min_improvement=0.05) == False
```

### Integration Tests

**File:** `tests/integration/test_automated_workflow.py`

```python
import pytest
from src.workflows.research_loop import automated_research_loop, ConvergenceConfig


@pytest.mark.asyncio
async def test_workflow_single_iteration():
    """Test workflow completes one iteration."""

    research_goal = ResearchGoal(
        description="Test research",
        domain="test"
    )

    config = ConvergenceConfig(
        target_hypotheses=10,
        max_iterations=1,  # Force stop after 1
        hypotheses_per_iteration=10
    )

    result = await automated_research_loop(
        research_goal=research_goal,
        config=config
    )

    assert result["total_iterations"] == 1
    assert result["total_hypotheses"] >= 10
    assert "convergence_reason" in result


@pytest.mark.asyncio
async def test_workflow_convergence():
    """Test workflow converges properly."""

    research_goal = ResearchGoal(
        description="Aging research",
        domain="biology"
    )

    config = ConvergenceConfig(
        target_hypotheses=30,
        max_iterations=5,
        hypotheses_per_iteration=10,
        elo_stability_window=2
    )

    result = await automated_research_loop(
        research_goal=research_goal,
        config=config
    )

    # Should converge before max iterations
    assert result["total_iterations"] <= 5
    assert result["total_hypotheses"] >= 30


@pytest.mark.asyncio
async def test_workflow_pause_resume():
    """Test pausing and resuming workflow."""

    research_id = "res_pause_test"
    controller = WorkflowController(research_id)

    # Start workflow in background
    # (Would need async task spawning)

    # Pause after iteration 2
    await asyncio.sleep(10)  # Let it run
    await controller.pause()

    # Verify paused
    # ...

    # Resume
    await controller.resume()

    # Verify continues
    # ...
```

## Implementation Phases

### Phase 1: Core Workflow (2 weeks)

Tasks:
1. Install and configure Prefect
2. Implement convergence detection functions
3. Create automated_research_loop flow
4. Implement iteration tasks (generate, review, rank, evolve, synthesize)
5. Add convergence checking between iterations
6. Write unit tests for convergence logic
7. Write integration tests for workflow

### Phase 2: Controls (1 week)

Tasks:
1. Implement WorkflowController
2. Add control signal checking in flow
3. Implement pause/resume/stop/redirect
4. Add CLI commands for workflow control
5. Test control scenarios

### Phase 3: Progress Streaming (1 week)

Tasks:
1. Implement progress event emission
2. Integrate with AgentActivityStream
3. Add progress display in chat interface
4. Test real-time updates
5. Add progress metrics tracking

## Success Criteria

1. **Automation:** Workflow runs complete cycles without manual intervention
2. **Convergence:** Detects convergence reliably (95% accuracy)
3. **Controls:** Pause/resume/redirect work correctly
4. **Streaming:** Progress updates appear in real-time (<1s latency)
5. **Efficiency:** Completes 100 hypotheses in <2 hours (with real LLMs)
6. **Robustness:** Handles errors gracefully, retries failed tasks
7. **Tested:** >80% test coverage for workflow components

## Open Questions

1. Should we support multiple concurrent research workflows per user?
2. How to handle workflow crashes (automatic recovery)?
3. Should convergence config be tunable per research domain?
4. How to estimate time-to-completion for user feedback?
5. Should we implement workflow scheduling (run overnight)?

## References

- Prefect Documentation: https://docs.prefect.io/
- Research findings: `specs-source/references/RESEARCH_SUMMARY.md` (Section 3)
- Research workflow spec: `specs/003-research-workflow.md`
