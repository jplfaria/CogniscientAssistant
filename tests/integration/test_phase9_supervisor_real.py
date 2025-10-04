"""Integration tests for Phase 9: Supervisor Agent with real LLM interactions."""

import asyncio
import os
from typing import Dict, Any

import pytest

from src.agents.supervisor import SupervisorAgent
from src.core.models import Task, TaskType, TaskState
from src.core.task_queue import TaskQueue, QueueConfig
from src.core.context_memory import ContextMemory
from src.llm.argo_provider import ArgoLLMProvider
from src.llm.baml_wrapper import BAMLWrapper


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_research_goal_decomposition():
    """Test that Supervisor can decompose research goals into structured components using o3.

    Verifies:
    - ParseResearchGoal decomposes goal correctly
    - Identifies primary and sub-objectives
    - Extracts key scientific terms
    - Suggests relevant hypothesis categories
    """
    # Use real Argo provider
    argo_provider = ArgoLLMProvider()
    baml_wrapper = BAMLWrapper(argo_provider)

    # Test research goal
    research_goal = "Why does ice float on water?"

    # Parse research goal using BAML
    parsed_goal = await baml_wrapper.parse_research_goal(
        natural_language_goal=research_goal,
        domain_context="physics and chemistry"
    )

    print(f"\n=== o3 Research Goal Decomposition ===")
    print(f"Original goal: {research_goal}")
    print(f"\nPrimary objective: {parsed_goal.primary_objective}")
    print(f"Sub-objectives: {parsed_goal.sub_objectives}")
    print(f"Key terms: {parsed_goal.key_terms}")
    print(f"Suggested categories: {parsed_goal.suggested_categories}")
    print(f"Success criteria: {parsed_goal.success_criteria}")

    # Verify decomposition quality
    assert parsed_goal.primary_objective is not None
    assert len(parsed_goal.primary_objective) > 10, "Should have substantive primary objective"

    # Should identify sub-objectives
    assert len(parsed_goal.sub_objectives) >= 2, "Should break down into multiple sub-objectives"

    # Should identify key scientific concepts
    key_concepts = ['density', 'molecule', 'hydrogen', 'crystal', 'structure', 'temperature']
    parsed_terms_lower = [term.lower() for term in parsed_goal.key_terms]
    found_concepts = [c for c in key_concepts if any(c in term for term in parsed_terms_lower)]
    assert len(found_concepts) >= 2, f"Should identify key concepts, found: {found_concepts}"

    # Should suggest relevant categories
    assert len(parsed_goal.suggested_categories) >= 1, "Should suggest hypothesis categories"

    # Should define success criteria
    assert len(parsed_goal.success_criteria) >= 1, "Should define success criteria"


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_supervisor_task_creation():
    """Test that Supervisor creates tasks correctly with proper parameters.

    Verifies:
    - create_task() creates Task with correct fields
    - Tasks are enqueued in TaskQueue
    - Agent type mapping works correctly
    - Priority and parameters are preserved
    """
    # Initialize components
    task_queue = TaskQueue(QueueConfig(max_queue_size=10000))
    context_memory = ContextMemory()
    argo_provider = ArgoLLMProvider()

    # Create supervisor
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=argo_provider
    )

    # Create tasks for different agent types
    generation_task = await supervisor.create_task(
        agent_type='generation',
        priority=3,
        parameters={
            'research_goal': 'Investigate quantum effects in photosynthesis',
            'category': 'mechanistic'
        }
    )

    reflection_task = await supervisor.create_task(
        agent_type='reflection',
        priority=2,
        parameters={
            'hypothesis_id': 'hyp_12345',
            'review_type': 'initial'
        }
    )

    ranking_task = await supervisor.create_task(
        agent_type='ranking',
        priority=2,
        parameters={
            'hypothesis_ids': ['hyp_123', 'hyp_456']
        }
    )

    print(f"\n=== Supervisor Task Creation ===")
    print(f"Generation task: {generation_task.task_type}, priority={generation_task.priority}")
    print(f"Reflection task: {reflection_task.task_type}, priority={reflection_task.priority}")
    print(f"Ranking task: {ranking_task.task_type}, priority={ranking_task.priority}")

    # Verify task creation
    assert generation_task.task_type == TaskType.GENERATE_HYPOTHESIS
    assert reflection_task.task_type == TaskType.REFLECT_ON_HYPOTHESIS
    assert ranking_task.task_type == TaskType.RANK_HYPOTHESES

    # Verify tasks are in queue
    queue_size = task_queue.size()
    assert queue_size >= 3, "Tasks should be enqueued"

    # Verify priorities preserved
    assert generation_task.priority == 3
    assert reflection_task.priority == 2

    # Verify parameters preserved
    assert generation_task.payload['research_goal'] == 'Investigate quantum effects in photosynthesis'
    assert reflection_task.payload['hypothesis_id'] == 'hyp_12345'


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_supervisor_agent_selection():
    """Test that Supervisor selects agents intelligently with weighted sampling.

    Verifies:
    - select_next_agent() uses weighted selection
    - Agent weights influence selection distribution
    - Custom weights work correctly
    """
    # Initialize components
    task_queue = TaskQueue(QueueConfig(max_queue_size=10000))
    context_memory = ContextMemory()
    argo_provider = ArgoLLMProvider()

    # Create supervisor with custom weights favoring generation
    custom_weights = {
        'generation': 0.5,  # 50% weight
        'reflection': 0.2,
        'ranking': 0.1,
        'evolution': 0.1,
        'proximity': 0.05,
        'meta_review': 0.05
    }

    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=argo_provider,
        agent_weights=custom_weights
    )

    # Sample agent selection multiple times
    selections = []
    for _ in range(30):
        agent = await supervisor.select_next_agent()
        selections.append(agent)

    print(f"\n=== Agent Selection Distribution (30 samples) ===")
    from collections import Counter
    distribution = Counter(selections)
    for agent, count in distribution.most_common():
        percentage = (count / 30) * 100
        print(f"{agent}: {count} ({percentage:.1f}%)")

    # Verify distribution reflects weights
    # Generation should be most selected
    assert 'generation' in selections, "Should select generation agent"
    gen_count = selections.count('generation')
    assert gen_count >= 8, f"Generation should be selected frequently (got {gen_count}/30)"

    # Should use multiple agent types
    unique_agents = set(selections)
    assert len(unique_agents) >= 3, f"Should use multiple agent types, used: {unique_agents}"


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_supervisor_task_distribution():
    """Test that Supervisor distributes tasks in batches.

    Verifies:
    - distribute_tasks() creates multiple tasks
    - Tasks have varied agent types
    - System metrics are calculated correctly
    """
    # Initialize components
    task_queue = TaskQueue(QueueConfig(max_queue_size=10000))
    context_memory = ContextMemory()
    argo_provider = ArgoLLMProvider()

    # Create supervisor
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=argo_provider
    )

    # Distribute a batch of tasks
    batch_size = 5
    tasks = await supervisor.distribute_tasks(batch_size=batch_size)

    print(f"\n=== Task Distribution (batch_size={batch_size}) ===")
    for i, task in enumerate(tasks):
        print(f"Task {i+1}: {task.task_type}, priority={task.priority}")

    # Verify batch creation
    assert len(tasks) == batch_size, f"Should create {batch_size} tasks"

    # Verify tasks are enqueued
    queue_size = task_queue.size()
    assert queue_size >= batch_size

    # Calculate system metrics
    metrics = await supervisor.calculate_system_metrics()

    print(f"\n=== System Metrics ===")
    print(f"Queue depth: {metrics['queue_depth']}")
    print(f"Resource utilization: {metrics['resource_utilization']:.2%}")
    print(f"Agent effectiveness: {metrics['agent_effectiveness']}")

    # Verify metrics structure
    assert 'queue_depth' in metrics
    assert 'resource_utilization' in metrics
    assert 'agent_effectiveness' in metrics
    assert metrics['queue_depth'] >= batch_size


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_supervisor_resource_allocation():
    """Test that Supervisor allocates resources appropriately for tasks.

    Verifies:
    - allocate_resources() creates resource allocation
    - Resources scale with task priority
    - Resource tracking works
    """
    # Initialize components
    task_queue = TaskQueue(QueueConfig(max_queue_size=10000))
    context_memory = ContextMemory()
    argo_provider = ArgoLLMProvider()

    # Create supervisor with resource limits
    resource_config = {
        'max_workers': 4,
        'memory_budget_mb': 2048,
        'compute_budget': 500.0,
        'time_limit_hours': 12
    }

    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=argo_provider,
        resource_config=resource_config
    )

    # Create tasks with different priorities
    high_priority_task = await supervisor.create_task(
        agent_type='generation',
        priority=3,
        parameters={'complexity': 'high'}
    )

    low_priority_task = await supervisor.create_task(
        agent_type='proximity',
        priority=1,
        parameters={'complexity': 'low'}
    )

    # Allocate resources
    high_allocation = await supervisor.allocate_resources(
        task_id=str(high_priority_task.id),
        priority=3
    )

    low_allocation = await supervisor.allocate_resources(
        task_id=str(low_priority_task.id),
        priority=1
    )

    print(f"\n=== Resource Allocation ===")
    print(f"High priority: compute={high_allocation.compute_budget}, "
          f"memory={high_allocation.memory_mb}MB, timeout={high_allocation.timeout_seconds}s")
    print(f"Low priority: compute={low_allocation.compute_budget}, "
          f"memory={low_allocation.memory_mb}MB, timeout={low_allocation.timeout_seconds}s")

    # Verify resource scaling
    assert high_allocation.compute_budget >= low_allocation.compute_budget, \
        "High priority should get more compute"
    assert high_allocation.memory_mb >= low_allocation.memory_mb, \
        "High priority should get more memory"
    assert high_allocation.timeout_seconds >= low_allocation.timeout_seconds, \
        "High priority should get more time"

    # Verify allocation tracking
    assert str(high_priority_task.id) in supervisor.active_allocations
    assert str(low_priority_task.id) in supervisor.active_allocations


if __name__ == "__main__":
    # Run with: pytest tests/integration/test_phase9_supervisor_real.py -v --real-llm
    pytest.main([__file__, "-v", "--real-llm"])
