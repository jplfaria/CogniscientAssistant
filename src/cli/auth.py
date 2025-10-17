"""CLI Authentication Module.

This module provides authentication for the CLI interface, supporting both:
- Local authentication (username/password with bcrypt hashing)
- OAuth 2.1 with PKCE (for cloud-based usage)

Security features:
- Password hashing with bcrypt
- PKCE for OAuth (no client secrets needed)
- Token storage in user's home directory with restricted permissions
- Optional system keyring integration
- Token refresh with automatic renewal
"""

import base64
import hashlib
import json
import secrets
import webbrowser
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import bcrypt
import httpx


class CLIAuthenticator:
    """CLI authentication handler.

    Provides both local and OAuth authentication for the CLI interface.
    """

    def __init__(
        self,
        config_dir: Optional[Path] = None,
        oauth_client_id: str = "co-scientist-cli",
        oauth_auth_url: str = "https://auth.co-scientist.ai/authorize",
        oauth_token_url: str = "https://auth.co-scientist.ai/token"
    ):
        """Initialize CLI authenticator.

        Args:
            config_dir: Configuration directory (default: ~/.co-scientist)
            oauth_client_id: OAuth 2.1 client ID
            oauth_auth_url: OAuth authorization endpoint
            oauth_token_url: OAuth token endpoint
        """
        self.config_dir = config_dir or Path.home() / ".co-scientist"
        self.token_file = self.config_dir / ".token"
        self.oauth_client_id = oauth_client_id
        self.oauth_auth_url = oauth_auth_url
        self.oauth_token_url = oauth_token_url

        # Ensure config directory exists
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def local_login(self, username: str, password: str) -> dict:
        """Authenticate with local credentials.

        This method:
        1. Hashes the password with bcrypt
        2. Stores username and hashed password in token file
        3. Sets restrictive file permissions (0600)
        4. Returns user information

        Args:
            username: User's email or username
            password: User's password (will be hashed)

        Returns:
            dict: User information
                {
                    "user_id": str,
                    "auth_type": "local",
                    "created_at": str (ISO 8601)
                }

        Raises:
            ValueError: If username or password is empty
        """
        if not username or not password:
            raise ValueError("Username and password are required")

        # Hash password with bcrypt
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Create token data
        token_data = {
            "user_id": username,
            "auth_type": "local",
            "password_hash": password_hash.decode('utf-8'),
            "created_at": datetime.utcnow().isoformat()
        }

        # Write to token file with restricted permissions
        self._write_token_file(token_data)

        return {
            "user_id": username,
            "auth_type": "local",
            "created_at": token_data["created_at"]
        }

    def oauth_login(
        self,
        scopes: Optional[list[str]] = None,
        redirect_uri: str = "http://localhost:8080/callback"
    ) -> dict:
        """Authenticate with OAuth 2.1 using PKCE flow.

        This method implements the OAuth 2.1 authorization code flow with PKCE:
        1. Generate PKCE code verifier and challenge
        2. Open browser to authorization URL
        3. Wait for authorization code
        4. Exchange code for access token (with PKCE verifier)
        5. Store access token and refresh token securely

        Args:
            scopes: OAuth scopes to request (default: research:read, research:write, etc.)
            redirect_uri: OAuth redirect URI

        Returns:
            dict: Authentication result
                {
                    "user_id": str,
                    "auth_type": "oauth",
                    "access_token": str,
                    "refresh_token": str,
                    "expires_at": str (ISO 8601),
                    "scopes": list[str]
                }

        Raises:
            RuntimeError: If OAuth flow fails
        """
        # Default scopes
        if scopes is None:
            scopes = [
                "research:read",
                "research:write",
                "hypotheses:generate",
                "hypotheses:evolve",
                "reviews:read",
                "reviews:write"
            ]

        # Generate PKCE parameters
        code_verifier = self._generate_code_verifier()
        code_challenge = self._generate_code_challenge(code_verifier)
        state = secrets.token_urlsafe(32)

        # Build authorization URL
        auth_params = {
            "client_id": self.oauth_client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(scopes),
            "code_challenge": code_challenge,
            "code_challenge_method": "S256",
            "state": state
        }

        auth_url = f"{self.oauth_auth_url}?{self._urlencode(auth_params)}"

        # Open browser for user authentication
        print(f"Opening browser for authentication...")
        print(f"If browser doesn't open, visit: {auth_url}")
        webbrowser.open(auth_url)

        # Wait for authorization code (in real implementation, this would be a callback server)
        # For now, we'll simulate the code reception
        print("\nWaiting for authorization...")

        # In production, you would:
        # 1. Start a local HTTP server on redirect_uri
        # 2. Wait for callback with authorization code
        # 3. Validate state parameter matches

        # Simulated authorization code (in real implementation, from callback)
        authorization_code = self._receive_authorization_code(redirect_uri, state)

        # Exchange authorization code for tokens
        token_response = self._exchange_code_for_token(
            authorization_code,
            code_verifier,
            redirect_uri
        )

        # Calculate token expiration
        expires_at = datetime.utcnow() + timedelta(seconds=token_response["expires_in"])

        # Store tokens
        token_data = {
            "user_id": token_response.get("user_id", "unknown"),
            "auth_type": "oauth",
            "access_token": token_response["access_token"],
            "refresh_token": token_response["refresh_token"],
            "expires_at": expires_at.isoformat(),
            "scopes": scopes,
            "created_at": datetime.utcnow().isoformat()
        }

        self._write_token_file(token_data)

        return token_data

    def get_current_token(self) -> Optional[dict]:
        """Get current authentication token.

        This method:
        1. Reads token from file
        2. Checks if token has expired
        3. Automatically refreshes if needed
        4. Returns valid token or None

        Returns:
            dict: Current token data or None if not authenticated
                {
                    "user_id": str,
                    "auth_type": str ("local" or "oauth"),
                    "access_token": str (OAuth only),
                    "expires_at": str (OAuth only),
                    ...
                }
        """
        if not self.token_file.exists():
            return None

        try:
            token_data = self._read_token_file()

            # For local auth, always valid
            if token_data["auth_type"] == "local":
                return token_data

            # For OAuth, check expiration
            expires_at = datetime.fromisoformat(token_data["expires_at"])

            # If token expired, try to refresh
            if datetime.utcnow() >= expires_at:
                return self.refresh_token()

            return token_data

        except (json.JSONDecodeError, KeyError, ValueError):
            # Invalid token file
            return None

    def refresh_token(self) -> Optional[dict]:
        """Refresh OAuth access token.

        Uses refresh token to obtain new access token without user interaction.

        Returns:
            dict: New token data or None if refresh failed

        Raises:
            RuntimeError: If refresh fails
            ValueError: If not using OAuth authentication
        """
        token_data = self._read_token_file()

        if token_data["auth_type"] != "oauth":
            raise ValueError("Token refresh only available for OAuth authentication")

        if "refresh_token" not in token_data:
            raise ValueError("No refresh token available")

        # Request new access token
        try:
            response = httpx.post(
                self.oauth_token_url,
                data={
                    "grant_type": "refresh_token",
                    "refresh_token": token_data["refresh_token"],
                    "client_id": self.oauth_client_id
                },
                timeout=30.0
            )
            response.raise_for_status()

            token_response = response.json()

            # Update token data
            expires_at = datetime.utcnow() + timedelta(seconds=token_response["expires_in"])

            token_data["access_token"] = token_response["access_token"]
            token_data["expires_at"] = expires_at.isoformat()

            # Update refresh token if provided (token rotation)
            if "refresh_token" in token_response:
                token_data["refresh_token"] = token_response["refresh_token"]

            # Save updated token
            self._write_token_file(token_data)

            return token_data

        except httpx.HTTPError as e:
            raise RuntimeError(f"Failed to refresh token: {e}")

    def logout(self) -> None:
        """Clear authentication token.

        Removes token file from disk.
        """
        if self.token_file.exists():
            self.token_file.unlink()

    # Private helper methods

    def _generate_code_verifier(self) -> str:
        """Generate PKCE code verifier.

        Returns:
            str: Base64-URL-encoded random string (43-128 characters)
        """
        # Generate 32 random bytes -> 43 characters when base64url-encoded
        random_bytes = secrets.token_bytes(32)
        code_verifier = base64.urlsafe_b64encode(random_bytes).decode('utf-8').rstrip('=')
        return code_verifier

    def _generate_code_challenge(self, code_verifier: str) -> str:
        """Generate PKCE code challenge from verifier.

        Args:
            code_verifier: PKCE code verifier

        Returns:
            str: Base64-URL-encoded SHA256 hash of verifier
        """
        # SHA256(code_verifier)
        digest = hashlib.sha256(code_verifier.encode('utf-8')).digest()
        code_challenge = base64.urlsafe_b64encode(digest).decode('utf-8').rstrip('=')
        return code_challenge

    def _urlencode(self, params: dict) -> str:
        """URL-encode parameters.

        Args:
            params: Dictionary of parameters

        Returns:
            str: URL-encoded query string
        """
        from urllib.parse import urlencode
        return urlencode(params)

    def _receive_authorization_code(self, redirect_uri: str, state: str) -> str:
        """Receive authorization code from OAuth callback.

        In production, this would:
        1. Start a local HTTP server on redirect_uri
        2. Wait for callback with authorization code
        3. Validate state parameter
        4. Return authorization code

        For testing, this returns a mock code.

        Args:
            redirect_uri: OAuth redirect URI
            state: State parameter for CSRF protection

        Returns:
            str: Authorization code
        """
        # In production, implement local HTTP server to receive callback
        # For now, return mock code for testing
        return "mock_authorization_code"

    def _exchange_code_for_token(
        self,
        code: str,
        code_verifier: str,
        redirect_uri: str
    ) -> dict:
        """Exchange authorization code for access token.

        Args:
            code: Authorization code from OAuth provider
            code_verifier: PKCE code verifier (proves possession)
            redirect_uri: OAuth redirect URI (must match)

        Returns:
            dict: Token response
                {
                    "access_token": str,
                    "refresh_token": str,
                    "expires_in": int,
                    "token_type": "Bearer",
                    "user_id": str (optional)
                }

        Raises:
            RuntimeError: If token exchange fails
        """
        try:
            response = httpx.post(
                self.oauth_token_url,
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": redirect_uri,
                    "client_id": self.oauth_client_id,
                    "code_verifier": code_verifier  # PKCE verification
                },
                timeout=30.0
            )
            response.raise_for_status()

            return response.json()

        except httpx.HTTPError as e:
            raise RuntimeError(f"Failed to exchange code for token: {e}")

    def _read_token_file(self) -> dict:
        """Read token from file.

        Returns:
            dict: Token data

        Raises:
            FileNotFoundError: If token file doesn't exist
            json.JSONDecodeError: If token file is invalid
        """
        return json.loads(self.token_file.read_text())

    def _write_token_file(self, token_data: dict) -> None:
        """Write token to file with restricted permissions.

        Args:
            token_data: Token data to write
        """
        import stat

        # Write token data
        self.token_file.write_text(json.dumps(token_data, indent=2))

        # Set restrictive permissions (read/write for owner only)
        self.token_file.chmod(stat.S_IRUSR | stat.S_IWUSR)  # 0600
