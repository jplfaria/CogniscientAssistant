"""Parallel testing framework for BAML functions.

This module provides utilities for testing concurrent execution of BAML functions,
including:
- Parallel execution of multiple BAML calls
- Performance measurement and comparison
- Resource contention detection
- Error isolation verification
"""

import asyncio
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Coroutine, Dict, List, Optional, TypeVar
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

T = TypeVar('T')


@dataclass
class ParallelExecutionResult:
    """Result of parallel execution test."""
    total_duration: float
    individual_durations: List[float]
    successes: int
    failures: int
    errors: List[Exception]
    results: List[Any]
    average_duration: float = 0.0
    max_duration: float = 0.0
    min_duration: float = 0.0

    def __post_init__(self):
        """Calculate aggregate statistics."""
        if self.individual_durations:
            self.average_duration = sum(self.individual_durations) / len(self.individual_durations)
            self.max_duration = max(self.individual_durations)
            self.min_duration = min(self.individual_durations)


@dataclass
class ParallelTestCase:
    """Definition of a parallel test case."""
    name: str
    function: Callable[[], Coroutine[Any, Any, T]]
    expected_duration_range: Optional[tuple[float, float]] = None
    should_succeed: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)


class ParallelTestRunner:
    """Runner for parallel BAML function tests."""

    def __init__(self, max_concurrency: Optional[int] = None):
        """Initialize the parallel test runner.

        Args:
            max_concurrency: Maximum number of concurrent operations (None = unlimited)
        """
        self.max_concurrency = max_concurrency
        self._semaphore = asyncio.Semaphore(max_concurrency) if max_concurrency else None

    async def run_parallel(
        self,
        test_cases: List[ParallelTestCase],
        timeout: Optional[float] = None,
    ) -> ParallelExecutionResult:
        """Run multiple test cases in parallel.

        Args:
            test_cases: List of test cases to execute
            timeout: Optional timeout for the entire batch

        Returns:
            ParallelExecutionResult with timing and error information
        """
        start_time = time.time()

        # Create tasks with timing wrappers
        tasks = []
        for case in test_cases:
            if self._semaphore:
                task = self._run_with_semaphore(case)
            else:
                task = self._run_timed(case)
            tasks.append(task)

        # Execute all tasks concurrently
        try:
            if timeout:
                results = await asyncio.wait_for(
                    asyncio.gather(*tasks, return_exceptions=True),
                    timeout=timeout
                )
            else:
                results = await asyncio.gather(*tasks, return_exceptions=True)
        except asyncio.TimeoutError:
            logger.error(f"Parallel execution timed out after {timeout}s")
            raise

        total_duration = time.time() - start_time

        # Process results
        successes = 0
        failures = 0
        errors = []
        valid_results = []
        durations = []

        for i, result in enumerate(results):
            if isinstance(result, Exception):
                failures += 1
                errors.append(result)
                logger.warning(f"Test case {test_cases[i].name} failed: {result}")
            elif isinstance(result, tuple) and len(result) == 2:
                # (duration, actual_result) tuple
                duration, actual_result = result
                durations.append(duration)
                valid_results.append(actual_result)

                # Check if result matches expectation
                if test_cases[i].should_succeed:
                    successes += 1
                else:
                    failures += 1
                    errors.append(Exception(f"Expected failure but succeeded: {test_cases[i].name}"))
            else:
                # Unexpected result format
                failures += 1
                errors.append(Exception(f"Unexpected result format: {type(result)}"))

        return ParallelExecutionResult(
            total_duration=total_duration,
            individual_durations=durations,
            successes=successes,
            failures=failures,
            errors=errors,
            results=valid_results,
        )

    async def _run_with_semaphore(self, test_case: ParallelTestCase) -> tuple[float, Any]:
        """Run a test case with semaphore limiting concurrency.

        Args:
            test_case: Test case to execute

        Returns:
            Tuple of (duration, result)
        """
        async with self._semaphore:
            return await self._run_timed(test_case)

    async def _run_timed(self, test_case: ParallelTestCase) -> tuple[float, Any]:
        """Run a test case with timing.

        Args:
            test_case: Test case to execute

        Returns:
            Tuple of (duration, result)
        """
        start_time = time.time()
        try:
            result = await test_case.function()
            duration = time.time() - start_time

            # Validate duration if expected range provided
            if test_case.expected_duration_range:
                min_dur, max_dur = test_case.expected_duration_range
                if not (min_dur <= duration <= max_dur):
                    logger.warning(
                        f"Test case {test_case.name} duration {duration:.2f}s "
                        f"outside expected range [{min_dur}, {max_dur}]"
                    )

            return (duration, result)
        except Exception as e:
            duration = time.time() - start_time
            logger.error(f"Test case {test_case.name} failed after {duration:.2f}s: {e}")
            raise

    async def run_sequential(
        self,
        test_cases: List[ParallelTestCase],
    ) -> ParallelExecutionResult:
        """Run test cases sequentially for comparison.

        Args:
            test_cases: List of test cases to execute

        Returns:
            ParallelExecutionResult for sequential execution
        """
        start_time = time.time()

        successes = 0
        failures = 0
        errors = []
        results = []
        durations = []

        for case in test_cases:
            try:
                duration, result = await self._run_timed(case)
                durations.append(duration)
                results.append(result)
                successes += 1
            except Exception as e:
                failures += 1
                errors.append(e)

        total_duration = time.time() - start_time

        return ParallelExecutionResult(
            total_duration=total_duration,
            individual_durations=durations,
            successes=successes,
            failures=failures,
            errors=errors,
            results=results,
        )

    def compare_parallel_vs_sequential(
        self,
        parallel_result: ParallelExecutionResult,
        sequential_result: ParallelExecutionResult,
    ) -> Dict[str, Any]:
        """Compare parallel and sequential execution results.

        Args:
            parallel_result: Result from parallel execution
            sequential_result: Result from sequential execution

        Returns:
            Dictionary with comparison metrics
        """
        speedup = sequential_result.total_duration / parallel_result.total_duration
        efficiency = speedup / len(parallel_result.results) if parallel_result.results else 0

        return {
            "parallel_duration": parallel_result.total_duration,
            "sequential_duration": sequential_result.total_duration,
            "speedup": speedup,
            "efficiency": efficiency,
            "parallel_avg_duration": parallel_result.average_duration,
            "sequential_avg_duration": sequential_result.average_duration,
            "overhead": parallel_result.total_duration - parallel_result.max_duration,
        }


