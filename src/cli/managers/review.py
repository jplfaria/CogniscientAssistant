"""
Review Manager

Manages hypothesis review operations for CLI and MCP interfaces.
"""

from typing import Dict, List, Optional, Any
from datetime import datetime

from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent


class ReviewManager:
    """Manages hypothesis review operations."""

    def __init__(
        self, context_memory: ContextMemory, supervisor: SupervisorAgent
    ):
        """Initialize ReviewManager.

        Args:
            context_memory: Context memory for state persistence
            supervisor: Supervisor agent for orchestration
        """
        self.context_memory = context_memory
        self.supervisor = supervisor

    async def create_review(
        self, hypothesis_id: str, review_type: str = "initial"
    ) -> Dict[str, Any]:
        """Create a review for a hypothesis.

        Args:
            hypothesis_id: Hypothesis to review
            review_type: Type of review (initial, deep_verification, simulation)

        Returns:
            Dictionary with review task info
        """
        # Validate hypothesis exists
        summary = await self.context_memory.get(f"hypothesis:{hypothesis_id}:summary")
        if not summary:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        # Validate review type
        valid_types = ["initial", "deep_verification", "simulation", "full"]
        if review_type not in valid_types:
            raise ValueError(f"Invalid review type. Must be one of: {valid_types}")

        # Get research ID
        research_id = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:research_id"
        )

        # Submit review task
        task = await self.supervisor.create_task(
            agent_type="reflection",
            priority=2,
            parameters={
                "hypothesis_id": hypothesis_id,
                "review_type": review_type,
                "research_id": research_id,
            },
        )

        return {
            "task_id": str(task.id),
            "status": "submitted",
            "hypothesis_id": hypothesis_id,
            "review_type": review_type,
        }

    async def get_review(self, review_id: str) -> Optional[Dict[str, Any]]:
        """Get review details.

        Args:
            review_id: Review ID

        Returns:
            Review dictionary or None if not found
        """
        # Get review data
        hypothesis_id = await self.context_memory.get(
            f"review:{review_id}:hypothesis_id"
        )
        if not hypothesis_id:
            return None

        review_type = await self.context_memory.get(f"review:{review_id}:type")
        decision = await self.context_memory.get(f"review:{review_id}:decision")
        scores = await self.context_memory.get(f"review:{review_id}:scores")
        feedback = await self.context_memory.get(f"review:{review_id}:feedback")
        created_at = await self.context_memory.get(f"review:{review_id}:created_at")

        return {
            "id": review_id,
            "hypothesis_id": hypothesis_id,
            "review_type": review_type,
            "decision": decision,
            "scores": scores,
            "feedback": feedback,
            "created_at": created_at or datetime.now().isoformat(),
        }

    async def list_reviews(
        self,
        hypothesis_id: Optional[str] = None,
        review_type: Optional[str] = None,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """List reviews with optional filtering.

        Args:
            hypothesis_id: Filter by hypothesis
            review_type: Filter by review type
            limit: Maximum results

        Returns:
            List of review dictionaries
        """
        # Get reviews
        if hypothesis_id:
            review_ids = await self.context_memory.get(
                f"hypothesis:{hypothesis_id}:reviews"
            ) or []
        else:
            review_ids = await self.context_memory.get("reviews:all") or []

        results = []

        for r_id in review_ids:
            h_id = await self.context_memory.get(f"review:{r_id}:hypothesis_id")
            if not h_id:
                continue

            r_type = await self.context_memory.get(f"review:{r_id}:type")
            decision = await self.context_memory.get(f"review:{r_id}:decision")
            created_at = await self.context_memory.get(f"review:{r_id}:created_at")

            # Apply filters
            if review_type and r_type != review_type:
                continue

            results.append(
                {
                    "id": r_id,
                    "hypothesis_id": h_id,
                    "review_type": r_type,
                    "decision": decision,
                    "created_at": created_at or datetime.now().isoformat(),
                }
            )

            if len(results) >= limit:
                break

        return results
