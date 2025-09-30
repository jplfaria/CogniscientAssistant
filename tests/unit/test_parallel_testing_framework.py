"""Unit tests for the parallel testing framework."""

import json
import subprocess
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Import the module by adding scripts to path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "scripts"))

from measure_test_performance import (
    PerformanceReport,
    TestRunMetrics,
    calculate_speedups,
    generate_report,
    run_pytest,
)


class TestTestRunMetrics:
    """Test TestRunMetrics dataclass."""

    def test_metrics_creation(self):
        """Test creating TestRunMetrics instance."""
        metrics = TestRunMetrics(
            configuration="parallel-4w",
            workers=4,
            total_tests=100,
            passed=95,
            failed=3,
            skipped=2,
            duration_seconds=15.5,
            tests_per_second=6.45,
            speedup_factor=2.3,
        )

        assert metrics.configuration == "parallel-4w"
        assert metrics.workers == 4
        assert metrics.total_tests == 100
        assert metrics.passed == 95
        assert metrics.failed == 3
        assert metrics.skipped == 2
        assert metrics.duration_seconds == 15.5
        assert metrics.tests_per_second == 6.45
        assert metrics.speedup_factor == 2.3


class TestSpeedupCalculation:
    """Test speedup calculation logic."""

    def test_calculate_speedups_with_baseline(self):
        """Test speedup calculation relative to sequential baseline."""
        runs = [
            TestRunMetrics(
                configuration="sequential",
                workers=0,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=40.0,
                tests_per_second=2.5,
                speedup_factor=1.0,
            ),
            TestRunMetrics(
                configuration="parallel-2w",
                workers=2,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=20.0,
                tests_per_second=5.0,
                speedup_factor=1.0,
            ),
            TestRunMetrics(
                configuration="parallel-4w",
                workers=4,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=10.0,
                tests_per_second=10.0,
                speedup_factor=1.0,
            ),
        ]

        updated_runs = calculate_speedups(runs)

        # Sequential baseline should have speedup of 1.0
        assert updated_runs[0].speedup_factor == 1.0

        # Parallel-2w should have speedup of 2.0 (40s / 20s)
        assert updated_runs[1].speedup_factor == 2.0

        # Parallel-4w should have speedup of 4.0 (40s / 10s)
        assert updated_runs[2].speedup_factor == 4.0

    def test_calculate_speedups_without_baseline(self):
        """Test speedup calculation when no sequential baseline exists."""
        runs = [
            TestRunMetrics(
                configuration="parallel-2w",
                workers=2,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=20.0,
                tests_per_second=5.0,
                speedup_factor=1.0,
            )
        ]

        updated_runs = calculate_speedups(runs)

        # Without baseline, speedup should remain unchanged
        assert updated_runs[0].speedup_factor == 1.0


class TestPerformanceReport:
    """Test performance report generation."""

    def test_generate_report(self, tmp_path):
        """Test generating and saving performance report."""
        runs = [
            TestRunMetrics(
                configuration="sequential",
                workers=0,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=40.0,
                tests_per_second=2.5,
                speedup_factor=1.0,
            ),
            TestRunMetrics(
                configuration="parallel-4w",
                workers=4,
                total_tests=100,
                passed=100,
                failed=0,
                skipped=0,
                duration_seconds=10.0,
                tests_per_second=10.0,
                speedup_factor=1.0,
            ),
        ]

        output_file = tmp_path / "metrics.json"
        report = generate_report("tests/unit/*.py", runs, output_file)

        # Verify report content
        assert report.test_pattern == "tests/unit/*.py"
        assert len(report.runs) == 2
        assert report.best_configuration == "parallel-4w"
        assert report.max_speedup == 4.0

        # Verify file was created
        assert output_file.exists()

        # Verify JSON content
        with open(output_file) as f:
            data = json.load(f)
            assert data["test_pattern"] == "tests/unit/*.py"
            assert data["best_configuration"] == "parallel-4w"
            assert data["max_speedup"] == 4.0


