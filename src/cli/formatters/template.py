"""
Template Formatter for CLI Output

Provides Jinja2-based template rendering for custom output formats.
Supports custom templates and built-in template library.
"""

from pathlib import Path
from typing import Any, Dict, Optional

from jinja2 import Environment, FileSystemLoader, Template, select_autoescape


class TemplateFormatter:
    """Jinja2-based template formatter for CLI output."""

    def __init__(
        self,
        template_dir: Optional[Path] = None,
        autoescape: bool = True,
    ) -> None:
        """Initialize template formatter.

        Args:
            template_dir: Directory containing template files. If None, uses built-in templates.
            autoescape: Enable autoescaping for HTML/XML templates
        """
        self.template_dir = template_dir

        # Initialize Jinja2 environment
        if template_dir:
            self.env = Environment(
                loader=FileSystemLoader(str(template_dir)),
                autoescape=select_autoescape() if autoescape else False,
                trim_blocks=True,
                lstrip_blocks=True,
            )
        else:
            # Use DictLoader for built-in templates
            from jinja2 import DictLoader

            self.env = Environment(
                loader=DictLoader(self._get_builtin_templates()),
                autoescape=select_autoescape() if autoescape else False,
                trim_blocks=True,
                lstrip_blocks=True,
            )

        # Add custom filters
        self._register_filters()

    def format(
        self, template_name: str, data: Dict[str, Any], **kwargs: Any
    ) -> str:
        """Format data using specified template.

        Args:
            template_name: Name of template to use
            data: Data to pass to template
            **kwargs: Additional context variables

        Returns:
            Rendered template string

        Raises:
            jinja2.TemplateNotFound: If template doesn't exist
        """
        template = self.env.get_template(template_name)
        context = {**data, **kwargs}
        return template.render(**context)

    def format_from_string(self, template_str: str, data: Dict[str, Any]) -> str:
        """Format data using template string.

        Args:
            template_str: Template string
            data: Data to pass to template

        Returns:
            Rendered template string
        """
        template = self.env.from_string(template_str)
        return template.render(**data)

    def format_research_project(
        self, project: Dict[str, Any], template_name: str = "research_project.txt"
    ) -> str:
        """Format research project using template.

        Args:
            project: Research project data dictionary
            template_name: Name of template to use

        Returns:
            Rendered template string
        """
        return self.format(template_name, {"project": project})

    def format_hypothesis_list(
        self,
        hypotheses: list[Dict[str, Any]],
        template_name: str = "hypothesis_list.txt",
    ) -> str:
        """Format hypothesis list using template.

        Args:
            hypotheses: List of hypothesis data dictionaries
            template_name: Name of template to use

        Returns:
            Rendered template string
        """
        return self.format(template_name, {"hypotheses": hypotheses})

    def format_hypothesis_details(
        self,
        hypothesis: Dict[str, Any],
        template_name: str = "hypothesis_details.txt",
    ) -> str:
        """Format hypothesis details using template.

        Args:
            hypothesis: Hypothesis data dictionary
            template_name: Name of template to use

        Returns:
            Rendered template string
        """
        return self.format(template_name, {"hypothesis": hypothesis})

    def format_review_details(
        self, review: Dict[str, Any], template_name: str = "review_details.txt"
    ) -> str:
        """Format review details using template.

        Args:
            review: Review data dictionary
            template_name: Name of template to use

        Returns:
            Rendered template string
        """
        return self.format(template_name, {"review": review})

    # Helper methods

    def _register_filters(self) -> None:
        """Register custom Jinja2 filters."""
        self.env.filters["truncate_id"] = lambda x: str(x)[:8] if x else "N/A"
        self.env.filters["format_percent"] = lambda x: f"{x * 100:.0f}%" if x else "0%"
        self.env.filters["format_elo"] = lambda x: f"{float(x):.0f}" if x is not None else "1200"
        self.env.filters["format_score"] = lambda x: f"{x:.2f}" if x else "0.00"

    def _get_builtin_templates(self) -> Dict[str, str]:
        """Get built-in template definitions.

        Returns:
            Dictionary mapping template names to template strings
        """
        return {
            "research_project.txt": """
Research Project: {{ project.goal }}
ID: {{ project.research_id }}
Status: {{ project.status }}
{% if project.domain %}Domain: {{ project.domain }}{% endif %}
Hypotheses: {{ project.hypothesis_count }}
{% if project.created_at %}Created: {{ project.created_at }}{% endif %}
{% if project.estimated_time_hours %}Estimated Time: {{ project.estimated_time_hours }} hours{% endif %}
            """.strip(),
            "hypothesis_list.txt": """
{% for hypothesis in hypotheses %}
{{ loop.index }}. {{ hypothesis.id | truncate_id }} - {{ hypothesis.summary }}
   ELO: {{ (hypothesis.elo_rating or hypothesis.elo_score) | format_elo }} | Status: {{ hypothesis.status }}
{% endfor %}
            """.strip(),
            "hypothesis_details.txt": """
Hypothesis: {{ hypothesis.id | truncate_id }}
Summary: {{ hypothesis.summary }}

Category: {{ hypothesis.category }}
ELO Rating: {{ hypothesis.elo_rating | format_elo }}
Confidence: {{ hypothesis.confidence_score | format_percent }}
Reviews: {{ hypothesis.review_count }}

Description:
{{ hypothesis.full_description }}

Novelty Claim:
{{ hypothesis.novelty_claim }}

Assumptions:
{% for assumption in hypothesis.assumptions %}
  {{ loop.index }}. {{ assumption }}
{% endfor %}

{% if hypothesis.experimental_protocol %}
Experimental Protocol:
  Objective: {{ hypothesis.experimental_protocol.objective }}
  Methodology: {{ hypothesis.experimental_protocol.methodology }}
  Timeline: {{ hypothesis.experimental_protocol.timeline }}
{% endif %}
            """.strip(),
            "review_details.txt": """
Review: {{ review.id | truncate_id }}
Type: {{ review.review_type }}
Decision: {{ review.decision }}
Confidence: {{ review.confidence_level }}

Scores:
{% for metric, score in review.scores.items() %}
  {{ metric }}: {{ score | format_score }}
{% endfor %}

Feedback:
{{ review.narrative_feedback }}

Key Strengths:
{% for strength in review.key_strengths %}
  • {{ strength }}
{% endfor %}

Key Weaknesses:
{% for weakness in review.key_weaknesses %}
  • {{ weakness }}
{% endfor %}

Suggestions:
{% for suggestion in review.improvement_suggestions %}
  • {{ suggestion }}
{% endfor %}
            """.strip(),
            "nih_specific_aims.txt": """
SPECIFIC AIMS

Background and Significance:
{{ background }}

{% for i, aim in enumerate(aims, 1) %}
Aim {{ i }}: {{ aim.title }}
{{ aim.description }}

Approach:
{{ aim.approach }}

Expected Outcomes:
{{ aim.outcomes }}
{% endfor %}

Impact:
{{ impact }}
            """.strip(),
        }


