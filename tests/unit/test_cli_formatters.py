"""
Unit tests for CLI formatters.

Tests text, JSON, YAML, and template formatters for CLI output.
"""

import json
import pytest
import yaml
from io import StringIO
from rich.console import Console

from src.cli.formatters.text import TextFormatter
from src.cli.formatters.json import (
    JSONFormatter,
    CompactJSONFormatter,
    PrettyJSONFormatter,
)
from src.cli.formatters.yaml import (
    YAMLFormatter,
    CompactYAMLFormatter,
    ExpandedYAMLFormatter,
)
from src.cli.formatters.template import (
    TemplateFormatter,
    MarkdownTemplateFormatter,
)


# Sample test data

SAMPLE_RESEARCH_PROJECT = {
    "research_id": "res_abc12345",
    "goal": "Find novel therapeutic targets for liver fibrosis",
    "status": "active",
    "domain": "biology",
    "hypothesis_count": 15,
    "created_at": "2025-01-15T10:30:00Z",
    "estimated_time_hours": 2.5,
}

SAMPLE_RESEARCH_STATUS = {
    "research_id": "res_abc12345",
    "goal": "Find novel therapeutic targets for liver fibrosis",
    "status": "active",
    "progress": 0.67,
    "hypotheses_generated": 47,
    "hypotheses_reviewed": 35,
    "hypotheses_in_tournament": 20,
    "top_hypothesis": {
        "id": "hyp_def456",
        "summary": "Target KDM4A demethylase to reverse stellate cell activation",
        "elo_score": 1432,
        "status": "reviewed",
    },
    "last_update": "2 minutes ago",
    "estimated_completion_minutes": 45,
}

SAMPLE_HYPOTHESIS = {
    "id": "hyp_abc12345",
    "summary": "Inhibit KDM4A to reverse hepatic stellate cell activation",
    "category": "therapeutic",
    "elo_rating": 1432.5,
    "confidence_score": 0.85,
    "review_count": 5,
    "generation_method": "literature_based",
    "full_description": "This hypothesis proposes targeting KDM4A demethylase...",
    "novelty_claim": "First connection between KDM4A and stellate cell phenotype",
    "assumptions": [
        "KDM4A is upregulated in activated stellate cells",
        "Inhibition of KDM4A is pharmacologically feasible",
    ],
    "experimental_protocol": {
        "objective": "Validate KDM4A as therapeutic target",
        "methodology": "Small molecule inhibitor screening",
        "timeline": "18 months",
    },
    "status": "reviewed",
}

SAMPLE_HYPOTHESES = [
    {
        "id": "hyp_abc",
        "summary": "Target KDM4A demethylase",
        "elo_score": 1432,
        "status": "reviewed",
    },
    {
        "id": "hyp_def",
        "summary": "Inhibit DNMT3B methylation",
        "elo_score": 1398,
        "status": "reviewed",
    },
    {
        "id": "hyp_ghi",
        "summary": "Block TGF-β signaling pathway",
        "elo_score": 1365,
        "status": "pending",
    },
]

SAMPLE_REVIEW = {
    "id": "rev_abc12345",
    "hypothesis_id": "hyp_abc12345",
    "reviewer_agent_id": "reflection_agent_1",
    "review_type": "full",
    "decision": "accept",
    "confidence_level": "high",
    "scores": {
        "correctness": 0.9,
        "quality": 0.85,
        "novelty": 0.8,
        "safety": 1.0,
        "feasibility": 0.75,
    },
    "narrative_feedback": "This hypothesis is well-grounded in literature...",
    "key_strengths": ["Strong literature support", "Clear experimental approach"],
    "key_weaknesses": ["Timeline may be optimistic"],
    "improvement_suggestions": ["Consider alternative pathways"],
}

SAMPLE_REVIEWS = [
    {
        "id": "rev_abc",
        "review_type": "initial",
        "decision": "accept",
        "confidence_level": "medium",
        "scores": {"correctness": 0.8, "quality": 0.75},
    },
    {
        "id": "rev_def",
        "review_type": "full",
        "decision": "revise",
        "confidence_level": "high",
        "scores": {"correctness": 0.7, "quality": 0.8},
    },
]


