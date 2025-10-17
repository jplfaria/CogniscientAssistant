"""Unit tests for MCP server error classes.

Tests error creation, serialization, and error details.
Per spec 017b-mcp-server.md Section "Error Handling".
"""

import pytest
from src.mcp.errors import (
    MCPError,
    ResearchNotFoundError,
    HypothesisNotFoundError,
    RateLimitError,
    InsufficientScopesError,
    InvalidInputError,
)


class TestMCPError:
    """Test MCPError base class."""

    def test_mcp_error_initialization(self):
        """Test MCPError can be initialized with code and message."""
        error = MCPError(
            error_code="test_error",
            message="Test error message",
            details={"key": "value"}
        )

        assert error.error_code == "test_error"
        assert error.message == "Test error message"
        assert error.details == {"key": "value"}

    def test_mcp_error_to_dict(self):
        """Test MCPError serialization to dict."""
        error = MCPError(
            error_code="test_error",
            message="Test error message",
            details={"key": "value"}
        )

        result = error.to_dict()

        assert result == {
            "error": {
                "code": "test_error",
                "message": "Test error message",
                "details": {"key": "value"}
            }
        }

    def test_mcp_error_str_representation(self):
        """Test MCPError string representation."""
        error = MCPError(
            error_code="test_error",
            message="Test error message"
        )

        assert str(error) == "test_error: Test error message"

    def test_mcp_error_default_details(self):
        """Test MCPError defaults to empty details dict."""
        error = MCPError(
            error_code="test_error",
            message="Test error message"
        )

        assert error.details == {}


class TestResearchNotFoundError:
    """Test ResearchNotFoundError."""

    def test_research_not_found_error_creation(self):
        """Test ResearchNotFoundError creates correct error."""
        error = ResearchNotFoundError("res_abc123")

        assert error.error_code == "research_not_found"
        assert "res_abc123" in error.message
        assert error.research_id == "res_abc123"
        assert error.details["resource_type"] == "research_project"
        assert error.details["resource_id"] == "res_abc123"

    def test_research_not_found_error_to_dict(self):
        """Test ResearchNotFoundError serialization."""
        error = ResearchNotFoundError("res_abc123")
        result = error.to_dict()

        assert result["error"]["code"] == "research_not_found"
        assert "res_abc123" in result["error"]["message"]
        assert result["error"]["details"]["resource_id"] == "res_abc123"


class TestHypothesisNotFoundError:
    """Test HypothesisNotFoundError."""

    def test_hypothesis_not_found_error_creation(self):
        """Test HypothesisNotFoundError creates correct error."""
        error = HypothesisNotFoundError("hyp_xyz789")

        assert error.error_code == "hypothesis_not_found"
        assert "hyp_xyz789" in error.message
        assert error.hypothesis_id == "hyp_xyz789"
        assert error.details["resource_type"] == "hypothesis"
        assert error.details["resource_id"] == "hyp_xyz789"

    def test_hypothesis_not_found_error_to_dict(self):
        """Test HypothesisNotFoundError serialization."""
        error = HypothesisNotFoundError("hyp_xyz789")
        result = error.to_dict()

        assert result["error"]["code"] == "hypothesis_not_found"
        assert "hyp_xyz789" in result["error"]["message"]
        assert result["error"]["details"]["resource_id"] == "hyp_xyz789"


class TestRateLimitError:
    """Test RateLimitError."""

    def test_rate_limit_error_creation(self):
        """Test RateLimitError creates correct error."""
        error = RateLimitError(retry_after=60)

        assert error.error_code == "rate_limit_exceeded"
        assert "60 seconds" in error.message
        assert error.retry_after == 60
        assert error.details["retry_after"] == 60
        assert error.details["retry_after_unit"] == "seconds"

    def test_rate_limit_error_to_dict(self):
        """Test RateLimitError serialization."""
        error = RateLimitError(retry_after=120)
        result = error.to_dict()

        assert result["error"]["code"] == "rate_limit_exceeded"
        assert "120 seconds" in result["error"]["message"]
        assert result["error"]["details"]["retry_after"] == 120

    def test_rate_limit_error_different_values(self):
        """Test RateLimitError with different retry_after values."""
        error1 = RateLimitError(retry_after=30)
        error2 = RateLimitError(retry_after=600)

        assert error1.retry_after == 30
        assert error2.retry_after == 600
        assert "30 seconds" in error1.message
        assert "600 seconds" in error2.message


