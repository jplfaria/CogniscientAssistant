"""
Unit tests for context optimization analytics module.

Tests the analytics and reporting functionality for context optimization effectiveness.
"""
import os
import pytest
import tempfile
import csv
import json
from unittest.mock import Mock, patch, mock_open
from typing import Dict, List, Any

from src.utils.optimization_analytics import ContextOptimizationAnalytics


@pytest.fixture
def temp_metrics_file():
    """Create a temporary metrics file for testing."""
    temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
    temp_file.close()
    yield temp_file.name
    # Cleanup
    if os.path.exists(temp_file.name):
        os.remove(temp_file.name)


@pytest.fixture
def sample_metrics_data():
    """Provide sample metrics data for testing."""
    return [
        {
            'iteration': '1',
            'timestamp': '2025-10-15T10:00:00',
            'task_phase': '11',
            'optimization_used': 'true',
            'line_count': '1500',
            'spec_count': '5'
        },
        {
            'iteration': '2',
            'timestamp': '2025-10-15T11:00:00',
            'task_phase': '11',
            'optimization_used': 'true',
            'line_count': '1800',
            'spec_count': '6'
        },
        {
            'iteration': '3',
            'timestamp': '2025-10-15T12:00:00',
            'task_phase': '12',
            'optimization_used': 'false',
            'line_count': '3500',
            'spec_count': '10'
        },
        {
            'iteration': '4',
            'timestamp': '2025-10-15T13:00:00',
            'task_phase': '12',
            'optimization_used': 'true',
            'line_count': '1600',
            'spec_count': '5'
        },
    ]


@pytest.fixture
def populated_metrics_file(temp_metrics_file, sample_metrics_data):
    """Create a metrics file populated with sample data."""
    with open(temp_metrics_file, 'w', newline='') as f:
        if sample_metrics_data:
            writer = csv.DictWriter(f, fieldnames=sample_metrics_data[0].keys())
            writer.writeheader()
            writer.writerows(sample_metrics_data)
    return temp_metrics_file


class TestContextOptimizationAnalyticsInit:
    """Test ContextOptimizationAnalytics initialization."""

    def test_init_with_default_file(self):
        """Test initialization with default metrics file."""
        analytics = ContextOptimizationAnalytics()

        assert analytics.metrics_file == ".context_optimization_metrics.log"

    def test_init_with_custom_file(self):
        """Test initialization with custom metrics file."""
        custom_file = "custom_metrics.log"
        analytics = ContextOptimizationAnalytics(metrics_file=custom_file)

        assert analytics.metrics_file == custom_file


class TestLoadMetricsBasic:
    """Test basic metrics loading (without pandas)."""

    def test_loads_metrics_from_csv(self, populated_metrics_file):
        """Test loading metrics from CSV file."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        data = analytics.load_metrics_basic()

        assert len(data) == 4
        assert data[0]['iteration'] == '1'
        assert data[0]['task_phase'] == '11'
        assert data[0]['optimization_used'] == 'true'

    def test_returns_empty_for_missing_file(self):
        """Test returns empty list for missing file."""
        analytics = ContextOptimizationAnalytics(metrics_file="nonexistent.log")

        data = analytics.load_metrics_basic()

        assert data == []

    def test_returns_empty_for_empty_file(self, temp_metrics_file):
        """Test returns empty list for empty file."""
        # Create empty file
        with open(temp_metrics_file, 'w') as f:
            pass

        analytics = ContextOptimizationAnalytics(metrics_file=temp_metrics_file)
        data = analytics.load_metrics_basic()

        assert data == []

    def test_parses_all_fields_correctly(self, populated_metrics_file):
        """Test that all CSV fields are parsed correctly."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        data = analytics.load_metrics_basic()
        first_entry = data[0]

        assert 'iteration' in first_entry
        assert 'timestamp' in first_entry
        assert 'task_phase' in first_entry
        assert 'optimization_used' in first_entry
        assert 'line_count' in first_entry
        assert 'spec_count' in first_entry


