"""MCP Server Authentication Module.

This module implements OAuth 2.1 authentication with PKCE (Proof Key for Code Exchange)
for the AI Co-Scientist MCP server.

OAuth 2.1 with PKCE provides secure authentication without requiring client secrets,
making it suitable for public clients like CLI tools and desktop applications.

Key Features:
- PKCE code verifier/challenge generation (RFC 7636)
- Authorization URL creation
- Token exchange with code verifier validation
- JWT token validation with JWKS
- Token refresh with rotation
"""

import secrets
import hashlib
import base64
from typing import Optional, Dict, Any
from urllib.parse import urlencode
from dataclasses import dataclass
from datetime import datetime, timedelta

import httpx
import jwt
from jwt import PyJWKClient


@dataclass
class PKCEParams:
    """PKCE parameters for OAuth 2.1 flow."""

    code_verifier: str
    code_challenge: str
    code_challenge_method: str = "S256"  # SHA-256


@dataclass
class AuthorizationRequest:
    """Authorization request with PKCE."""

    authorization_url: str
    state: str
    code_verifier: str  # Store for token exchange


@dataclass
class TokenResponse:
    """OAuth token response."""

    access_token: str
    token_type: str
    expires_in: int
    refresh_token: Optional[str] = None
    scope: Optional[str] = None


@dataclass
class TokenPayload:
    """Decoded JWT token payload."""

    user_id: str
    scopes: list[str]
    email: Optional[str]
    expires_at: int