class BAMLParallelTestHelper:
    """Helper for creating parallel BAML function tests."""

    @staticmethod
    def create_hypothesis_generation_cases(
        wrapper,
        count: int,
        goals: Optional[List[str]] = None,
    ) -> List[ParallelTestCase]:
        """Create parallel hypothesis generation test cases.

        Args:
            wrapper: BAMLWrapper instance
            count: Number of test cases to create
            goals: Optional list of research goals (cycled if fewer than count)

        Returns:
            List of ParallelTestCase instances
        """
        default_goals = [
            "Find novel treatments for acute myeloid leukemia",
            "Discover new mechanisms of antibiotic resistance",
            "Identify therapeutic targets for liver fibrosis",
            "Investigate causes of Alzheimer's disease",
            "Develop treatments for Type 2 diabetes",
        ]

        goals_to_use = goals or default_goals
        test_cases = []

        for i in range(count):
            goal = goals_to_use[i % len(goals_to_use)]

            async def generate_hypothesis(g=goal, idx=i):
                return await wrapper.generate_hypothesis(
                    goal=g,
                    constraints=[],
                    existing_hypotheses=[],
                    generation_method="literature_based",
                )

            test_cases.append(ParallelTestCase(
                name=f"generate_hypothesis_{i}",
                function=generate_hypothesis,
                metadata={"goal": goal, "index": i},
            ))

        return test_cases

    @staticmethod
    def create_mixed_function_cases(
        wrapper,
        count: int,
    ) -> List[ParallelTestCase]:
        """Create test cases with mixed BAML functions.

        Args:
            wrapper: BAMLWrapper instance
            count: Number of test cases to create

        Returns:
            List of ParallelTestCase instances
        """
        from baml_client.baml_client.types import ExperimentalProtocol, Hypothesis

        # Create a sample hypothesis for review/comparison tests
        sample_protocol = ExperimentalProtocol(
            objective="Test objective",
            methodology="Test methodology",
            required_resources=["Resource 1"],
            timeline="6 months",
            success_metrics=["Metric 1"],
            potential_challenges=["Challenge 1"],
            safety_considerations=["Safety 1"]
        )

        sample_hypothesis = Hypothesis(
            id=f"test_{int(time.time())}",
            summary="Test hypothesis for parallel testing",
            category="therapeutic",
            full_description="Detailed test description",
            novelty_claim="Novel test claim",
            assumptions=["Assumption 1"],
            reasoning="Test reasoning",
            experimental_protocol=sample_protocol,
            supporting_evidence=[],
            confidence_score=0.8,
            generation_method="test",
            created_at=datetime.now().isoformat(),
        )

        test_cases = []
        function_types = ["generate", "review", "safety", "parse_goal"]

        for i in range(count):
            func_type = function_types[i % len(function_types)]

            if func_type == "generate":
                async def func():
                    return await wrapper.generate_hypothesis(
                        goal="Test research goal",
                        constraints=[],
                        existing_hypotheses=[],
                        generation_method="literature_based",
                    )
                name = f"generate_{i}"

            elif func_type == "review":
                from baml_client.baml_client.types import ReviewType
                async def func(hyp=sample_hypothesis):
                    return await wrapper.generate_review(
                        hypothesis=hyp,
                        review_type=ReviewType.Initial,
                        evaluation_criteria=["correctness", "novelty"],
                        literature_enabled=False,
                    )
                name = f"review_{i}"

            elif func_type == "safety":
                async def func():
                    return await wrapper.perform_safety_check(
                        target_type="hypothesis",
                        target_content="Test hypothesis content",
                        trust_level="medium",
                        safety_criteria=["ethical_concerns", "potential_harm"],
                    )
                name = f"safety_{i}"

            else:  # parse_goal
                async def func():
                    return await wrapper.parse_research_goal(
                        natural_language_goal="Find new treatments for disease X",
                        domain_context="medicine",
                    )
                name = f"parse_{i}"

            test_cases.append(ParallelTestCase(
                name=name,
                function=func,
                metadata={"function_type": func_type, "index": i},
            ))

        return test_cases