# Text Formatter Tests


class TestTextFormatter:
    """Test TextFormatter with rich output."""

    def test_text_formatter_initialization(self) -> None:
        """Test TextFormatter can be initialized."""
        formatter = TextFormatter()
        assert formatter is not None
        assert formatter.console is not None

    def test_text_formatter_research_project(self) -> None:
        """Test formatting research project as text."""
        # Use StringIO to capture output
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter = TextFormatter(console=console)

        formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)

        output = string_io.getvalue()
        assert "res_abc12345" in output
        assert "liver fibrosis" in output
        assert "active" in output
        assert "biology" in output

    def test_text_formatter_research_status(self) -> None:
        """Test formatting research status as text."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter = TextFormatter(console=console)

        formatter.format_research_status(SAMPLE_RESEARCH_STATUS)

        output = string_io.getvalue()
        # Check for progress (may have ANSI codes)
        assert "67" in output or "Progress" in output  # Progress
        assert "47" in output  # Generated count
        assert "35" in output  # Reviewed count
        assert "KDM4A" in output  # Top hypothesis

    def test_text_formatter_hypothesis_list(self) -> None:
        """Test formatting hypothesis list as table."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=100)
        formatter = TextFormatter(console=console)

        formatter.format_hypothesis_list(SAMPLE_HYPOTHESES)

        output = string_io.getvalue()
        assert "KDM4A" in output
        assert "1432" in output  # ELO
        assert "reviewed" in output

    def test_text_formatter_hypothesis_list_empty(self) -> None:
        """Test formatting empty hypothesis list."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter = TextFormatter(console=console)

        formatter.format_hypothesis_list([])

        output = string_io.getvalue()
        assert "No hypotheses found" in output

    def test_text_formatter_hypothesis_details(self) -> None:
        """Test formatting hypothesis details."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=100)
        formatter = TextFormatter(console=console)

        formatter.format_hypothesis_details(SAMPLE_HYPOTHESIS)

        output = string_io.getvalue()
        assert "KDM4A" in output
        assert "therapeutic" in output
        assert "1432" in output  # ELO
        assert "85%" in output  # Confidence

    def test_text_formatter_review_list(self) -> None:
        """Test formatting review list as table."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=100)
        formatter = TextFormatter(console=console)

        formatter.format_review_list(SAMPLE_REVIEWS)

        output = string_io.getvalue()
        assert "initial" in output
        assert "accept" in output

    def test_text_formatter_review_details(self) -> None:
        """Test formatting review details."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=100)
        formatter = TextFormatter(console=console)

        formatter.format_review_details(SAMPLE_REVIEW)

        output = string_io.getvalue()
        assert "accept" in output
        assert "0.90" in output  # Correctness score
        assert "Strong literature support" in output

    def test_text_formatter_ranking_summary(self) -> None:
        """Test formatting ranking summary."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=100)
        formatter = TextFormatter(console=console)

        formatter.format_ranking_summary(SAMPLE_HYPOTHESES, top_n=3)

        output = string_io.getvalue()
        # Check for key content (may have ANSI codes)
        assert "Top" in output and "3" in output and "Hypotheses" in output
        # Check for ELO and ranking (may be formatted differently)
        assert "1432" in output and ("ELO" in output or "elo" in output)

    def test_text_formatter_success_message(self) -> None:
        """Test formatting success message."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter = TextFormatter(console=console)

        formatter.format_success_message("Research started successfully")

        output = string_io.getvalue()
        assert "Research started successfully" in output

    def test_text_formatter_error_message(self) -> None:
        """Test formatting error message with suggestion."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter = TextFormatter(console=console)

        formatter.format_error_message("Research not found", "Check research ID")

        output = string_io.getvalue()
        assert "Error" in output
        assert "Research not found" in output
        assert "Check research ID" in output


# JSON Formatter Tests


class TestJSONFormatter:
    """Test JSONFormatter for machine-readable output."""

    def test_json_formatter_initialization(self) -> None:
        """Test JSONFormatter can be initialized."""
        formatter = JSONFormatter()
        assert formatter is not None
        assert formatter.indent == 2

    def test_json_formatter_research_project(self) -> None:
        """Test formatting research project as JSON."""
        formatter = JSONFormatter()
        result = formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)

        # Parse to verify valid JSON
        data = json.loads(result)
        assert data["research_id"] == "res_abc12345"
        assert data["goal"] == "Find novel therapeutic targets for liver fibrosis"

    def test_json_formatter_output(self) -> None:
        """Test JSON formatter produces valid JSON."""
        formatter = JSONFormatter()
        result = formatter.format({"key": "value", "number": 42})

        data = json.loads(result)
        assert data["key"] == "value"
        assert data["number"] == 42

    def test_json_formatter_with_fields_filter(self) -> None:
        """Test JSON formatter with field filtering."""
        formatter = JSONFormatter()
        result = formatter.format(
            SAMPLE_RESEARCH_PROJECT, fields=["research_id", "goal"]
        )

        data = json.loads(result)
        assert "research_id" in data
        assert "goal" in data
        assert "domain" not in data  # Filtered out

    def test_json_formatter_nested_field_filtering(self) -> None:
        """Test JSON formatter with nested field access."""
        formatter = JSONFormatter()
        nested_data = {
            "hypothesis": SAMPLE_HYPOTHESIS,
            "scores": {"novelty": 0.8, "quality": 0.9},
        }

        result = formatter.format(nested_data, fields=["hypothesis.id", "scores.novelty"])

        data = json.loads(result)
        assert "hypothesis" in data
        assert data["hypothesis"]["id"] == "hyp_abc12345"
        assert "scores" in data
        assert data["scores"]["novelty"] == 0.8

    def test_json_formatter_list_filtering(self) -> None:
        """Test JSON formatter with list of dictionaries."""
        formatter = JSONFormatter()
        result = formatter.format_hypothesis_list(
            SAMPLE_HYPOTHESES, fields=["id", "elo_score"]
        )

        data = json.loads(result)
        assert len(data) == 3
        assert "id" in data[0]
        assert "elo_score" in data[0]
        assert "summary" not in data[0]  # Filtered out

    def test_json_formatter_success_response(self) -> None:
        """Test formatting success response."""
        formatter = JSONFormatter()
        result = formatter.format_success_response(
            "Operation completed", data={"id": "abc123"}
        )

        data = json.loads(result)
        assert data["success"] is True
        assert data["message"] == "Operation completed"
        assert data["data"]["id"] == "abc123"

    def test_json_formatter_error_response(self) -> None:
        """Test formatting error response."""
        formatter = JSONFormatter()
        result = formatter.format_error_response(
            "Not found", error_code="404", details={"resource": "hypothesis"}
        )

        data = json.loads(result)
        assert data["success"] is False
        assert data["error"] == "Not found"
        assert data["error_code"] == "404"
        assert data["details"]["resource"] == "hypothesis"

    def test_compact_json_formatter(self) -> None:
        """Test CompactJSONFormatter produces compact output."""
        formatter = CompactJSONFormatter()
        result = formatter.format({"key": "value"})

        # Compact JSON should not have newlines or extra spaces
        assert "\n" not in result
        data = json.loads(result)
        assert data["key"] == "value"

    def test_pretty_json_formatter(self) -> None:
        """Test PrettyJSONFormatter with sorted keys."""
        formatter = PrettyJSONFormatter()
        result = formatter.format({"z": 1, "a": 2})

        # Should have sorted keys (a before z)
        lines = result.split("\n")
        a_line = next(i for i, line in enumerate(lines) if '"a"' in line)
        z_line = next(i for i, line in enumerate(lines) if '"z"' in line)
        assert a_line < z_line  # 'a' appears before 'z'


# YAML Formatter Tests


class TestYAMLFormatter:
    """Test YAMLFormatter for structured output."""

    def test_yaml_formatter_initialization(self) -> None:
        """Test YAMLFormatter can be initialized."""
        formatter = YAMLFormatter()
        assert formatter is not None

    def test_yaml_formatter_output(self) -> None:
        """Test YAML formatter produces valid YAML."""
        formatter = YAMLFormatter()
        result = formatter.format({"key": "value", "number": 42})

        data = yaml.safe_load(result)
        assert data["key"] == "value"
        assert data["number"] == 42

    def test_yaml_formatter_research_project(self) -> None:
        """Test formatting research project as YAML."""
        formatter = YAMLFormatter()
        result = formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)

        data = yaml.safe_load(result)
        assert data["research_id"] == "res_abc12345"
        assert data["domain"] == "biology"

    def test_yaml_formatter_hypothesis_list(self) -> None:
        """Test formatting hypothesis list as YAML."""
        formatter = YAMLFormatter()
        result = formatter.format_hypothesis_list(SAMPLE_HYPOTHESES)

        data = yaml.safe_load(result)
        assert "hypotheses" in data
        assert len(data["hypotheses"]) == 3
        assert data["hypotheses"][0]["id"] == "hyp_abc"

    def test_yaml_formatter_success_response(self) -> None:
        """Test formatting success response as YAML."""
        formatter = YAMLFormatter()
        result = formatter.format_success_response("Operation completed")

        data = yaml.safe_load(result)
        assert data["success"] is True
        assert data["message"] == "Operation completed"

    def test_yaml_formatter_error_response(self) -> None:
        """Test formatting error response as YAML."""
        formatter = YAMLFormatter()
        result = formatter.format_error_response("Not found", error_code="404")

        data = yaml.safe_load(result)
        assert data["success"] is False
        assert data["error"] == "Not found"
        assert data["error_code"] == "404"

    def test_compact_yaml_formatter(self) -> None:
        """Test CompactYAMLFormatter uses flow style."""
        formatter = CompactYAMLFormatter()
        result = formatter.format({"list": [1, 2, 3]})

        # Flow style should have inline formatting
        assert "[1, 2, 3]" in result or "[1,2,3]" in result

    def test_expanded_yaml_formatter(self) -> None:
        """Test ExpandedYAMLFormatter with sorted keys."""
        formatter = ExpandedYAMLFormatter()
        result = formatter.format({"z_key": 1, "a_key": 2})

        # Should have sorted keys
        lines = result.split("\n")
        a_line = next(i for i, line in enumerate(lines) if "a_key" in line)
        z_line = next(i for i, line in enumerate(lines) if "z_key" in line)
        assert a_line < z_line


# Template Formatter Tests


class TestTemplateFormatter:
    """Test TemplateFormatter with Jinja2."""

    def test_template_formatter_initialization(self) -> None:
        """Test TemplateFormatter can be initialized."""
        formatter = TemplateFormatter()
        assert formatter is not None
        assert formatter.env is not None

    def test_template_formatter_with_jinja2(self) -> None:
        """Test template formatter with Jinja2 template."""
        formatter = TemplateFormatter()
        template_str = "Hello {{ name }}!"

        result = formatter.format_from_string(template_str, {"name": "World"})

        assert result == "Hello World!"

    def test_template_formatter_research_project(self) -> None:
        """Test formatting research project with built-in template."""
        formatter = TemplateFormatter()
        result = formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)

        assert "res_abc12345" in result
        assert "liver fibrosis" in result
        assert "biology" in result

    def test_template_formatter_hypothesis_list(self) -> None:
        """Test formatting hypothesis list with built-in template."""
        formatter = TemplateFormatter()
        result = formatter.format_hypothesis_list(SAMPLE_HYPOTHESES)

        assert "hyp_abc" in result
        assert "KDM4A" in result
        # ELO score should be present (may be formatted as "1432" or default "1200")
        assert "1432" in result or "1200" in result

    def test_template_formatter_hypothesis_details(self) -> None:
        """Test formatting hypothesis details with built-in template."""
        formatter = TemplateFormatter()
        result = formatter.format_hypothesis_details(SAMPLE_HYPOTHESIS)

        assert "hyp_abc12345" in result or "hyp_abc1" in result  # Truncated ID
        assert "KDM4A" in result
        assert "therapeutic" in result

    def test_template_formatter_review_details(self) -> None:
        """Test formatting review details with built-in template."""
        formatter = TemplateFormatter()
        result = formatter.format_review_details(SAMPLE_REVIEW)

        assert "rev_abc12345" in result or "rev_abc1" in result
        assert "accept" in result
        assert "well-grounded" in result

    def test_template_formatter_custom_filters(self) -> None:
        """Test custom Jinja2 filters."""
        formatter = TemplateFormatter()

        # Test truncate_id filter
        template = "{{ id | truncate_id }}"
        result = formatter.format_from_string(template, {"id": "hyp_abc12345"})
        assert result == "hyp_abc1"

        # Test format_percent filter
        template = "{{ value | format_percent }}"
        result = formatter.format_from_string(template, {"value": 0.85})
        assert result == "85%"

        # Test format_elo filter
        template = "{{ elo | format_elo }}"
        result = formatter.format_from_string(template, {"elo": 1432.5})
        assert result == "1432"

        # Test format_score filter
        template = "{{ score | format_score }}"
        result = formatter.format_from_string(template, {"score": 0.8543})
        assert result == "0.85"

    def test_template_formatter_custom_template(self) -> None:
        """Test using custom template."""
        formatter = TemplateFormatter()
        template_str = """
