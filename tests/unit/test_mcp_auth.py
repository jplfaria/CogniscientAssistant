"""Unit tests for MCP OAuth 2.1 authentication.

Tests cover:
- PKCE code verifier/challenge generation (RFC 7636)
- Authorization URL creation
- Token exchange with code verifier validation
- JWT token validation
- Scope checking with hierarchical permissions
"""

import pytest
import base64
import hashlib
from datetime import datetime, timedelta
from unittest.mock import Mock, patch, AsyncMock

import jwt
from jwt import PyJWKClient

from src.mcp.auth import (
    MCPAuthenticator,
    PKCEParams,
    AuthorizationRequest,
    TokenResponse,
    TokenPayload
)


class TestPKCEGeneration:
    """Test PKCE code verifier and challenge generation."""

    def test_generate_pkce_params_returns_correct_structure(self):
        """Test that generate_pkce_params returns PKCEParams with all fields."""
        params = MCPAuthenticator.generate_pkce_params()

        assert isinstance(params, PKCEParams)
        assert params.code_verifier is not None
        assert params.code_challenge is not None
        assert params.code_challenge_method == "S256"

    def test_code_verifier_length_valid(self):
        """Test that code verifier is correct length (RFC 7636: 43-128 chars)."""
        params = MCPAuthenticator.generate_pkce_params()

        # Should be 43 characters (32 bytes base64url encoded)
        assert len(params.code_verifier) == 43

    def test_code_verifier_is_url_safe_base64(self):
        """Test that code verifier is valid URL-safe base64."""
        params = MCPAuthenticator.generate_pkce_params()

        # Should only contain URL-safe characters
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_')
        assert all(c in valid_chars for c in params.code_verifier)

    def test_code_challenge_is_sha256_of_verifier(self):
        """Test that code challenge is SHA256(verifier)."""
        params = MCPAuthenticator.generate_pkce_params()

        # Manually compute expected challenge
        expected_challenge_bytes = hashlib.sha256(params.code_verifier.encode('utf-8')).digest()
        expected_challenge = base64.urlsafe_b64encode(expected_challenge_bytes).decode('utf-8').rstrip('=')

        assert params.code_challenge == expected_challenge

    def test_code_challenge_different_each_time(self):
        """Test that each generation produces different values (randomness)."""
        params1 = MCPAuthenticator.generate_pkce_params()
        params2 = MCPAuthenticator.generate_pkce_params()

        assert params1.code_verifier != params2.code_verifier
        assert params1.code_challenge != params2.code_challenge

    def test_code_challenge_no_padding(self):
        """Test that code challenge has no base64 padding (per RFC 7636)."""
        params = MCPAuthenticator.generate_pkce_params()

        # Base64url encoding should have no '=' padding
        assert '=' not in params.code_challenge

    def test_code_verifier_high_entropy(self):
        """Test that code verifier has sufficient entropy."""
        # Generate 100 verifiers and ensure they're all unique
        verifiers = set()
        for _ in range(100):
            params = MCPAuthenticator.generate_pkce_params()
            verifiers.add(params.code_verifier)

        assert len(verifiers) == 100  # All unique


class TestAuthorizationURL:
    """Test authorization URL creation."""

    def test_create_authorization_url_includes_pkce(self):
        """Test that authorization URL includes PKCE parameters."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read", "research:write"]
        )

        assert isinstance(request, AuthorizationRequest)
        assert "code_challenge=" in request.authorization_url
        assert "code_challenge_method=S256" in request.authorization_url

    def test_create_authorization_url_includes_required_params(self):
        """Test that authorization URL includes all required OAuth parameters."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read"]
        )

        url = request.authorization_url

        assert "client_id=test-client" in url
        assert "redirect_uri=http%3A%2F%2Flocalhost%3A8080%2Fcallback" in url
        assert "response_type=code" in url
        assert "scope=research%3Aread" in url
        assert "state=" in url

    def test_create_authorization_url_with_multiple_scopes(self):
        """Test that multiple scopes are properly encoded."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read", "research:write", "hypotheses:generate"]
        )

        # Scopes should be space-separated and URL-encoded
        assert "scope=research%3Aread+research%3Awrite+hypotheses%3Agenerate" in request.authorization_url

    def test_create_authorization_url_with_custom_state(self):
        """Test that custom state parameter is used."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        custom_state = "my-custom-state-123"
        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read"],
            state=custom_state
        )

        assert f"state={custom_state}" in request.authorization_url
        assert request.state == custom_state

    def test_create_authorization_url_generates_state_if_not_provided(self):
        """Test that state is automatically generated if not provided."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read"]
        )

        assert request.state is not None
        assert len(request.state) >= 32  # Should be high-entropy

    def test_create_authorization_url_returns_code_verifier(self):
        """Test that code_verifier is returned for later use."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        request = auth.create_authorization_url(
            redirect_uri="http://localhost:8080/callback",
            scopes=["research:read"]
        )

        assert request.code_verifier is not None
        assert len(request.code_verifier) == 43