class MarkdownTemplateFormatter(TemplateFormatter):
    """Template formatter optimized for Markdown output."""

    def _get_builtin_templates(self) -> Dict[str, str]:
        """Get built-in Markdown templates.

        Returns:
            Dictionary mapping template names to Markdown template strings
        """
        return {
            "research_project.md": """
# Research Project

## {{ project.goal }}

**ID:** `{{ project.research_id }}`
**Status:** {{ project.status }}
{% if project.domain %}**Domain:** {{ project.domain }}{% endif %}
**Hypotheses:** {{ project.hypothesis_count }}
{% if project.created_at %}**Created:** {{ project.created_at }}{% endif %}

{% if project.estimated_time_hours %}
**Estimated Time:** {{ project.estimated_time_hours }} hours
{% endif %}
            """.strip(),
            "hypothesis_list.md": """
# Hypotheses

{% for hypothesis in hypotheses %}
## {{ loop.index }}. {{ hypothesis.summary }}

**ID:** `{{ hypothesis.id | truncate_id }}`
**ELO:** {{ (hypothesis.elo_rating or hypothesis.elo_score) | format_elo }}
**Status:** {{ hypothesis.status }}

---
{% endfor %}
            """.strip(),
            "hypothesis_details.md": """
# Hypothesis: {{ hypothesis.id | truncate_id }}

## {{ hypothesis.summary }}

**Category:** {{ hypothesis.category }}
**ELO Rating:** {{ hypothesis.elo_rating | format_elo }}
**Confidence:** {{ hypothesis.confidence_score | format_percent }}
**Reviews:** {{ hypothesis.review_count }}

## Description

{{ hypothesis.full_description }}

## Novelty Claim

{{ hypothesis.novelty_claim }}

## Assumptions

{% for assumption in hypothesis.assumptions %}
{{ loop.index }}. {{ assumption }}
{% endfor %}

{% if hypothesis.experimental_protocol %}
## Experimental Protocol

**Objective:** {{ hypothesis.experimental_protocol.objective }}

**Methodology:** {{ hypothesis.experimental_protocol.methodology }}

**Timeline:** {{ hypothesis.experimental_protocol.timeline }}
{% endif %}
            """.strip(),
        }
