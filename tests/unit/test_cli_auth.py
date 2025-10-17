"""Unit tests for CLI authentication module."""

import json
import stat
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

import bcrypt
import pytest

from src.cli.auth import CLIAuthenticator


@pytest.fixture
def temp_config_dir(tmp_path):
    """Create temporary config directory for testing."""
    config_dir = tmp_path / ".co-scientist"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir


@pytest.fixture
def authenticator(temp_config_dir):
    """Create CLI authenticator with temp directory."""
    return CLIAuthenticator(
        config_dir=temp_config_dir,
        oauth_client_id="test-client",
        oauth_auth_url="https://test-auth.example.com/authorize",
        oauth_token_url="https://test-auth.example.com/token"
    )


class TestLocalLogin:
    """Tests for local authentication."""

    def test_local_login_stores_user_id(self, authenticator):
        """Test local_login stores user ID correctly."""
        result = authenticator.local_login("test@example.com", "test_password")

        # Check return value
        assert result["user_id"] == "test@example.com"
        assert result["auth_type"] == "local"
        assert "created_at" in result

        # Check token file was created
        assert authenticator.token_file.exists()

        # Check token file contents
        token_data = json.loads(authenticator.token_file.read_text())
        assert token_data["user_id"] == "test@example.com"
        assert token_data["auth_type"] == "local"
        assert "password_hash" in token_data
        assert "created_at" in token_data

    def test_local_login_hashes_password(self, authenticator):
        """Test local_login hashes password with bcrypt."""
        password = "test_password"
        authenticator.local_login("test@example.com", password)

        # Read token file
        token_data = json.loads(authenticator.token_file.read_text())
        password_hash = token_data["password_hash"].encode('utf-8')

        # Verify bcrypt hash
        assert bcrypt.checkpw(password.encode('utf-8'), password_hash)

    def test_local_login_sets_restricted_permissions(self, authenticator):
        """Test local_login sets file permissions to 0600."""
        authenticator.local_login("test@example.com", "test_password")

        # Check file permissions
        file_stat = authenticator.token_file.stat()
        file_mode = file_stat.st_mode & 0o777

        # Should be 0600 (read/write for owner only)
        assert file_mode == 0o600

    def test_local_login_requires_username(self, authenticator):
        """Test local_login raises error for empty username."""
        with pytest.raises(ValueError, match="Username and password are required"):
            authenticator.local_login("", "test_password")

    def test_local_login_requires_password(self, authenticator):
        """Test local_login raises error for empty password."""
        with pytest.raises(ValueError, match="Username and password are required"):
            authenticator.local_login("test@example.com", "")

    def test_local_login_creates_config_directory(self, tmp_path):
        """Test local_login creates config directory if missing."""
        config_dir = tmp_path / ".co-scientist-new"
        authenticator = CLIAuthenticator(config_dir=config_dir)

        # Config directory should be created during init
        assert config_dir.exists()

        # Login should work
        authenticator.local_login("test@example.com", "test_password")
        assert authenticator.token_file.exists()