class MCPAuthenticator:
    """OAuth 2.1 authenticator with PKCE for MCP server.

    This class implements the OAuth 2.1 authorization code flow with PKCE,
    providing secure authentication without client secrets.

    Example:
        >>> auth = MCPAuthenticator(
        ...     auth_url="https://auth.example.com/authorize",
        ...     token_url="https://auth.example.com/token",
        ...     jwks_url="https://auth.example.com/.well-known/jwks.json",
        ...     client_id="my-client",
        ...     audience="https://api.example.com",
        ...     issuer="https://auth.example.com"
        ... )
        >>>
        >>> # Start authorization
        >>> auth_request = auth.create_authorization_url(
        ...     redirect_uri="http://localhost:8080/callback",
        ...     scopes=["research:read", "research:write"]
        ... )
        >>>
        >>> # User authorizes in browser, receives code
        >>> tokens = await auth.exchange_code_for_token(
        ...     code="authorization_code",
        ...     code_verifier=auth_request.code_verifier,
        ...     redirect_uri="http://localhost:8080/callback"
        ... )
        >>>
        >>> # Validate token
        >>> payload = auth.validate_token(tokens.access_token)
    """

    def __init__(
        self,
        auth_url: str,
        token_url: str,
        jwks_url: str,
        client_id: str,
        audience: str,
        issuer: str,
        pkce_required: bool = True,
        refresh_token_rotation: bool = True
    ):
        """Initialize OAuth 2.1 authenticator.

        Args:
            auth_url: Authorization endpoint URL
            token_url: Token endpoint URL
            jwks_url: JSON Web Key Set endpoint URL
            client_id: OAuth client ID
            audience: Expected token audience (API identifier)
            issuer: Expected token issuer
            pkce_required: Whether PKCE is required (should always be True for OAuth 2.1)
            refresh_token_rotation: Whether to rotate refresh tokens
        """
        self.auth_url = auth_url
        self.token_url = token_url
        self.jwks_url = jwks_url
        self.client_id = client_id
        self.audience = audience
        self.issuer = issuer
        self.pkce_required = pkce_required
        self.refresh_token_rotation = refresh_token_rotation

        # Initialize JWKS client for token validation
        self.jwks_client = PyJWKClient(jwks_url)

    @staticmethod
    def generate_pkce_params() -> PKCEParams:
        """Generate PKCE code verifier and challenge.

        Following RFC 7636:
        - code_verifier: High-entropy cryptographic random string (43-128 chars)
        - code_challenge: Base64URL(SHA256(code_verifier))

        Returns:
            PKCEParams with verifier and challenge
        """
        # Generate code verifier (43-128 characters)
        # Using 32 random bytes -> 43 base64url chars
        code_verifier_bytes = secrets.token_bytes(32)
        code_verifier = base64.urlsafe_b64encode(code_verifier_bytes).decode('utf-8').rstrip('=')

        # Generate code challenge: SHA256(verifier)
        challenge_bytes = hashlib.sha256(code_verifier.encode('utf-8')).digest()
        code_challenge = base64.urlsafe_b64encode(challenge_bytes).decode('utf-8').rstrip('=')

        return PKCEParams(
            code_verifier=code_verifier,
            code_challenge=code_challenge,
            code_challenge_method="S256"
        )

    def create_authorization_url(
        self,
        redirect_uri: str,
        scopes: list[str],
        state: Optional[str] = None
    ) -> AuthorizationRequest:
        """Create authorization URL with PKCE parameters.

        This generates a URL that the user's browser should be redirected to
        for authentication and authorization.

        Args:
            redirect_uri: URI to redirect to after authorization
            scopes: List of OAuth scopes to request
            state: Optional state parameter (generated if not provided)

        Returns:
            AuthorizationRequest with URL and parameters
        """
        # Generate PKCE parameters
        pkce = self.generate_pkce_params()

        # Generate state for CSRF protection
        if state is None:
            state = secrets.token_urlsafe(32)

        # Build authorization URL
        params = {
            "client_id": self.client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": " ".join(scopes),
            "code_challenge": pkce.code_challenge,
            "code_challenge_method": pkce.code_challenge_method,
            "state": state
        }

        authorization_url = f"{self.auth_url}?{urlencode(params)}"

        return AuthorizationRequest(
            authorization_url=authorization_url,
            state=state,
            code_verifier=pkce.code_verifier
        )

    async def exchange_code_for_token(
        self,
        code: str,
        code_verifier: str,
        redirect_uri: str
    ) -> TokenResponse:
        """Exchange authorization code for access token.

        This method exchanges the authorization code received from the
        authorization endpoint for an access token, using the PKCE code
        verifier for validation.

        Args:
            code: Authorization code from authorization endpoint
            code_verifier: PKCE code verifier (from create_authorization_url)
            redirect_uri: Same redirect URI used in authorization request

        Returns:
            TokenResponse with access_token and optional refresh_token

        Raises:
            httpx.HTTPStatusError: If token exchange fails
        """
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.token_url,
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": redirect_uri,
                    "client_id": self.client_id,
                    "code_verifier": code_verifier  # PKCE verification
                },
                headers={
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            )

            response.raise_for_status()
            data = response.json()

            return TokenResponse(
                access_token=data["access_token"],
                token_type=data.get("token_type", "Bearer"),
                expires_in=data.get("expires_in", 3600),
                refresh_token=data.get("refresh_token"),
                scope=data.get("scope")
            )

    async def refresh_access_token(
        self,
        refresh_token: str
    ) -> TokenResponse:
        """Refresh access token using refresh token.

        Args:
            refresh_token: Refresh token from previous token response

        Returns:
            TokenResponse with new access_token and possibly rotated refresh_token

        Raises:
            httpx.HTTPStatusError: If token refresh fails
        """
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.token_url,
                data={
                    "grant_type": "refresh_token",
                    "refresh_token": refresh_token,
                    "client_id": self.client_id
                },
                headers={
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            )

            response.raise_for_status()
            data = response.json()

            return TokenResponse(
                access_token=data["access_token"],
                token_type=data.get("token_type", "Bearer"),
                expires_in=data.get("expires_in", 3600),
                refresh_token=data.get("refresh_token", refresh_token),  # May rotate
                scope=data.get("scope")
            )

    def validate_token(self, access_token: str) -> TokenPayload:
        """Validate JWT access token and return payload.

        This method:
        1. Fetches signing key from JWKS endpoint
        2. Verifies JWT signature
        3. Validates expiration, audience, issuer
        4. Returns decoded payload

        Args:
            access_token: JWT access token to validate

        Returns:
            TokenPayload with user_id, scopes, email, expires_at

        Raises:
            jwt.InvalidTokenError: If token is invalid
            jwt.ExpiredSignatureError: If token is expired
        """
        # Get signing key from JWKS endpoint
        signing_key = self.jwks_client.get_signing_key_from_jwt(access_token)

        # Decode and validate
        payload = jwt.decode(
            access_token,
            signing_key.key,
            algorithms=["RS256"],
            audience=self.audience,
            issuer=self.issuer,
            options={
                "verify_signature": True,
                "verify_exp": True,  # Check expiration
                "verify_aud": True,  # Check audience
                "verify_iss": True   # Check issuer
            }
        )

        # Extract scopes
        scopes = []
        if "scope" in payload:
            scopes = payload["scope"].split() if isinstance(payload["scope"], str) else payload["scope"]

        return TokenPayload(
            user_id=payload["sub"],
            scopes=scopes,
            email=payload.get("email"),
            expires_at=payload["exp"]
        )

    def has_scope(self, user_scopes: list[str], required_scope: str) -> bool:
        """Check if user has required scope.

        This implements hierarchical scope checking where some scopes
        imply others (e.g., 'admin' implies all other scopes).

        Args:
            user_scopes: List of scopes the user has
            required_scope: Scope required for operation

        Returns:
            True if user has required scope (directly or through implication)
        """
        # Direct match
        if required_scope in user_scopes:
            return True

        # Check for admin scope (implies all others)
        if "admin" in user_scopes:
            return True

        # Check implied scopes
        scope_implications = {
            "research:write": ["research:read"],
            "hypotheses:generate": ["research:read", "hypotheses:read"],
            "hypotheses:evolve": ["hypotheses:read"],
            "reviews:write": ["reviews:read", "hypotheses:read"]
        }

        for user_scope in user_scopes:
            if user_scope in scope_implications:
                implied = scope_implications[user_scope]
                if required_scope in implied:
                    return True

        return False
