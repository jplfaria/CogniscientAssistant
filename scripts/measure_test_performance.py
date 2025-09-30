#!/usr/bin/env python3
"""Performance measurement script for parallel vs sequential test execution.

This script measures and compares test execution times for different pytest configurations:
- Sequential execution (baseline)
- Parallel execution with various worker counts
- Different distribution strategies

Usage:
    python scripts/measure_test_performance.py
    python scripts/measure_test_performance.py --test-pattern "tests/unit/test_baml*.py"
    python scripts/measure_test_performance.py --workers 2,4,8 --runs 3
"""

import argparse
import json
import subprocess
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List


@dataclass
class TestRunMetrics:
    """Metrics for a single test run."""

    configuration: str
    workers: int
    total_tests: int
    passed: int
    failed: int
    skipped: int
    duration_seconds: float
    tests_per_second: float
    speedup_factor: float


@dataclass
class PerformanceReport:
    """Complete performance report for all test runs."""

    test_pattern: str
    timestamp: str
    runs: List[TestRunMetrics]
    best_configuration: str
    max_speedup: float


def run_pytest(test_pattern: str, workers: int = 0) -> TestRunMetrics:
    """Run pytest with specified configuration and collect metrics.

    Args:
        test_pattern: Pytest pattern for test selection
        workers: Number of workers (0 = sequential)

    Returns:
        TestRunMetrics with timing and result data
    """
    config_name = "sequential" if workers == 0 else f"parallel-{workers}w"
    cmd = ["pytest", test_pattern, "-v", "--tb=no", "-q"]

    if workers > 0:
        cmd.extend(["-n", str(workers)])

    print(f"\n{'=' * 60}")
    print(f"Running: {config_name}")
    print(f"Command: {' '.join(cmd)}")
    print(f"{'=' * 60}")

    start_time = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True)
    duration = time.time() - start_time

    # Parse pytest output
    output = result.stdout
    total_tests = passed = failed = skipped = 0

    # Look for pytest summary line like: "46 failed, 65 passed, 6 skipped in 35.75s"
    for line in output.split("\n"):
        if "passed" in line or "failed" in line:
            parts = line.split()
            for i, part in enumerate(parts):
                if "failed" in part and i > 0:
                    try:
                        failed = int(parts[i - 1])
                    except (ValueError, IndexError):
                        pass
                if "passed" in part and i > 0:
                    try:
                        passed = int(parts[i - 1])
                    except (ValueError, IndexError):
                        pass
                if "skipped" in part and i > 0:
                    try:
                        skipped = int(parts[i - 1])
                    except (ValueError, IndexError):
                        pass

    total_tests = passed + failed + skipped
    tests_per_second = total_tests / duration if duration > 0 else 0

    print(f"Duration: {duration:.2f}s")
    print(f"Tests: {total_tests} ({passed} passed, {failed} failed, {skipped} skipped)")
    print(f"Rate: {tests_per_second:.2f} tests/sec")

    return TestRunMetrics(
        configuration=config_name,
        workers=workers,
        total_tests=total_tests,
        passed=passed,
        failed=failed,
        skipped=skipped,
        duration_seconds=duration,
        tests_per_second=tests_per_second,
        speedup_factor=1.0,  # Will be calculated later
    )


def calculate_speedups(runs: List[TestRunMetrics]) -> List[TestRunMetrics]:
    """Calculate speedup factors relative to sequential baseline.

    Args:
        runs: List of test run metrics

    Returns:
        Updated list with speedup factors calculated
    """
    sequential = next((r for r in runs if r.workers == 0), None)
    if not sequential:
        return runs

    baseline_duration = sequential.duration_seconds

    for run in runs:
        if baseline_duration > 0:
            run.speedup_factor = baseline_duration / run.duration_seconds

    return runs


def generate_report(
    test_pattern: str, runs: List[TestRunMetrics], output_file: Path
) -> PerformanceReport:
    """Generate and save performance report.

    Args:
        test_pattern: Pattern used for test selection
        runs: List of test run metrics
        output_file: Path to save JSON report

    Returns:
        Complete performance report
    """
    runs = calculate_speedups(runs)

    # Find best configuration (highest speedup)
    best_run = max(runs, key=lambda r: r.speedup_factor)

    report = PerformanceReport(
        test_pattern=test_pattern,
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
        runs=runs,
        best_configuration=best_run.configuration,
        max_speedup=best_run.speedup_factor,
    )

    # Save to JSON
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, "w") as f:
        json.dump(asdict(report), f, indent=2)

    return report


def print_summary(report: PerformanceReport) -> None:
    """Print human-readable summary of performance report.

    Args:
        report: Performance report to summarize
    """
    print("\n" + "=" * 80)
    print("PERFORMANCE SUMMARY")
    print("=" * 80)
    print(f"Test Pattern: {report.test_pattern}")
    print(f"Timestamp: {report.timestamp}")
    print()

    # Table header
    print(f"{'Configuration':<20} {'Duration':<12} {'Tests/sec':<12} {'Speedup':<10}")
    print("-" * 80)

    # Table rows
    for run in report.runs:
        print(
            f"{run.configuration:<20} "
            f"{run.duration_seconds:>8.2f}s    "
            f"{run.tests_per_second:>8.2f}     "
            f"{run.speedup_factor:>6.2f}x"
        )

    print()
    print(f"Best Configuration: {report.best_configuration}")
    print(f"Maximum Speedup: {report.max_speedup:.2f}x")
    print("=" * 80)


def main() -> None:
    """Main entry point for performance measurement script."""
    parser = argparse.ArgumentParser(
        description="Measure and compare pytest execution performance"
    )
    parser.add_argument(
        "--test-pattern",
        default="tests/unit/test_baml*.py",
        help="Pytest test pattern (default: tests/unit/test_baml*.py)",
    )
    parser.add_argument(
        "--workers",
        default="0,2,4,8",
        help="Comma-separated list of worker counts (0=sequential, default: 0,2,4,8)",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=1,
        help="Number of times to run each configuration (default: 1)",
    )
    parser.add_argument(
        "--output",
        default=".pytest_performance_metrics.json",
        help="Output file for JSON metrics (default: .pytest_performance_metrics.json)",
    )

    args = parser.parse_args()

    # Parse worker counts
    worker_counts = [int(w.strip()) for w in args.workers.split(",")]

    print(f"Starting performance measurement:")
    print(f"  Test pattern: {args.test_pattern}")
    print(f"  Worker counts: {worker_counts}")
    print(f"  Runs per config: {args.runs}")

    all_runs: List[TestRunMetrics] = []

    # Run each configuration
    for workers in worker_counts:
        for run_num in range(args.runs):
            if args.runs > 1:
                print(f"\n[Run {run_num + 1}/{args.runs}]")

            metrics = run_pytest(args.test_pattern, workers)
            all_runs.append(metrics)

    # Generate and save report
    output_path = Path(args.output)
    report = generate_report(args.test_pattern, all_runs, output_path)

    # Print summary
    print_summary(report)

    print(f"\nDetailed metrics saved to: {output_path}")


if __name__ == "__main__":
    main()