class TestAnalyzeBasic:
    """Test basic analysis (without pandas)."""

    def test_calculates_total_iterations(self, populated_metrics_file):
        """Test calculation of total iterations."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        assert analysis['total_iterations'] == 4

    def test_calculates_optimization_usage_rate(self, populated_metrics_file):
        """Test calculation of optimization usage rate."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        # 3 out of 4 iterations used optimization
        assert analysis['optimization_usage_rate'] == 0.75

    def test_calculates_average_line_reduction(self, populated_metrics_file):
        """Test calculation of average line reduction."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        # Optimized: (1500 + 1800 + 1600) / 3 = 1633.33
        # Full: 3500 / 1 = 3500
        # Reduction ratio: 1633.33 / 3500 = 0.467
        assert 'lines' in analysis['average_reduction']
        assert 0.4 < analysis['average_reduction']['lines'] < 0.5

    def test_calculates_average_spec_reduction(self, populated_metrics_file):
        """Test calculation of average spec reduction."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        # Optimized: (5 + 6 + 5) / 3 = 5.33
        # Full: 10 / 1 = 10
        # Reduction ratio: 5.33 / 10 = 0.533
        assert 'specs' in analysis['average_reduction']
        assert 0.5 < analysis['average_reduction']['specs'] < 0.6

    def test_analyzes_by_phase(self, populated_metrics_file):
        """Test analysis by phase."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        assert 'by_phase' in analysis
        assert '11' in analysis['by_phase']
        assert '12' in analysis['by_phase']

    def test_phase_optimization_rate(self, populated_metrics_file):
        """Test phase-specific optimization rate calculation."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)
        data = analytics.load_metrics_basic()

        analysis = analytics._analyze_basic(data)

        # Phase 11: 2/2 = 100% optimization
        # Phase 12: 1/2 = 50% optimization
        assert analysis['by_phase']['11']['optimization_used'] == 1.0
        assert analysis['by_phase']['12']['optimization_used'] == 0.5

    def test_handles_empty_data(self):
        """Test handles empty data gracefully."""
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic([])

        assert analysis['total_iterations'] == 0
        assert analysis['optimization_usage_rate'] == 0

    def test_handles_no_optimized_data(self):
        """Test handles data with no optimized iterations."""
        data = [
            {'optimization_used': 'false', 'line_count': '3000', 'spec_count': '10'},
            {'optimization_used': 'false', 'line_count': '3200', 'spec_count': '11'},
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        assert analysis['optimization_usage_rate'] == 0.0
        assert analysis['average_reduction']['lines'] == 1  # No reduction

    def test_handles_no_full_context_data(self):
        """Test handles data with no full context iterations."""
        data = [
            {'optimization_used': 'true', 'line_count': '1500', 'spec_count': '5'},
            {'optimization_used': 'true', 'line_count': '1800', 'spec_count': '6'},
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        assert analysis['optimization_usage_rate'] == 1.0
        assert analysis['average_reduction']['lines'] == 1  # No comparison

    def test_handles_invalid_numeric_values(self):
        """Test handles invalid numeric values gracefully."""
        data = [
            {'optimization_used': 'true', 'line_count': 'invalid', 'spec_count': '5', 'task_phase': '11'},
            {'optimization_used': 'false', 'line_count': '3000', 'spec_count': 'bad', 'task_phase': '11'},
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        # Should handle gracefully, using defaults
        assert analysis['total_iterations'] == 2
        assert 'average_reduction' in analysis


class TestAnalyzeEffectiveness:
    """Test analyze_effectiveness method."""

    def test_returns_error_for_no_data(self):
        """Test returns error when no data available."""
        analytics = ContextOptimizationAnalytics(metrics_file="nonexistent.log")

        analysis = analytics.analyze_effectiveness()

        assert 'error' in analysis
        assert 'No data available' in analysis['error']

    def test_uses_basic_analysis_when_pandas_unavailable(self, populated_metrics_file):
        """Test uses basic analysis when pandas not available."""
        with patch('src.utils.optimization_analytics.PANDAS_AVAILABLE', False):
            analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

            analysis = analytics.analyze_effectiveness()

            assert 'total_iterations' in analysis
            assert 'optimization_usage_rate' in analysis


class TestGenerateReport:
    """Test report generation."""

    def test_generates_report_with_data(self, populated_metrics_file):
        """Test generates human-readable report with data."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        report = analytics.generate_report()

        assert '📊 Context Optimization Effectiveness Report' in report
        assert 'Usage Statistics' in report
        assert 'Context Reduction' in report

    def test_report_includes_iteration_count(self, populated_metrics_file):
        """Test report includes total iteration count."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        report = analytics.generate_report()

        assert 'Total iterations analyzed: 4' in report

    def test_report_includes_optimization_rate(self, populated_metrics_file):
        """Test report includes optimization usage rate."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        report = analytics.generate_report()

        # 3/4 = 75%
        assert '75' in report or '75.0%' in report

    def test_report_includes_reduction_percentages(self, populated_metrics_file):
        """Test report includes reduction percentages."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        report = analytics.generate_report()

        assert 'line reduction' in report
        assert 'spec reduction' in report

    def test_report_includes_phase_analysis(self, populated_metrics_file):
        """Test report includes phase-level analysis."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        report = analytics.generate_report()

        assert 'By Phase Analysis' in report or 'by_phase' in str(analytics.analyze_effectiveness())

    def test_report_includes_low_usage_recommendation(self):
        """Test report includes recommendation for low optimization usage."""
        # Create data with low optimization usage
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
        temp_file.close()

        try:
            data = [
                {'optimization_used': 'false', 'line_count': '3000', 'spec_count': '10', 'task_phase': '11'},
                {'optimization_used': 'false', 'line_count': '3200', 'spec_count': '11', 'task_phase': '11'},
                {'optimization_used': 'false', 'line_count': '3100', 'spec_count': '10', 'task_phase': '12'},
                {'optimization_used': 'true', 'line_count': '1500', 'spec_count': '5', 'task_phase': '12'},
            ]

            with open(temp_file.name, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)

            analytics = ContextOptimizationAnalytics(metrics_file=temp_file.name)
            report = analytics.generate_report()

            # 1/4 = 25% < 50%, should trigger recommendation
            assert 'Recommendations' in report or 'optimization usage is low' in report
        finally:
            os.remove(temp_file.name)

    def test_report_includes_low_reduction_warning(self):
        """Test report includes warning for low context reduction."""
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
        temp_file.close()

        try:
            data = [
                {'optimization_used': 'true', 'line_count': '2900', 'spec_count': '9', 'task_phase': '11'},
                {'optimization_used': 'true', 'line_count': '2800', 'spec_count': '9', 'task_phase': '11'},
                {'optimization_used': 'false', 'line_count': '3000', 'spec_count': '10', 'task_phase': '11'},
            ]

            with open(temp_file.name, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)

            analytics = ContextOptimizationAnalytics(metrics_file=temp_file.name)
            report = analytics.generate_report()

            # (2900+2800)/2 = 2850, 2850/3000 = 0.95 > 0.8, should trigger warning
            assert 'Warning' in report or 'Low context reduction' in report
        finally:
            os.remove(temp_file.name)

    def test_report_error_message_for_no_data(self):
        """Test report shows error message when no data available."""
        analytics = ContextOptimizationAnalytics(metrics_file="nonexistent.log")

        report = analytics.generate_report()

        assert '❌' in report
        assert 'No data available' in report


class TestGetLatestMetrics:
    """Test getting latest metrics entries."""

    def test_returns_latest_n_entries(self, populated_metrics_file):
        """Test returns latest N metrics entries."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        latest = analytics.get_latest_metrics(count=2)

        assert len(latest) == 2
        assert latest[0]['iteration'] == '3'  # Second to last
        assert latest[1]['iteration'] == '4'  # Last

    def test_returns_all_if_count_exceeds_total(self, populated_metrics_file):
        """Test returns all entries if count exceeds total."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        latest = analytics.get_latest_metrics(count=100)

        assert len(latest) == 4  # Only 4 entries available

    def test_default_count_is_10(self, populated_metrics_file):
        """Test default count parameter."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        # With only 4 entries, should return all 4
        latest = analytics.get_latest_metrics()

        assert len(latest) == 4

    def test_returns_empty_for_no_data(self):
        """Test returns empty list when no data available."""
        analytics = ContextOptimizationAnalytics(metrics_file="nonexistent.log")

        latest = analytics.get_latest_metrics(count=5)

        assert latest == []


class TestEdgeCases:
    """Test edge cases and error handling."""

    def test_handles_single_data_point(self):
        """Test handles single data point."""
        data = [{'optimization_used': 'true', 'line_count': '1500', 'spec_count': '5', 'task_phase': '11'}]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        assert analysis['total_iterations'] == 1
        assert analysis['optimization_usage_rate'] == 1.0

    def test_handles_all_same_phase(self):
        """Test handles data all from same phase."""
        data = [
            {'optimization_used': 'true', 'line_count': '1500', 'spec_count': '5', 'task_phase': '11'},
            {'optimization_used': 'true', 'line_count': '1600', 'spec_count': '6', 'task_phase': '11'},
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        assert len(analysis['by_phase']) == 1
        assert '11' in analysis['by_phase']

    def test_handles_zero_line_counts(self):
        """Test handles zero line counts."""
        data = [
            {'optimization_used': 'true', 'line_count': '0', 'spec_count': '5', 'task_phase': '11'},
            {'optimization_used': 'false', 'line_count': '0', 'spec_count': '10', 'task_phase': '11'},
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        # Should handle without crashing
        assert 'average_reduction' in analysis

    def test_handles_missing_fields(self):
        """Test handles missing fields in data."""
        data = [
            {'optimization_used': 'true'},  # Missing line_count, spec_count, task_phase
            {'line_count': '1500', 'spec_count': '5'},  # Missing optimization_used
        ]
        analytics = ContextOptimizationAnalytics()

        analysis = analytics._analyze_basic(data)

        # Should handle gracefully using .get() with defaults
        assert 'total_iterations' in analysis


class TestIntegrationScenarios:
    """Test complete end-to-end scenarios."""

    def test_full_workflow_from_file_to_report(self, populated_metrics_file):
        """Test complete workflow from loading file to generating report."""
        analytics = ContextOptimizationAnalytics(metrics_file=populated_metrics_file)

        # Load data
        data = analytics.load_metrics_basic()
        assert len(data) == 4

        # Analyze effectiveness
        analysis = analytics.analyze_effectiveness()
        assert analysis['total_iterations'] == 4

        # Generate report
        report = analytics.generate_report()
        assert '📊' in report

        # Get latest metrics
        latest = analytics.get_latest_metrics(count=2)
        assert len(latest) == 2

    def test_realistic_optimization_scenario(self):
        """Test realistic scenario with gradual optimization adoption."""
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
        temp_file.close()

        try:
            # Simulate gradual adoption: start full context, then optimize
            data = [
                {'iteration': '1', 'optimization_used': 'false', 'line_count': '3500', 'spec_count': '10', 'task_phase': '11'},
                {'iteration': '2', 'optimization_used': 'false', 'line_count': '3600', 'spec_count': '11', 'task_phase': '11'},
                {'iteration': '3', 'optimization_used': 'true', 'line_count': '1500', 'spec_count': '5', 'task_phase': '12'},
                {'iteration': '4', 'optimization_used': 'true', 'line_count': '1600', 'spec_count': '6', 'task_phase': '12'},
                {'iteration': '5', 'optimization_used': 'true', 'line_count': '1700', 'spec_count': '5', 'task_phase': '13'},
            ]

            with open(temp_file.name, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)

            analytics = ContextOptimizationAnalytics(metrics_file=temp_file.name)

            # Analyze
            analysis = analytics.analyze_effectiveness()

            assert analysis['total_iterations'] == 5
            assert analysis['optimization_usage_rate'] == 0.6  # 3/5

            # Should show significant reduction
            assert analysis['average_reduction']['lines'] < 0.6  # >40% reduction

            report = analytics.generate_report()
            assert 'Total iterations analyzed: 5' in report
        finally:
            os.remove(temp_file.name)