class TestOAuthLogin:
    """Tests for OAuth 2.1 authentication with PKCE."""

    @patch('webbrowser.open')
    @patch('src.cli.auth.CLIAuthenticator._receive_authorization_code')
    @patch('httpx.post')
    def test_oauth_login_pkce_flow(
        self,
        mock_httpx_post,
        mock_receive_code,
        mock_browser_open,
        authenticator
    ):
        """Test OAuth login implements PKCE flow correctly."""
        # Mock authorization code reception
        mock_receive_code.return_value = "auth_code_123"

        # Mock token exchange response
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "access_token": "access_token_123",
            "refresh_token": "refresh_token_123",
            "expires_in": 3600,
            "token_type": "Bearer",
            "user_id": "user_123"
        }
        mock_response.raise_for_status = MagicMock()
        mock_httpx_post.return_value = mock_response

        # Perform OAuth login
        result = authenticator.oauth_login()

        # Verify browser opened
        assert mock_browser_open.called
        auth_url = mock_browser_open.call_args[0][0]
        assert "code_challenge=" in auth_url
        assert "code_challenge_method=S256" in auth_url

        # Verify token exchange called with PKCE
        assert mock_httpx_post.called
        token_request = mock_httpx_post.call_args[1]["data"]
        assert token_request["grant_type"] == "authorization_code"
        assert token_request["code"] == "auth_code_123"
        assert "code_verifier" in token_request

        # Verify return value
        assert result["user_id"] == "user_123"
        assert result["auth_type"] == "oauth"
        assert result["access_token"] == "access_token_123"
        assert result["refresh_token"] == "refresh_token_123"
        assert "expires_at" in result
        assert "scopes" in result

    @patch('webbrowser.open')
    @patch('src.cli.auth.CLIAuthenticator._receive_authorization_code')
    @patch('httpx.post')
    def test_oauth_login_stores_tokens(
        self,
        mock_httpx_post,
        mock_receive_code,
        mock_browser_open,
        authenticator
    ):
        """Test OAuth login stores tokens in file."""
        # Mock responses
        mock_receive_code.return_value = "auth_code_123"
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "access_token": "access_token_123",
            "refresh_token": "refresh_token_123",
            "expires_in": 3600,
            "token_type": "Bearer"
        }
        mock_response.raise_for_status = MagicMock()
        mock_httpx_post.return_value = mock_response

        # Perform OAuth login
        authenticator.oauth_login()

        # Check token file
        assert authenticator.token_file.exists()
        token_data = json.loads(authenticator.token_file.read_text())

        assert token_data["auth_type"] == "oauth"
        assert token_data["access_token"] == "access_token_123"
        assert token_data["refresh_token"] == "refresh_token_123"
        assert "expires_at" in token_data
        assert "scopes" in token_data

    def test_oauth_generate_code_verifier(self, authenticator):
        """Test PKCE code verifier generation."""
        code_verifier = authenticator._generate_code_verifier()

        # Should be 43 characters (32 bytes base64url-encoded)
        assert len(code_verifier) == 43

        # Should be base64url-encoded (only alphanumeric, -, _)
        assert all(c.isalnum() or c in ['-', '_'] for c in code_verifier)

        # Should be unique
        code_verifier2 = authenticator._generate_code_verifier()
        assert code_verifier != code_verifier2

    def test_oauth_generate_code_challenge(self, authenticator):
        """Test PKCE code challenge generation."""
        code_verifier = "test_verifier_12345678901234567890123"
        code_challenge = authenticator._generate_code_challenge(code_verifier)

        # Should be 43 characters (SHA256 base64url-encoded)
        assert len(code_challenge) == 43

        # Should be deterministic
        code_challenge2 = authenticator._generate_code_challenge(code_verifier)
        assert code_challenge == code_challenge2

        # Should be different for different verifiers
        code_challenge3 = authenticator._generate_code_challenge("different_verifier")
        assert code_challenge != code_challenge3

    def test_oauth_login_uses_default_scopes(self, authenticator):
        """Test OAuth login uses default scopes when not specified."""
        with patch('webbrowser.open') as mock_browser:
            with patch('src.cli.auth.CLIAuthenticator._receive_authorization_code', return_value="code"):
                with patch('httpx.post') as mock_post:
                    mock_response = MagicMock()
                    mock_response.json.return_value = {
                        "access_token": "token",
                        "refresh_token": "refresh",
                        "expires_in": 3600
                    }
                    mock_response.raise_for_status = MagicMock()
                    mock_post.return_value = mock_response

                    result = authenticator.oauth_login()

                    # Check default scopes
                    expected_scopes = [
                        "research:read",
                        "research:write",
                        "hypotheses:generate",
                        "hypotheses:evolve",
                        "reviews:read",
                        "reviews:write"
                    ]
                    assert set(result["scopes"]) == set(expected_scopes)