class TestInsufficientScopesError:
    """Test InsufficientScopesError."""

    def test_insufficient_scopes_error_creation(self):
        """Test InsufficientScopesError creates correct error."""
        required = ["research:write", "hypotheses:generate"]
        user = ["research:read"]

        error = InsufficientScopesError(required, user)

        assert error.error_code == "insufficient_permissions"
        assert "research:write" in error.message
        assert "hypotheses:generate" in error.message
        assert error.required_scopes == required
        assert error.user_scopes == user
        assert set(error.missing_scopes) == {"research:write", "hypotheses:generate"}

    def test_insufficient_scopes_error_to_dict(self):
        """Test InsufficientScopesError serialization."""
        required = ["research:write"]
        user = ["research:read"]

        error = InsufficientScopesError(required, user)
        result = error.to_dict()

        assert result["error"]["code"] == "insufficient_permissions"
        assert result["error"]["details"]["required_scopes"] == required
        assert result["error"]["details"]["user_scopes"] == user
        assert "research:write" in result["error"]["details"]["missing_scopes"]

    def test_insufficient_scopes_error_no_missing(self):
        """Test InsufficientScopesError when user has all required scopes."""
        required = ["research:read"]
        user = ["research:read", "research:write"]

        error = InsufficientScopesError(required, user)

        # Even if user has all required scopes, error can be created
        # (though it shouldn't be raised in practice)
        assert error.missing_scopes == []

    def test_insufficient_scopes_error_partial_overlap(self):
        """Test InsufficientScopesError with partial scope overlap."""
        required = ["research:read", "research:write", "hypotheses:generate"]
        user = ["research:read", "reviews:read"]

        error = InsufficientScopesError(required, user)

        assert set(error.missing_scopes) == {"research:write", "hypotheses:generate"}
        assert "research:read" not in error.message  # User has this one


class TestInvalidInputError:
    """Test InvalidInputError."""

    def test_invalid_input_error_creation(self):
        """Test InvalidInputError creates correct error."""
        error = InvalidInputError(
            parameter="count",
            reason="Must be between 1 and 100",
            value=150
        )

        assert error.error_code == "invalid_input"
        assert "count" in error.message
        assert "Must be between 1 and 100" in error.message
        assert error.parameter == "count"
        assert error.reason == "Must be between 1 and 100"
        assert error.value == 150

    def test_invalid_input_error_without_value(self):
        """Test InvalidInputError without value."""
        error = InvalidInputError(
            parameter="goal",
            reason="Cannot be empty"
        )

        assert error.parameter == "goal"
        assert error.reason == "Cannot be empty"
        assert error.value is None
        assert "value" not in error.details

    def test_invalid_input_error_to_dict(self):
        """Test InvalidInputError serialization."""
        error = InvalidInputError(
            parameter="method",
            reason="Must be one of: literature_based, debate",
            value="invalid_method"
        )
        result = error.to_dict()

        assert result["error"]["code"] == "invalid_input"
        assert "method" in result["error"]["message"]
        assert result["error"]["details"]["parameter"] == "method"
        assert result["error"]["details"]["value"] == "invalid_method"

    def test_invalid_input_error_various_types(self):
        """Test InvalidInputError with various value types."""
        # String value
        error1 = InvalidInputError("domain", "Invalid domain", "xyz")
        assert error1.value == "xyz"

        # Integer value
        error2 = InvalidInputError("count", "Too large", 1000)
        assert error2.value == 1000

        # Boolean value
        error3 = InvalidInputError("flag", "Must be true", False)
        assert error3.value is False

        # List value
        error4 = InvalidInputError("items", "Invalid list", [])
        assert error4.value == []


class TestErrorInheritance:
    """Test error class inheritance and exception handling."""

    def test_all_errors_inherit_from_mcp_error(self):
        """Test all error classes inherit from MCPError."""
        assert issubclass(ResearchNotFoundError, MCPError)
        assert issubclass(HypothesisNotFoundError, MCPError)
        assert issubclass(RateLimitError, MCPError)
        assert issubclass(InsufficientScopesError, MCPError)
        assert issubclass(InvalidInputError, MCPError)

    def test_all_errors_inherit_from_exception(self):
        """Test all error classes inherit from Exception."""
        assert issubclass(MCPError, Exception)
        assert issubclass(ResearchNotFoundError, Exception)

    def test_errors_can_be_raised_and_caught(self):
        """Test errors can be raised and caught as exceptions."""
        # Catch specific error
        with pytest.raises(ResearchNotFoundError) as exc_info:
            raise ResearchNotFoundError("res_123")
        assert "res_123" in str(exc_info.value)

        # Catch as MCPError
        with pytest.raises(MCPError):
            raise HypothesisNotFoundError("hyp_456")

        # Catch as generic Exception
        with pytest.raises(Exception):
            raise InvalidInputError("param", "Invalid")

    def test_error_attributes_accessible(self):
        """Test error-specific attributes are accessible."""
        try:
            raise ResearchNotFoundError("res_abc")
        except ResearchNotFoundError as e:
            assert e.research_id == "res_abc"
            assert e.error_code == "research_not_found"

        try:
            raise RateLimitError(60)
        except RateLimitError as e:
            assert e.retry_after == 60
