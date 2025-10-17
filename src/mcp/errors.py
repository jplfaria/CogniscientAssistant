"""MCP Server Error Definitions.

This module defines custom error classes for the MCP server, providing
structured error handling with clear error codes and details.

All errors inherit from MCPError base class and include:
- error_code: Machine-readable error code
- message: Human-readable error message
- details: Optional additional context

Per spec 017b-mcp-server.md Section "Error Handling".
"""

from typing import Dict, Any, Optional


class MCPError(Exception):
    """Base error class for MCP server errors.

    All MCP errors inherit from this class and provide structured
    error information for API responses.

    Attributes:
        error_code: Machine-readable error code
        message: Human-readable error message
        details: Optional additional context
    """

    def __init__(
        self,
        error_code: str,
        message: str,
        details: Optional[Dict[str, Any]] = None
    ):
        """Initialize MCP error.

        Args:
            error_code: Machine-readable error code
            message: Human-readable error message
            details: Optional additional context
        """
        super().__init__(message)
        self.error_code = error_code
        self.message = message
        self.details = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Convert error to dictionary for JSON response.

        Returns:
            dict: Error details
                  {
                      "error": {
                          "code": str,
                          "message": str,
                          "details": dict
                      }
                  }
        """
        return {
            "error": {
                "code": self.error_code,
                "message": self.message,
                "details": self.details
            }
        }

    def __str__(self) -> str:
        """String representation of error."""
        return f"{self.error_code}: {self.message}"


class ResearchNotFoundError(MCPError):
    """Research project not found.

    Raised when a research project ID does not exist or user
    does not have access to it.
    """

    def __init__(self, research_id: str):
        """Initialize ResearchNotFoundError.

        Args:
            research_id: Research project identifier that was not found
        """
        super().__init__(
            error_code="research_not_found",
            message=f"Research project not found: {research_id}",
            details={
                "resource_type": "research_project",
                "resource_id": research_id
            }
        )
        self.research_id = research_id


class HypothesisNotFoundError(MCPError):
    """Hypothesis not found.

    Raised when a hypothesis ID does not exist or user
    does not have access to it.
    """

    def __init__(self, hypothesis_id: str):
        """Initialize HypothesisNotFoundError.

        Args:
            hypothesis_id: Hypothesis identifier that was not found
        """
        super().__init__(
            error_code="hypothesis_not_found",
            message=f"Hypothesis not found: {hypothesis_id}",
            details={
                "resource_type": "hypothesis",
                "resource_id": hypothesis_id
            }
        )
        self.hypothesis_id = hypothesis_id


class RateLimitError(MCPError):
    """Rate limit exceeded.

    Raised when user has exceeded their rate limit for API calls.
    Includes retry_after to indicate when the user can retry.
    """

    def __init__(self, retry_after: int):
        """Initialize RateLimitError.

        Args:
            retry_after: Seconds until rate limit resets
        """
        super().__init__(
            error_code="rate_limit_exceeded",
            message=f"Rate limit exceeded. Retry after {retry_after} seconds.",
            details={
                "retry_after": retry_after,
                "retry_after_unit": "seconds"
            }
        )
        self.retry_after = retry_after


class InsufficientScopesError(MCPError):
    """Insufficient permissions.

    Raised when user lacks required OAuth scopes for an operation.
    """

    def __init__(self, required_scopes: list[str], user_scopes: list[str]):
        """Initialize InsufficientScopesError.

        Args:
            required_scopes: List of required scopes
            user_scopes: List of scopes user has
        """
        missing_scopes = set(required_scopes) - set(user_scopes)
        super().__init__(
            error_code="insufficient_permissions",
            message=f"Missing required scopes: {', '.join(missing_scopes)}",
            details={
                "required_scopes": required_scopes,
                "user_scopes": user_scopes,
                "missing_scopes": list(missing_scopes)
            }
        )
        self.required_scopes = required_scopes
        self.user_scopes = user_scopes
        self.missing_scopes = list(missing_scopes)


class InvalidInputError(MCPError):
    """Invalid input parameters.

    Raised when tool parameters are invalid or fail validation.
    """

    def __init__(self, parameter: str, reason: str, value: Any = None):
        """Initialize InvalidInputError.

        Args:
            parameter: Parameter name that is invalid
            reason: Explanation of why parameter is invalid
            value: Optional invalid value
        """
        message = f"Invalid parameter '{parameter}': {reason}"
        details: Dict[str, Any] = {
            "parameter": parameter,
            "reason": reason
        }
        if value is not None:
            details["value"] = value

        super().__init__(
            error_code="invalid_input",
            message=message,
            details=details
        )
        self.parameter = parameter
        self.reason = reason
        self.value = value


# Export all error classes
__all__ = [
    "MCPError",
    "ResearchNotFoundError",
    "HypothesisNotFoundError",
    "RateLimitError",
    "InsufficientScopesError",
    "InvalidInputError",
]