class TestTokenExchange:
    """Test token exchange with PKCE verification."""

    @pytest.mark.asyncio
    async def test_exchange_code_for_token_success(self):
        """Test successful token exchange."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        # Mock HTTP response
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "test-access-token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test-refresh-token",
            "scope": "research:read research:write"
        }
        mock_response.raise_for_status = Mock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_client.return_value.__aenter__.return_value.post = AsyncMock(return_value=mock_response)

            result = await auth.exchange_code_for_token(
                code="auth-code-123",
                code_verifier="test-verifier",
                redirect_uri="http://localhost:8080/callback"
            )

        assert isinstance(result, TokenResponse)
        assert result.access_token == "test-access-token"
        assert result.token_type == "Bearer"
        assert result.expires_in == 3600
        assert result.refresh_token == "test-refresh-token"

    @pytest.mark.asyncio
    async def test_exchange_code_for_token_sends_code_verifier(self):
        """Test that code verifier is sent in token exchange."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "test-token",
            "token_type": "Bearer",
            "expires_in": 3600
        }
        mock_response.raise_for_status = Mock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_post = AsyncMock(return_value=mock_response)
            mock_client.return_value.__aenter__.return_value.post = mock_post

            await auth.exchange_code_for_token(
                code="auth-code-123",
                code_verifier="test-verifier-xyz",
                redirect_uri="http://localhost:8080/callback"
            )

            # Verify code_verifier was sent
            call_args = mock_post.call_args
            assert call_args[1]['data']['code_verifier'] == "test-verifier-xyz"

    @pytest.mark.asyncio
    async def test_refresh_access_token_success(self):
        """Test successful token refresh."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "new-access-token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "new-refresh-token"  # Rotated
        }
        mock_response.raise_for_status = Mock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_client.return_value.__aenter__.return_value.post = AsyncMock(return_value=mock_response)

            result = await auth.refresh_access_token("old-refresh-token")

        assert result.access_token == "new-access-token"
        assert result.refresh_token == "new-refresh-token"


class TestTokenValidation:
    """Test JWT token validation."""

    def test_validate_token_success(self):
        """Test successful token validation."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        # Mock JWKS client
        mock_signing_key = Mock()
        mock_signing_key.key = "test-key"

        # Mock JWT payload
        test_payload = {
            "sub": "user123",
            "scope": "research:read research:write",
            "email": "test@example.com",
            "exp": int((datetime.utcnow() + timedelta(hours=1)).timestamp()),
            "aud": "https://api.example.com",
            "iss": "https://auth.example.com"
        }

        with patch.object(auth.jwks_client, 'get_signing_key_from_jwt', return_value=mock_signing_key):
            with patch('jwt.decode', return_value=test_payload):
                result = auth.validate_token("test-token")

        assert isinstance(result, TokenPayload)
        assert result.user_id == "user123"
        assert "research:read" in result.scopes
        assert "research:write" in result.scopes
        assert result.email == "test@example.com"

    def test_validate_token_with_list_scopes(self):
        """Test token validation with scopes as list (not string)."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        mock_signing_key = Mock()
        mock_signing_key.key = "test-key"

        test_payload = {
            "sub": "user123",
            "scope": ["research:read", "research:write"],  # List, not string
            "exp": int((datetime.utcnow() + timedelta(hours=1)).timestamp()),
            "aud": "https://api.example.com",
            "iss": "https://auth.example.com"
        }

        with patch.object(auth.jwks_client, 'get_signing_key_from_jwt', return_value=mock_signing_key):
            with patch('jwt.decode', return_value=test_payload):
                result = auth.validate_token("test-token")

        assert result.scopes == ["research:read", "research:write"]


class TestScopeChecking:
    """Test hierarchical scope checking."""

    def test_has_scope_direct_match(self):
        """Test that direct scope match returns True."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        user_scopes = ["research:read", "research:write"]
        assert auth.has_scope(user_scopes, "research:read") is True

    def test_has_scope_missing(self):
        """Test that missing scope returns False."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        user_scopes = ["research:read"]
        assert auth.has_scope(user_scopes, "research:write") is False

    def test_has_scope_admin_implies_all(self):
        """Test that admin scope implies all other scopes."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        user_scopes = ["admin"]
        assert auth.has_scope(user_scopes, "research:read") is True
        assert auth.has_scope(user_scopes, "research:write") is True
        assert auth.has_scope(user_scopes, "hypotheses:generate") is True

    def test_has_scope_hierarchical_write_implies_read(self):
        """Test that write scope implies read scope."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        user_scopes = ["research:write"]
        assert auth.has_scope(user_scopes, "research:read") is True

    def test_has_scope_hypotheses_generate_implies_read(self):
        """Test that hypotheses:generate implies read scopes."""
        auth = MCPAuthenticator(
            auth_url="https://auth.example.com/authorize",
            token_url="https://auth.example.com/token",
            jwks_url="https://auth.example.com/.well-known/jwks.json",
            client_id="test-client",
            audience="https://api.example.com",
            issuer="https://auth.example.com"
        )

        user_scopes = ["hypotheses:generate"]
        assert auth.has_scope(user_scopes, "research:read") is True
        assert auth.has_scope(user_scopes, "hypotheses:read") is True
