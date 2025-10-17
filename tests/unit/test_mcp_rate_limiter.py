"""Unit tests for MCP rate limiter.

Tests cover:
- Token bucket algorithm
- Rate limiting per user
- Token refill over time
- Burst allowance
- Cleanup of old buckets
"""

import pytest
import asyncio
from datetime import datetime, timedelta
from unittest.mock import patch

from src.mcp.rate_limiter import (
    TokenBucketRateLimiter,
    RateLimitResult,
    RateLimitExceededError
)


class TestTokenBucketBasics:
    """Test basic token bucket functionality."""

    @pytest.mark.asyncio
    async def test_initial_burst_allowed(self):
        """Test that initial requests up to burst_size are allowed."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Should allow burst_size requests immediately
        for i in range(10):
            result = await limiter.check_rate_limit("user1")
            assert result.allowed is True, f"Request {i+1} should be allowed"

    @pytest.mark.asyncio
    async def test_burst_exceeded_rate_limited(self):
        """Test that requests beyond burst_size are rate limited."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=5
        )

        # Use up burst
        for _ in range(5):
            result = await limiter.check_rate_limit("user1")
            assert result.allowed is True

        # Next request should be rate limited
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is False
        assert result.retry_after > 0

    @pytest.mark.asyncio
    async def test_per_user_isolation(self):
        """Test that rate limits are per-user."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=5
        )

        # User1 exhausts their burst
        for _ in range(5):
            result = await limiter.check_rate_limit("user1")
            assert result.allowed is True

        # User1 is rate limited
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is False

        # User2 still has full burst available
        result = await limiter.check_rate_limit("user2")
        assert result.allowed is True


class TestTokenRefill:
    """Test token refill over time."""

    @pytest.mark.asyncio
    async def test_tokens_refill_over_time(self):
        """Test that tokens refill based on elapsed time."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,  # 1 request per second
            burst_size=5
        )

        # Use up burst
        for _ in range(5):
            await limiter.check_rate_limit("user1")

        # Simulate 2 seconds passing by directly manipulating bucket
        async with limiter.lock:
            tokens, last_update = limiter.buckets["user1"]
            limiter.buckets["user1"] = (tokens, last_update - timedelta(seconds=2))

        # Should have ~2 tokens refilled (2 seconds * 1 token/second)
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is True  # First refilled token

        result = await limiter.check_rate_limit("user1")
        assert result.allowed is True  # Second refilled token

        # Third should be denied (not enough time passed)
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is False

    @pytest.mark.asyncio
    async def test_bucket_caps_at_burst_size(self):
        """Test that bucket doesn't exceed burst_size."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=5
        )

        # Simulate 1 hour passing (way more than needed to fill bucket)
        async with limiter.lock:
            limiter.buckets["user1"] = (0, datetime.utcnow() - timedelta(hours=1))

        # Should only have burst_size tokens, not 3600
        for i in range(5):
            result = await limiter.check_rate_limit("user1")
            assert result.allowed is True, f"Request {i+1} should be allowed"

        # 6th request should be denied
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is False


class TestRateLimitResult:
    """Test RateLimitResult fields."""

    @pytest.mark.asyncio
    async def test_allowed_result_fields(self):
        """Test that allowed result has correct fields."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        result = await limiter.check_rate_limit("user1")

        assert isinstance(result, RateLimitResult)
        assert result.allowed is True
        assert result.retry_after == 0
        assert result.remaining > 0
        assert isinstance(result.reset_at, datetime)

    @pytest.mark.asyncio
    async def test_denied_result_fields(self):
        """Test that denied result has correct retry_after."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,  # 1 per second
            burst_size=2  # Use 2 to avoid race conditions
        )

        # Use up burst - make 3 requests rapidly
        await limiter.check_rate_limit("user1")
        await limiter.check_rate_limit("user1")

        # Third request should be denied (only 2 tokens available)
        result = await limiter.check_rate_limit("user1")

        assert result.allowed is False
        assert result.retry_after >= 1  # Should need ~1 second
        assert result.remaining < 1.0
        assert isinstance(result.reset_at, datetime)

    @pytest.mark.asyncio
    async def test_remaining_tokens_decreases(self):
        """Test that remaining tokens decrease with each request."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        result1 = await limiter.check_rate_limit("user1")
        result2 = await limiter.check_rate_limit("user1")
        result3 = await limiter.check_rate_limit("user1")

        assert result1.remaining > result2.remaining
        assert result2.remaining > result3.remaining


class TestCustomCost:
    """Test requests with custom token costs."""

    @pytest.mark.asyncio
    async def test_custom_cost_request(self):
        """Test that custom cost consumes correct tokens."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Request with cost=5
        result = await limiter.check_rate_limit("user1", cost=5.0)
        assert result.allowed is True
        assert result.remaining < 6.0  # Should have ~5 tokens left

    @pytest.mark.asyncio
    async def test_custom_cost_exceeds_remaining(self):
        """Test that high-cost request is denied if insufficient tokens."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Use 8 tokens
        await limiter.check_rate_limit("user1", cost=8.0)

        # Request 5 more (only 2 remaining)
        result = await limiter.check_rate_limit("user1", cost=5.0)
        assert result.allowed is False


