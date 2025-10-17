"""MCP Server Rate Limiting Module.

This module implements token bucket rate limiting for the AI Co-Scientist MCP server.

The token bucket algorithm provides:
- Smooth rate limiting with burst allowance
- Per-user rate limits
- Automatic token refill over time
- Configurable rates and burst sizes

Key Features:
- Token bucket algorithm (RFC 6585)
- Per-user rate limiting
- Automatic token refill
- Configurable burst sizes
- Thread-safe operations
"""

import asyncio
import math
from datetime import datetime
from typing import Dict, Tuple
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class RateLimitResult:
    """Result of rate limit check."""

    allowed: bool
    retry_after: int  # Seconds to wait before retrying
    remaining: float  # Remaining tokens
    reset_at: datetime  # When bucket will be full


class TokenBucketRateLimiter:
    """Token bucket rate limiter for MCP server.

    The token bucket algorithm allows requests up to a burst size,
    then refills tokens at a steady rate. This provides:
    - Burst tolerance (burst_size tokens available immediately)
    - Steady-state limit (rate tokens per second)
    - Gradual recovery (tokens refill continuously)

    Example:
        >>> limiter = TokenBucketRateLimiter(
        ...     requests_per_minute=60,
        ...     burst_size=10
        ... )
        >>>
        >>> # Check if request is allowed
        >>> result = await limiter.check_rate_limit("user123")
        >>> if result.allowed:
        ...     # Process request
        ...     pass
        >>> else:
        ...     # Rate limited
        ...     print(f"Retry after {result.retry_after} seconds")

    Implementation Details:
    - Tokens refill continuously based on elapsed time
    - Each request consumes 1 token
    - If tokens >= 1.0, request is allowed
    - Bucket cannot exceed burst_size tokens
    - Per-user buckets maintained in memory
    """

    def __init__(
        self,
        requests_per_minute: int = 60,
        burst_size: int = 10
    ):
        """Initialize rate limiter.

        Args:
            requests_per_minute: Maximum requests per minute (steady-state rate)
            burst_size: Maximum burst of requests (bucket capacity)
        """
        self.rate = requests_per_minute / 60.0  # Convert to requests per second
        self.burst_size = burst_size

        # Per-user buckets: {user_id: (tokens, last_update)}
        self.buckets: Dict[str, Tuple[float, datetime]] = defaultdict(
            lambda: (burst_size, datetime.utcnow())
        )

        # Lock for thread-safe operations
        self.lock = asyncio.Lock()

    async def check_rate_limit(self, user_id: str, cost: float = 1.0) -> RateLimitResult:
        """Check if request is allowed under rate limit.

        This method:
        1. Calculates tokens to add based on elapsed time
        2. Refills bucket up to burst_size
        3. Checks if enough tokens available
        4. Consumes tokens if allowed
        5. Returns result with retry_after if denied

        Args:
            user_id: User identifier for rate limiting
            cost: Token cost of this request (default: 1.0)

        Returns:
            RateLimitResult with allowed status and retry information
        """
        async with self.lock:
            now = datetime.utcnow()
            tokens, last_update = self.buckets[user_id]

            # Calculate tokens to add based on elapsed time
            elapsed = (now - last_update).total_seconds()
            tokens_to_add = elapsed * self.rate

            # Refill bucket (cap at burst_size)
            tokens = min(self.burst_size, tokens + tokens_to_add)

            # Check if enough tokens available
            if tokens >= cost:
                # Allow request - consume tokens
                tokens -= cost
                self.buckets[user_id] = (tokens, now)

                # Calculate when bucket will be full
                seconds_to_full = (self.burst_size - tokens) / self.rate
                reset_at = datetime.utcnow().replace(microsecond=0)
                reset_at = reset_at.replace(second=int(reset_at.second + seconds_to_full))

                return RateLimitResult(
                    allowed=True,
                    retry_after=0,
                    remaining=tokens,
                    reset_at=reset_at
                )
            else:
                # Rate limited - calculate retry time
                tokens_needed = cost - tokens
                # Use ceil to ensure at least 1 second when rate limited
                retry_after = max(1, math.ceil(tokens_needed / self.rate))

                # Calculate when bucket will be full
                seconds_to_full = (self.burst_size - tokens) / self.rate
                reset_at = datetime.utcnow().replace(microsecond=0)
                reset_at = reset_at.replace(second=int(reset_at.second + seconds_to_full))

                return RateLimitResult(
                    allowed=False,
                    retry_after=retry_after,
                    remaining=tokens,
                    reset_at=reset_at
                )

    async def reset_user_limit(self, user_id: str):
        """Reset rate limit for a user (admin operation).

        Args:
            user_id: User identifier to reset
        """
        async with self.lock:
            self.buckets[user_id] = (self.burst_size, datetime.utcnow())

    async def get_user_status(self, user_id: str) -> Dict[str, any]:
        """Get current rate limit status for a user.

        Args:
            user_id: User identifier

        Returns:
            dict: Status with remaining tokens, reset time, etc.
        """
        async with self.lock:
            now = datetime.utcnow()
            tokens, last_update = self.buckets[user_id]

            # Calculate current tokens
            elapsed = (now - last_update).total_seconds()
            tokens_to_add = elapsed * self.rate
            current_tokens = min(self.burst_size, tokens + tokens_to_add)

            # Calculate reset time
            seconds_to_full = (self.burst_size - current_tokens) / self.rate
            reset_at = datetime.utcnow().replace(microsecond=0)
            reset_at = reset_at.replace(second=int(reset_at.second + seconds_to_full))

            return {
                "user_id": user_id,
                "remaining_tokens": current_tokens,
                "burst_size": self.burst_size,
                "rate_per_second": self.rate,
                "rate_per_minute": self.rate * 60,
                "reset_at": reset_at.isoformat(),
                "is_rate_limited": current_tokens < 1.0
            }

    async def cleanup_old_buckets(self, max_age_hours: int = 24):
        """Clean up buckets for inactive users.

        This prevents memory leaks by removing buckets that haven't
        been accessed in max_age_hours.

        Args:
            max_age_hours: Maximum age in hours before cleanup
        """
        async with self.lock:
            now = datetime.utcnow()
            max_age_seconds = max_age_hours * 3600

            # Find old buckets
            old_users = []
            for user_id, (tokens, last_update) in self.buckets.items():
                age = (now - last_update).total_seconds()
                if age > max_age_seconds:
                    old_users.append(user_id)

            # Remove old buckets
            for user_id in old_users:
                del self.buckets[user_id]

            return len(old_users)


class RateLimitExceededError(Exception):
    """Exception raised when rate limit is exceeded."""

    def __init__(self, retry_after: int, remaining: float):
        """Initialize rate limit error.

        Args:
            retry_after: Seconds to wait before retrying
            remaining: Remaining tokens in bucket
        """
        self.retry_after = retry_after
        self.remaining = remaining
        super().__init__(
            f"Rate limit exceeded. Retry after {retry_after} seconds. "
            f"Remaining tokens: {remaining:.2f}"
        )
