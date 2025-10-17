"""
Hypothesis Manager

Manages hypothesis operations for CLI and MCP interfaces.
"""

from typing import Dict, List, Optional, Any
from datetime import datetime

from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent


class HypothesisManager:
    """Manages hypothesis operations."""

    def __init__(
        self, context_memory: ContextMemory, supervisor: SupervisorAgent
    ):
        """Initialize HypothesisManager.

        Args:
            context_memory: Context memory for state persistence
            supervisor: Supervisor agent for orchestration
        """
        self.context_memory = context_memory
        self.supervisor = supervisor

    async def list_hypotheses(
        self,
        research_id: Optional[str] = None,
        status: Optional[str] = None,
        min_elo: Optional[float] = None,
        limit: int = 50,
        sort_by: str = "elo",
    ) -> List[Dict[str, Any]]:
        """List hypotheses with filtering and sorting.

        Args:
            research_id: Filter by research project
            status: Filter by status (pending, reviewed, evolved)
            min_elo: Minimum ELO score
            limit: Maximum results
            sort_by: Sort field (elo, created, status)

        Returns:
            List of hypothesis dictionaries
        """
        # Get hypotheses for research or all
        if research_id:
            hypothesis_ids = await self.context_memory.get(
                f"research:{research_id}:hypotheses"
            ) or []
        else:
            hypothesis_ids = await self.context_memory.get("hypotheses:all") or []

        results = []

        for h_id in hypothesis_ids:
            # Get hypothesis data
            summary = await self.context_memory.get(f"hypothesis:{h_id}:summary")
            if not summary:
                continue

            elo = await self.context_memory.get(f"hypothesis:{h_id}:elo") or 1200
            reviewed = await self.context_memory.get(f"hypothesis:{h_id}:reviewed")
            evolved = await self.context_memory.get(f"hypothesis:{h_id}:evolved")
            created_at = await self.context_memory.get(
                f"hypothesis:{h_id}:created_at"
            )

            # Determine status
            if evolved:
                h_status = "evolved"
            elif reviewed:
                h_status = "reviewed"
            else:
                h_status = "pending"

            # Apply filters
            if status and h_status != status:
                continue
            if min_elo and elo < min_elo:
                continue

            results.append(
                {
                    "id": h_id,
                    "research_id": research_id or await self.context_memory.get(
                        f"hypothesis:{h_id}:research_id"
                    ),
                    "summary": summary,
                    "elo_score": elo,
                    "status": h_status,
                    "created_at": created_at or datetime.now().isoformat(),
                }
            )

        # Sort results
        if sort_by == "elo":
            results.sort(key=lambda x: x["elo_score"], reverse=True)
        elif sort_by == "created":
            results.sort(key=lambda x: x["created_at"], reverse=True)
        elif sort_by == "status":
            results.sort(key=lambda x: x["status"])

        return results[:limit]

    async def get_hypothesis(self, hypothesis_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed hypothesis information.

        Args:
            hypothesis_id: Hypothesis ID

        Returns:
            Hypothesis dictionary or None if not found
        """
        summary = await self.context_memory.get(f"hypothesis:{hypothesis_id}:summary")
        if not summary:
            return None

        description = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:description"
        )
        protocol = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:protocol"
        )
        elo = await self.context_memory.get(f"hypothesis:{hypothesis_id}:elo") or 1200
        reviewed = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:reviewed"
        )
        evolved = await self.context_memory.get(f"hypothesis:{hypothesis_id}:evolved")
        created_at = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:created_at"
        )
        research_id = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:research_id"
        )

        # Get review information if reviewed
        review_data = None
        if reviewed:
            review_data = {
                "reviewed_at": await self.context_memory.get(
                    f"hypothesis:{hypothesis_id}:reviewed_at"
                ),
                "review_type": await self.context_memory.get(
                    f"hypothesis:{hypothesis_id}:review_type"
                ),
                "scores": await self.context_memory.get(
                    f"hypothesis:{hypothesis_id}:review_scores"
                ),
            }

        return {
            "id": hypothesis_id,
            "research_id": research_id,
            "summary": summary,
            "description": description,
            "protocol": protocol,
            "elo_score": elo,
            "reviewed": reviewed,
            "evolved": evolved,
            "created_at": created_at or datetime.now().isoformat(),
            "review_data": review_data,
        }

    async def evolve_hypothesis(
        self, hypothesis_id: str, strategy: str = "refine"
    ) -> Optional[Dict[str, Any]]:
        """Evolve a hypothesis using specified strategy.

        Args:
            hypothesis_id: Hypothesis to evolve
            strategy: Evolution strategy (refine, combine, simplify, paradigm_shift)

        Returns:
            Evolved hypothesis dictionary or None if failed
        """
        # Validate hypothesis exists
        summary = await self.context_memory.get(f"hypothesis:{hypothesis_id}:summary")
        if not summary:
            return None

        # Validate strategy
        valid_strategies = ["refine", "combine", "simplify", "paradigm_shift"]
        if strategy not in valid_strategies:
            raise ValueError(f"Invalid strategy. Must be one of: {valid_strategies}")

        # Get research ID
        research_id = await self.context_memory.get(
            f"hypothesis:{hypothesis_id}:research_id"
        )

        # Submit evolution task
        task = await self.supervisor.create_task(
            agent_type="evolution",
            priority=2,
            parameters={
                "hypothesis_id": hypothesis_id,
                "strategy": strategy,
                "research_id": research_id,
            },
        )

        # For now, return task info
        # In a real implementation, this would wait for completion
        return {
            "task_id": str(task.id),
            "status": "submitted",
            "strategy": strategy,
            "original_hypothesis_id": hypothesis_id,
        }

    async def generate_hypotheses(
        self,
        research_id: str,
        count: int = 10,
        method: str = "literature_based",
    ) -> Dict[str, Any]:
        """Generate new hypotheses for a research project.

        Args:
            research_id: Research project ID
            count: Number of hypotheses to generate
            method: Generation method

        Returns:
            Dictionary with generation task info
        """
        # Validate research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            raise ValueError(f"Research project not found: {research_id}")

        # Submit generation task
        task = await self.supervisor.create_task(
            agent_type="generation",
            priority=2,
            parameters={
                "research_id": research_id,
                "goal": goal,
                "method": method,
                "target_count": count,
            },
        )

        return {
            "task_id": str(task.id),
            "status": "submitted",
            "research_id": research_id,
            "target_count": count,
            "method": method,
        }