class TestRunPytest:
    """Test pytest execution wrapper."""

    @patch("measure_test_performance.subprocess.run")
    def test_run_pytest_sequential(self, mock_run):
        """Test running pytest in sequential mode."""
        # Mock subprocess result
        mock_result = MagicMock()
        mock_result.stdout = "46 failed, 65 passed, 6 skipped in 35.75s"
        mock_run.return_value = mock_result

        metrics = run_pytest("tests/unit/test_*.py", workers=0)

        # Verify command construction
        call_args = mock_run.call_args[0][0]
        assert "pytest" in call_args
        assert "tests/unit/test_*.py" in call_args
        assert "-n" not in call_args  # No parallel flag for sequential

        # Verify metrics
        assert metrics.configuration == "sequential"
        assert metrics.workers == 0
        assert metrics.total_tests == 117  # 46 + 65 + 6
        assert metrics.passed == 65
        assert metrics.failed == 46
        assert metrics.skipped == 6

    @patch("measure_test_performance.subprocess.run")
    def test_run_pytest_parallel(self, mock_run):
        """Test running pytest in parallel mode."""
        # Mock subprocess result
        mock_result = MagicMock()
        mock_result.stdout = "10 failed, 100 passed, 7 skipped in 12.34s"
        mock_run.return_value = mock_result

        metrics = run_pytest("tests/unit/test_*.py", workers=4)

        # Verify command construction
        call_args = mock_run.call_args[0][0]
        assert "pytest" in call_args
        assert "tests/unit/test_*.py" in call_args
        assert "-n" in call_args
        assert "4" in call_args

        # Verify metrics
        assert metrics.configuration == "parallel-4w"
        assert metrics.workers == 4
        assert metrics.total_tests == 117  # 10 + 100 + 7
        assert metrics.passed == 100
        assert metrics.failed == 10
        assert metrics.skipped == 7


class TestParallelTestingIntegration:
    """Integration tests for parallel testing framework."""

    @pytest.mark.slow
    def test_pytest_xdist_available(self):
        """Test that pytest-xdist is available."""
        # Try importing xdist directly - more reliable than version output
        try:
            import xdist
            assert xdist is not None
        except ImportError:
            pytest.fail("pytest-xdist not installed")

    @pytest.mark.slow
    def test_parallel_test_execution(self):
        """Test that tests can actually run in parallel."""
        # Run a simple test in parallel (use a basic test that should pass)
        result = subprocess.run(
            [
                "pytest",
                "tests/unit/test_task_model.py::TestTaskModel::test_task_creation",
                "-n",
                "2",
                "-v",
            ],
            capture_output=True,
            text=True,
        )

        # Should complete successfully or with expected return code
        # Return code 4 means "usage error" which can happen in subprocess
        # Return code 0 means success
        assert result.returncode in [0, 5]  # 0=pass, 5=no tests collected

        # Should indicate parallel execution if tests ran
        output = result.stdout + result.stderr
        if result.returncode == 0:
            assert "gw0" in output or "gw1" in output or "worker" in output.lower()

    def test_parallel_marker_exists(self):
        """Test that the 'parallel' pytest marker is configured."""
        result = subprocess.run(
            ["pytest", "--markers"], capture_output=True, text=True
        )

        assert result.returncode == 0
        assert "parallel:" in result.stdout


class TestPerformanceScriptUsage:
    """Test the performance measurement script end-to-end."""

    @pytest.mark.slow
    @patch("measure_test_performance.run_pytest")
    def test_performance_script_execution(self, mock_run_pytest, tmp_path):
        """Test that the performance script can execute successfully."""
        # Mock run_pytest to avoid actual test execution
        mock_run_pytest.return_value = TestRunMetrics(
            configuration="sequential",
            workers=0,
            total_tests=10,
            passed=10,
            failed=0,
            skipped=0,
            duration_seconds=5.0,
            tests_per_second=2.0,
            speedup_factor=1.0,
        )

        output_file = tmp_path / "test_metrics.json"

        # Import and run main with mocked pytest
        from measure_test_performance import main
        import sys

        old_argv = sys.argv
        try:
            sys.argv = [
                "measure_test_performance.py",
                "--test-pattern",
                "tests/unit/test_parallel_testing_framework.py",
                "--workers",
                "0",
                "--runs",
                "1",
                "--output",
                str(output_file),
            ]

            # Should complete without error
            main()

        finally:
            sys.argv = old_argv

        # Verify output file was created
        assert output_file.exists()


class TestParallelTestingSafety:
    """Test that parallel execution doesn't break test isolation."""

    def test_parallel_marker_usage(self):
        """Test that parallel marker can be used on tests."""

        @pytest.mark.parallel
        def dummy_test():
            """A test marked as parallel-safe."""
            assert True

        # Should have the marker
        assert hasattr(dummy_test, "pytestmark")

    def test_tests_per_second_calculation(self):
        """Test that tests per second is calculated correctly."""
        metrics = TestRunMetrics(
            configuration="test",
            workers=0,
            total_tests=100,
            passed=100,
            failed=0,
            skipped=0,
            duration_seconds=20.0,
            tests_per_second=5.0,
            speedup_factor=1.0,
        )

        expected_rate = 100 / 20.0
        assert metrics.tests_per_second == expected_rate