class TestUserStatus:
    """Test get_user_status method."""

    @pytest.mark.asyncio
    async def test_get_user_status_initial(self):
        """Test status for user who hasn't made requests."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        status = await limiter.get_user_status("new_user")

        assert status["user_id"] == "new_user"
        # Allow small tolerance due to time passing
        assert status["remaining_tokens"] >= 9.99
        assert status["remaining_tokens"] <= 10.0
        assert status["burst_size"] == 10
        assert status["rate_per_second"] == 1.0
        assert status["rate_per_minute"] == 60
        assert status["is_rate_limited"] is False

    @pytest.mark.asyncio
    async def test_get_user_status_after_requests(self):
        """Test status after making requests."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Make 3 requests
        for _ in range(3):
            await limiter.check_rate_limit("user1")

        status = await limiter.get_user_status("user1")

        assert status["remaining_tokens"] < 8.0  # Should have ~7 tokens
        assert status["is_rate_limited"] is False

    @pytest.mark.asyncio
    async def test_get_user_status_rate_limited(self):
        """Test status when rate limited."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=5
        )

        # Exhaust burst
        for _ in range(5):
            await limiter.check_rate_limit("user1")

        status = await limiter.get_user_status("user1")

        assert status["remaining_tokens"] < 1.0
        assert status["is_rate_limited"] is True


class TestResetUserLimit:
    """Test reset_user_limit method."""

    @pytest.mark.asyncio
    async def test_reset_refills_bucket(self):
        """Test that reset refills bucket to burst_size."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Use up burst
        for _ in range(10):
            await limiter.check_rate_limit("user1")

        # User is rate limited
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is False

        # Reset user
        await limiter.reset_user_limit("user1")

        # Should have full burst again
        result = await limiter.check_rate_limit("user1")
        assert result.allowed is True
        assert result.remaining > 8.0


class TestCleanupOldBuckets:
    """Test cleanup_old_buckets method."""

    @pytest.mark.asyncio
    async def test_cleanup_removes_old_buckets(self):
        """Test that old buckets are removed."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Create buckets for 3 users
        await limiter.check_rate_limit("user1")
        await limiter.check_rate_limit("user2")
        await limiter.check_rate_limit("user3")

        # Simulate user1 and user2 being inactive for 25 hours
        async with limiter.lock:
            tokens, _ = limiter.buckets["user1"]
            limiter.buckets["user1"] = (tokens, datetime.utcnow() - timedelta(hours=25))
            tokens, _ = limiter.buckets["user2"]
            limiter.buckets["user2"] = (tokens, datetime.utcnow() - timedelta(hours=25))

        # Cleanup buckets older than 24 hours
        removed = await limiter.cleanup_old_buckets(max_age_hours=24)

        assert removed == 2  # user1 and user2 removed
        assert "user3" in limiter.buckets
        assert "user1" not in limiter.buckets
        assert "user2" not in limiter.buckets

    @pytest.mark.asyncio
    async def test_cleanup_preserves_recent_buckets(self):
        """Test that recent buckets are preserved."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Create bucket
        await limiter.check_rate_limit("active_user")

        # Cleanup
        removed = await limiter.cleanup_old_buckets(max_age_hours=24)

        assert removed == 0
        assert "active_user" in limiter.buckets


class TestConcurrency:
    """Test thread-safety and concurrent access."""

    @pytest.mark.asyncio
    async def test_concurrent_requests_same_user(self):
        """Test that concurrent requests for same user are handled correctly."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Make 5 concurrent requests
        tasks = [limiter.check_rate_limit("user1") for _ in range(5)]
        results = await asyncio.gather(*tasks)

        # All should be allowed (within burst)
        assert all(r.allowed for r in results)

    @pytest.mark.asyncio
    async def test_concurrent_requests_different_users(self):
        """Test that concurrent requests for different users are isolated."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=5
        )

        # Make concurrent requests for 3 users
        tasks = []
        for user_id in ["user1", "user2", "user3"]:
            for _ in range(5):  # Each user makes 5 requests
                tasks.append(limiter.check_rate_limit(user_id))

        results = await asyncio.gather(*tasks)

        # All should be allowed (each user has their own bucket)
        assert all(r.allowed for r in results)


class TestRateLimitExceededError:
    """Test RateLimitExceededError exception."""

    def test_error_message_format(self):
        """Test that error message is properly formatted."""
        error = RateLimitExceededError(retry_after=30, remaining=0.5)

        assert "30 seconds" in str(error)
        assert "0.50" in str(error)
        assert error.retry_after == 30
        assert error.remaining == 0.5


class TestEdgeCases:
    """Test edge cases and boundary conditions."""

    @pytest.mark.asyncio
    async def test_zero_burst_size(self):
        """Test behavior with zero burst size."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=0
        )

        result = await limiter.check_rate_limit("user1")
        # With 0 burst, all requests should be rate limited
        assert result.allowed is False

    @pytest.mark.asyncio
    async def test_very_high_rate(self):
        """Test with very high rate limit."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=6000,  # 100 per second
            burst_size=1000
        )

        # Should easily handle 100 requests
        for _ in range(100):
            result = await limiter.check_rate_limit("user1")
            assert result.allowed is True

    @pytest.mark.asyncio
    async def test_fractional_tokens(self):
        """Test that fractional tokens work correctly."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=10
        )

        # Make request with cost 0.5
        result = await limiter.check_rate_limit("user1", cost=0.5)
        assert result.allowed is True
        assert result.remaining > 9.0  # Should have ~9.5 tokens

    @pytest.mark.asyncio
    async def test_immediate_consecutive_requests(self):
        """Test rapid consecutive requests without time passing."""
        limiter = TokenBucketRateLimiter(
            requests_per_minute=60,
            burst_size=3
        )

        # Rapid requests
        result1 = await limiter.check_rate_limit("user1")
        result2 = await limiter.check_rate_limit("user1")
        result3 = await limiter.check_rate_limit("user1")
        result4 = await limiter.check_rate_limit("user1")

        assert result1.allowed is True
        assert result2.allowed is True
        assert result3.allowed is True
        assert result4.allowed is False  # Exceeds burst