class TestGetCurrentToken:
    """Tests for get_current_token method."""

    def test_get_current_token_returns_none_when_not_authenticated(self, authenticator):
        """Test get_current_token returns None when no token file exists."""
        token = authenticator.get_current_token()
        assert token is None

    def test_get_current_token_returns_local_token(self, authenticator):
        """Test get_current_token returns local token without expiration check."""
        # Create local token
        authenticator.local_login("test@example.com", "test_password")

        # Get token
        token = authenticator.get_current_token()

        assert token is not None
        assert token["user_id"] == "test@example.com"
        assert token["auth_type"] == "local"

    def test_get_current_token_returns_valid_oauth_token(self, authenticator):
        """Test get_current_token returns OAuth token when not expired."""
        # Create OAuth token (expires in 1 hour)
        expires_at = datetime.utcnow() + timedelta(hours=1)
        token_data = {
            "user_id": "user_123",
            "auth_type": "oauth",
            "access_token": "access_token_123",
            "refresh_token": "refresh_token_123",
            "expires_at": expires_at.isoformat(),
            "scopes": ["research:read"]
        }
        authenticator.token_file.write_text(json.dumps(token_data))

        # Get token
        token = authenticator.get_current_token()

        assert token is not None
        assert token["user_id"] == "user_123"
        assert token["access_token"] == "access_token_123"

    def test_get_current_token_refreshes_expired_oauth_token(self, authenticator):
        """Test get_current_token refreshes expired OAuth token."""
        # Create expired OAuth token
        expires_at = datetime.utcnow() - timedelta(hours=1)
        token_data = {
            "user_id": "user_123",
            "auth_type": "oauth",
            "access_token": "old_access_token",
            "refresh_token": "refresh_token_123",
            "expires_at": expires_at.isoformat(),
            "scopes": ["research:read"]
        }
        authenticator.token_file.write_text(json.dumps(token_data))

        # Mock token refresh
        with patch('httpx.post') as mock_post:
            mock_response = MagicMock()
            mock_response.json.return_value = {
                "access_token": "new_access_token",
                "expires_in": 3600
            }
            mock_response.raise_for_status = MagicMock()
            mock_post.return_value = mock_response

            # Get token (should trigger refresh)
            token = authenticator.get_current_token()

            # Verify refresh was called
            assert mock_post.called
            refresh_request = mock_post.call_args[1]["data"]
            assert refresh_request["grant_type"] == "refresh_token"
            assert refresh_request["refresh_token"] == "refresh_token_123"

            # Verify new token
            assert token["access_token"] == "new_access_token"

    def test_get_current_token_handles_invalid_token_file(self, authenticator):
        """Test get_current_token handles corrupted token file."""
        # Create invalid JSON
        authenticator.token_file.write_text("invalid json {")

        token = authenticator.get_current_token()
        assert token is None


class TestRefreshToken:
    """Tests for token refresh functionality."""

    def test_token_refresh(self, authenticator):
        """Test refresh_token obtains new access token."""
        # Create OAuth token
        token_data = {
            "user_id": "user_123",
            "auth_type": "oauth",
            "access_token": "old_access_token",
            "refresh_token": "refresh_token_123",
            "expires_at": datetime.utcnow().isoformat(),
            "scopes": ["research:read"]
        }
        authenticator.token_file.write_text(json.dumps(token_data))

        # Mock refresh response
        with patch('httpx.post') as mock_post:
            mock_response = MagicMock()
            mock_response.json.return_value = {
                "access_token": "new_access_token",
                "refresh_token": "new_refresh_token",  # Token rotation
                "expires_in": 3600
            }
            mock_response.raise_for_status = MagicMock()
            mock_post.return_value = mock_response

            # Refresh token
            result = authenticator.refresh_token()

            # Verify request
            assert mock_post.called
            refresh_request = mock_post.call_args[1]["data"]
            assert refresh_request["grant_type"] == "refresh_token"
            assert refresh_request["refresh_token"] == "refresh_token_123"
            assert refresh_request["client_id"] == "test-client"

            # Verify result
            assert result["access_token"] == "new_access_token"
            assert result["refresh_token"] == "new_refresh_token"

            # Verify token file updated
            updated_data = json.loads(authenticator.token_file.read_text())
            assert updated_data["access_token"] == "new_access_token"
            assert updated_data["refresh_token"] == "new_refresh_token"

    def test_refresh_token_raises_error_for_local_auth(self, authenticator):
        """Test refresh_token raises error for local authentication."""
        # Create local token
        authenticator.local_login("test@example.com", "test_password")

        # Try to refresh (should fail)
        with pytest.raises(ValueError, match="Token refresh only available for OAuth"):
            authenticator.refresh_token()

    def test_refresh_token_handles_missing_refresh_token(self, authenticator):
        """Test refresh_token raises error when refresh token missing."""
        # Create OAuth token without refresh token
        token_data = {
            "user_id": "user_123",
            "auth_type": "oauth",
            "access_token": "access_token_123",
            "expires_at": datetime.utcnow().isoformat()
        }
        authenticator.token_file.write_text(json.dumps(token_data))

        with pytest.raises(ValueError, match="No refresh token available"):
            authenticator.refresh_token()

    def test_refresh_token_handles_http_error(self, authenticator):
        """Test refresh_token raises error on HTTP failure."""
        # Create OAuth token
        token_data = {
            "user_id": "user_123",
            "auth_type": "oauth",
            "access_token": "access_token_123",
            "refresh_token": "refresh_token_123",
            "expires_at": datetime.utcnow().isoformat()
        }
        authenticator.token_file.write_text(json.dumps(token_data))

        # Mock HTTP error
        with patch('httpx.post') as mock_post:
            import httpx
            mock_post.side_effect = httpx.HTTPError("Network error")

            with pytest.raises(RuntimeError, match="Failed to refresh token"):
                authenticator.refresh_token()