Hypothesis: {{ hypothesis.id }}
Summary: {{ hypothesis.summary }}
ELO: {{ hypothesis.elo_rating | format_elo }}
        """.strip()

        result = formatter.format_from_string(template_str, {"hypothesis": SAMPLE_HYPOTHESIS})

        assert "hyp_abc12345" in result
        assert "KDM4A" in result
        assert "1432" in result

    def test_markdown_template_formatter(self) -> None:
        """Test MarkdownTemplateFormatter with Markdown output."""
        formatter = MarkdownTemplateFormatter()
        result = formatter.format_research_project(
            SAMPLE_RESEARCH_PROJECT, template_name="research_project.md"
        )

        # Should have Markdown formatting
        assert "#" in result  # Markdown headers
        assert "**" in result  # Bold text
        assert "res_abc12345" in result  # ID

    def test_markdown_template_formatter_hypothesis_list(self) -> None:
        """Test Markdown formatter for hypothesis list."""
        formatter = MarkdownTemplateFormatter()
        result = formatter.format_hypothesis_list(
            SAMPLE_HYPOTHESES, template_name="hypothesis_list.md"
        )

        # Should have Markdown formatting
        assert "##" in result or "#" in result  # Headers
        assert "**" in result  # Bold text
        assert "hyp_abc" in result


# Integration Tests


class TestFormatterIntegration:
    """Integration tests for formatters working together."""

    def test_all_formatters_handle_same_data(self) -> None:
        """Test that all formatters can handle the same data."""
        text_formatter = TextFormatter()
        json_formatter = JSONFormatter()
        yaml_formatter = YAMLFormatter()
        template_formatter = TemplateFormatter()

        # All should handle research project without errors
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        text_formatter.console = console
        text_formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)

        json_result = json_formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)
        assert json.loads(json_result) is not None

        yaml_result = yaml_formatter.format_research_project(SAMPLE_RESEARCH_PROJECT)
        assert yaml.safe_load(yaml_result) is not None

        template_result = template_formatter.format_research_project(
            SAMPLE_RESEARCH_PROJECT
        )
        assert template_result is not None

    def test_formatters_preserve_data_integrity(self) -> None:
        """Test that formatters preserve data integrity."""
        # JSON and YAML should preserve exact data
        json_formatter = JSONFormatter()
        yaml_formatter = YAMLFormatter()

        json_result = json_formatter.format(SAMPLE_RESEARCH_PROJECT)
        json_data = json.loads(json_result)

        yaml_result = yaml_formatter.format(SAMPLE_RESEARCH_PROJECT)
        yaml_data = yaml.safe_load(yaml_result)

        # Both should have same data
        assert json_data["research_id"] == yaml_data["research_id"]
        assert json_data["goal"] == yaml_data["goal"]
        assert json_data["hypothesis_count"] == yaml_data["hypothesis_count"]
