"""
YAML Formatter for CLI Output

Provides YAML-formatted output for human-readable, structured CLI responses.
"""

from typing import Any, Dict, List, Optional
import yaml


class YAMLFormatter:
    """YAML formatter for CLI output."""

    def __init__(
        self,
        default_flow_style: bool = False,
        sort_keys: bool = False,
        indent: int = 2,
    ) -> None:
        """Initialize YAML formatter.

        Args:
            default_flow_style: Use flow style (inline) for collections
            sort_keys: Whether to sort dictionary keys
            indent: Number of spaces for indentation
        """
        self.default_flow_style = default_flow_style
        self.sort_keys = sort_keys
        self.indent = indent

    def format(self, data: Any) -> str:
        """Format data as YAML string.

        Args:
            data: Data to format (dict, list, or any YAML-serializable type)

        Returns:
            YAML string
        """
        return yaml.dump(
            data,
            default_flow_style=self.default_flow_style,
            sort_keys=self.sort_keys,
            indent=self.indent,
            allow_unicode=True,
        )

    def format_research_project(self, project: Dict[str, Any]) -> str:
        """Format research project as YAML.

        Args:
            project: Research project data dictionary

        Returns:
            YAML string
        """
        return self.format(project)

    def format_research_status(self, status: Dict[str, Any]) -> str:
        """Format research status as YAML.

        Args:
            status: Research status data dictionary

        Returns:
            YAML string
        """
        return self.format(status)

    def format_hypothesis_list(self, hypotheses: List[Dict[str, Any]]) -> str:
        """Format hypothesis list as YAML.

        Args:
            hypotheses: List of hypothesis data dictionaries

        Returns:
            YAML string
        """
        return self.format({"hypotheses": hypotheses})

    def format_hypothesis_details(self, hypothesis: Dict[str, Any]) -> str:
        """Format hypothesis details as YAML.

        Args:
            hypothesis: Hypothesis data dictionary

        Returns:
            YAML string
        """
        return self.format(hypothesis)

    def format_review_list(self, reviews: List[Dict[str, Any]]) -> str:
        """Format review list as YAML.

        Args:
            reviews: List of review data dictionaries

        Returns:
            YAML string
        """
        return self.format({"reviews": reviews})

    def format_review_details(self, review: Dict[str, Any]) -> str:
        """Format review details as YAML.

        Args:
            review: Review data dictionary

        Returns:
            YAML string
        """
        return self.format(review)

    def format_ranking_summary(self, hypotheses: List[Dict[str, Any]]) -> str:
        """Format ranking summary as YAML.

        Args:
            hypotheses: List of hypothesis data dictionaries (sorted by ELO)

        Returns:
            YAML string
        """
        return self.format({"top_hypotheses": hypotheses})

    def format_success_response(
        self, message: str, data: Optional[Dict[str, Any]] = None
    ) -> str:
        """Format success response as YAML.

        Args:
            message: Success message
            data: Optional additional data

        Returns:
            YAML string
        """
        response = {
            "success": True,
            "message": message,
        }
        if data:
            response["data"] = data

        return self.format(response)

    def format_error_response(
        self,
        message: str,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Format error response as YAML.

        Args:
            message: Error message
            error_code: Optional error code
            details: Optional error details

        Returns:
            YAML string
        """
        response = {
            "success": False,
            "error": message,
        }
        if error_code:
            response["error_code"] = error_code

        if details:
            response["details"] = details

        return self.format(response)


class CompactYAMLFormatter(YAMLFormatter):
    """Compact YAML formatter using flow style."""

    def __init__(self) -> None:
        """Initialize compact YAML formatter."""
        super().__init__(default_flow_style=True, sort_keys=False, indent=2)


class ExpandedYAMLFormatter(YAMLFormatter):
    """Expanded YAML formatter with sorted keys and larger indentation."""

    def __init__(self) -> None:
        """Initialize expanded YAML formatter."""
        super().__init__(default_flow_style=False, sort_keys=True, indent=4)
