"""
JSON Formatter for CLI Output

Provides JSON-formatted output for machine-readable CLI responses.
Supports field filtering and pretty printing.
"""

import json
from typing import Any, Dict, List, Optional


class JSONFormatter:
    """JSON formatter for CLI output."""

    def __init__(self, indent: Optional[int] = 2, sort_keys: bool = False) -> None:
        """Initialize JSON formatter.

        Args:
            indent: Number of spaces for indentation. None for compact output.
            sort_keys: Whether to sort dictionary keys
        """
        self.indent = indent
        self.sort_keys = sort_keys

    def format(self, data: Any, fields: Optional[List[str]] = None) -> str:
        """Format data as JSON string.

        Args:
            data: Data to format (dict, list, or any JSON-serializable type)
            fields: Optional list of fields to include (filters dictionary keys)

        Returns:
            JSON string
        """
        # Apply field filtering if specified
        if fields and isinstance(data, dict):
            data = self._filter_fields(data, fields)
        elif fields and isinstance(data, list):
            data = [self._filter_fields(item, fields) if isinstance(item, dict) else item
                    for item in data]

        return json.dumps(
            data,
            indent=self.indent,
            sort_keys=self.sort_keys,
            default=str,  # Handle non-serializable types
        )

    def format_research_project(
        self, project: Dict[str, Any], fields: Optional[List[str]] = None
    ) -> str:
        """Format research project as JSON.

        Args:
            project: Research project data dictionary
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(project, fields)

    def format_research_status(
        self, status: Dict[str, Any], fields: Optional[List[str]] = None
    ) -> str:
        """Format research status as JSON.

        Args:
            status: Research status data dictionary
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(status, fields)

    def format_hypothesis_list(
        self, hypotheses: List[Dict[str, Any]], fields: Optional[List[str]] = None
    ) -> str:
        """Format hypothesis list as JSON.

        Args:
            hypotheses: List of hypothesis data dictionaries
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(hypotheses, fields)

    def format_hypothesis_details(
        self, hypothesis: Dict[str, Any], fields: Optional[List[str]] = None
    ) -> str:
        """Format hypothesis details as JSON.

        Args:
            hypothesis: Hypothesis data dictionary
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(hypothesis, fields)

    def format_review_list(
        self, reviews: List[Dict[str, Any]], fields: Optional[List[str]] = None
    ) -> str:
        """Format review list as JSON.

        Args:
            reviews: List of review data dictionaries
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(reviews, fields)

    def format_review_details(
        self, review: Dict[str, Any], fields: Optional[List[str]] = None
    ) -> str:
        """Format review details as JSON.

        Args:
            review: Review data dictionary
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(review, fields)

    def format_ranking_summary(
        self, hypotheses: List[Dict[str, Any]], fields: Optional[List[str]] = None
    ) -> str:
        """Format ranking summary as JSON.

        Args:
            hypotheses: List of hypothesis data dictionaries (sorted by ELO)
            fields: Optional list of fields to include

        Returns:
            JSON string
        """
        return self.format(hypotheses, fields)

    def format_success_response(
        self, message: str, data: Optional[Dict[str, Any]] = None
    ) -> str:
        """Format success response as JSON.

        Args:
            message: Success message
            data: Optional additional data

        Returns:
            JSON string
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
        """Format error response as JSON.

        Args:
            message: Error message
            error_code: Optional error code
            details: Optional error details

        Returns:
            JSON string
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

    # Helper methods

    def _filter_fields(self, data: Dict[str, Any], fields: List[str]) -> Dict[str, Any]:
        """Filter dictionary to include only specified fields.

        Args:
            data: Dictionary to filter
            fields: List of field names to include

        Returns:
            Filtered dictionary
        """
        if not fields:
            return data

        filtered = {}
        for field in fields:
            # Support nested field access with dot notation
            if "." in field:
                self._add_nested_field(filtered, data, field)
            elif field in data:
                filtered[field] = data[field]

        return filtered

    def _add_nested_field(
        self, target: Dict[str, Any], source: Dict[str, Any], field_path: str
    ) -> None:
        """Add nested field to target dictionary.

        Args:
            target: Target dictionary to add field to
            source: Source dictionary to extract field from
            field_path: Dot-separated path to field (e.g., "scores.novelty")
        """
        parts = field_path.split(".", 1)
        first_key = parts[0]

        if len(parts) == 1:
            # Leaf node
            if first_key in source:
                target[first_key] = source[first_key]
        else:
            # Nested node
            rest_path = parts[1]
            if first_key in source and isinstance(source[first_key], dict):
                if first_key not in target:
                    target[first_key] = {}
                self._add_nested_field(
                    target[first_key], source[first_key], rest_path
                )


class CompactJSONFormatter(JSONFormatter):
    """Compact JSON formatter (no indentation)."""

    def __init__(self, sort_keys: bool = False) -> None:
        """Initialize compact JSON formatter.

        Args:
            sort_keys: Whether to sort dictionary keys
        """
        super().__init__(indent=None, sort_keys=sort_keys)


class PrettyJSONFormatter(JSONFormatter):
    """Pretty JSON formatter with 4-space indentation and sorted keys."""

    def __init__(self) -> None:
        """Initialize pretty JSON formatter."""
        super().__init__(indent=4, sort_keys=True)