class TestLogout:
    """Tests for logout functionality."""

    def test_logout_removes_token_file(self, authenticator):
        """Test logout removes token file."""
        # Create token
        authenticator.local_login("test@example.com", "test_password")
        assert authenticator.token_file.exists()

        # Logout
        authenticator.logout()

        # Token file should be removed
        assert not authenticator.token_file.exists()

    def test_logout_handles_missing_token_file(self, authenticator):
        """Test logout doesn't error when token file doesn't exist."""
        # Should not raise error
        authenticator.logout()


class TestHelperMethods:
    """Tests for private helper methods."""

    def test_urlencode(self, authenticator):
        """Test URL encoding of parameters."""
        params = {
            "client_id": "test-client",
            "scope": "read write",
            "redirect_uri": "http://localhost:8080/callback"
        }

        encoded = authenticator._urlencode(params)

        assert "client_id=test-client" in encoded
        assert "scope=read+write" in encoded or "scope=read%20write" in encoded
        assert "redirect_uri=http" in encoded

    def test_exchange_code_for_token_success(self, authenticator):
        """Test successful code exchange."""
        with patch('httpx.post') as mock_post:
            mock_response = MagicMock()
            mock_response.json.return_value = {
                "access_token": "access_123",
                "refresh_token": "refresh_123",
                "expires_in": 3600,
                "token_type": "Bearer"
            }
            mock_response.raise_for_status = MagicMock()
            mock_post.return_value = mock_response

            result = authenticator._exchange_code_for_token(
                "auth_code",
                "code_verifier",
                "http://localhost:8080/callback"
            )

            assert result["access_token"] == "access_123"
            assert result["refresh_token"] == "refresh_123"

            # Verify request included PKCE
            request_data = mock_post.call_args[1]["data"]
            assert request_data["code_verifier"] == "code_verifier"

    def test_exchange_code_for_token_failure(self, authenticator):
        """Test code exchange failure."""
        with patch('httpx.post') as mock_post:
            import httpx
            mock_post.side_effect = httpx.HTTPError("Invalid code")

            with pytest.raises(RuntimeError, match="Failed to exchange code for token"):
                authenticator._exchange_code_for_token(
                    "invalid_code",
                    "code_verifier",
                    "http://localhost:8080/callback"
                )


class TestIntegration:
    """Integration tests for authentication flows."""

    def test_full_local_auth_flow(self, authenticator):
        """Test complete local authentication workflow."""
        # Login
        result = authenticator.local_login("user@example.com", "secure_password")
        assert result["user_id"] == "user@example.com"

        # Get current token
        token = authenticator.get_current_token()
        assert token is not None
        assert token["user_id"] == "user@example.com"

        # Logout
        authenticator.logout()

        # Token should be cleared
        token = authenticator.get_current_token()
        assert token is None

    @patch('webbrowser.open')
    @patch('src.cli.auth.CLIAuthenticator._receive_authorization_code')
    @patch('httpx.post')
    def test_full_oauth_flow(
        self,
        mock_httpx_post,
        mock_receive_code,
        mock_browser_open,
        authenticator
    ):
        """Test complete OAuth authentication workflow."""
        # Mock OAuth responses
        mock_receive_code.return_value = "auth_code"
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "access_token": "access_token",
            "refresh_token": "refresh_token",
            "expires_in": 3600
        }
        mock_response.raise_for_status = MagicMock()
        mock_httpx_post.return_value = mock_response

        # OAuth login
        result = authenticator.oauth_login()
        assert result["access_token"] == "access_token"

        # Get current token
        token = authenticator.get_current_token()
        assert token is not None
        assert token["access_token"] == "access_token"

        # Logout
        authenticator.logout()
        token = authenticator.get_current_token()
        assert token is None
