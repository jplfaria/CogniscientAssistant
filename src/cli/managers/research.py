"""
Research Manager

Manages research operations for CLI and MCP interfaces.
"""

import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.task_queue import TaskQueue
from src.llm.base import LLMProvider


class ResearchManager:
    """Manages research project operations."""

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor: SupervisorAgent,
        task_queue: TaskQueue,
        llm_provider: LLMProvider,
    ):
        """Initialize ResearchManager.

        Args:
            context_memory: Context memory for state persistence
            supervisor: Supervisor agent for orchestration
            task_queue: Task queue for work distribution
            llm_provider: LLM provider for AI operations
        """
        self.context_memory = context_memory
        self.supervisor = supervisor
        self.task_queue = task_queue
        self.llm_provider = llm_provider

    async def start_research(
        self,
        goal: str,
        domain: Optional[str] = None,
        hypothesis_count: int = 20,
        method: str = "literature_based",
        timeout_minutes: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Start a new research project.

        Args:
            goal: Research objective
            domain: Scientific domain (optional)
            hypothesis_count: Number of hypotheses to generate
            method: Generation method
            timeout_minutes: Maximum time in minutes

        Returns:
            Dictionary with research_id, status, and metadata
        """
        # Validate goal
        if not goal or len(goal) < 10:
            raise ValueError("Research goal must be at least 10 characters long")

        # Generate research ID
        research_id = f"res_{uuid.uuid4().hex[:8]}"

        # Store research configuration
        await self.context_memory.set(f"research:{research_id}:goal", goal)
        await self.context_memory.set(f"research:{research_id}:domain", domain)
        await self.context_memory.set(
            f"research:{research_id}:hypothesis_count", hypothesis_count
        )
        await self.context_memory.set(f"research:{research_id}:method", method)
        await self.context_memory.set(f"research:{research_id}:status", "initializing")
        await self.context_memory.set(
            f"research:{research_id}:created_at", datetime.now().isoformat()
        )

        if timeout_minutes:
            await self.context_memory.set(
                f"research:{research_id}:timeout_minutes", timeout_minutes
            )

        # Store in research list
        research_list = await self.context_memory.get("research:list") or []
        research_list.append(research_id)
        await self.context_memory.set("research:list", research_list)

        # Submit initial generation task
        await self.supervisor.create_task(
            agent_type="generation",
            priority=3,  # High priority
            parameters={
                "research_id": research_id,
                "goal": goal,
                "domain": domain,
                "method": method,
                "target_count": hypothesis_count,
            },
        )

        # Calculate estimated time (rough estimate: 5-10 minutes per 10 hypotheses)
        estimated_hours = (hypothesis_count / 10) * 0.1  # 6 minutes per 10 hypotheses

        return {
            "research_id": research_id,
            "status": "initializing",
            "goal": goal,
            "domain": domain,
            "hypothesis_count": 0,
            "estimated_time_hours": round(estimated_hours, 1),
        }

    async def get_status(self, research_id: str) -> Optional[Dict[str, Any]]:
        """Get current status of a research project.

        Args:
            research_id: Research project ID

        Returns:
            Dictionary with status information, or None if not found
        """
        # Check if research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            return None

        # Get basic info
        status = await self.context_memory.get(f"research:{research_id}:status")
        domain = await self.context_memory.get(f"research:{research_id}:domain")
        created_at = await self.context_memory.get(
            f"research:{research_id}:created_at"
        )

        # Get hypothesis counts
        hypotheses = await self.context_memory.get(
            f"research:{research_id}:hypotheses"
        ) or []
        reviewed = [
            h
            for h in hypotheses
            if await self.context_memory.get(f"hypothesis:{h}:reviewed")
        ]
        in_tournament = await self.context_memory.get(
            f"research:{research_id}:tournament_candidates"
        ) or []

        # Get top hypothesis
        top_hypothesis_id = None
        top_hypothesis_summary = None
        top_elo = None

        if hypotheses:
            # Find hypothesis with highest ELO
            max_elo = 0
            for h_id in hypotheses:
                elo = await self.context_memory.get(f"hypothesis:{h_id}:elo") or 1200
                if elo > max_elo:
                    max_elo = elo
                    top_hypothesis_id = h_id
                    top_elo = elo
                    top_hypothesis_summary = await self.context_memory.get(
                        f"hypothesis:{h_id}:summary"
                    )

        # Calculate progress (simple heuristic)
        target_count = (
            await self.context_memory.get(f"research:{research_id}:hypothesis_count")
            or 20
        )
        progress = min(1.0, len(hypotheses) / target_count)

        # Calculate estimated completion
        if progress > 0 and status == "active":
            created = datetime.fromisoformat(created_at)
            elapsed_minutes = (datetime.now() - created).total_seconds() / 60
            total_estimated = elapsed_minutes / progress
            remaining_minutes = max(0, total_estimated - elapsed_minutes)
        else:
            remaining_minutes = None

        result = {
            "research_id": research_id,
            "goal": goal,
            "status": status,
            "domain": domain,
            "progress": progress,
            "hypotheses_generated": len(hypotheses),
            "hypotheses_reviewed": len(reviewed),
            "hypotheses_in_tournament": len(in_tournament),
            "created_at": created_at,
        }

        # Add last update time
        last_update = await self.context_memory.get(
            f"research:{research_id}:last_update"
        )
        if last_update:
            result["last_update"] = last_update
        else:
            result["last_update"] = created_at

        # Add estimated completion
        if remaining_minutes is not None:
            result["estimated_completion_minutes"] = int(remaining_minutes)

        # Add top hypothesis if available
        if top_hypothesis_id:
            result["top_hypothesis"] = {
                "id": top_hypothesis_id,
                "summary": top_hypothesis_summary,
                "elo_score": top_elo,
                "status": "reviewed"
                if top_hypothesis_id in [h for h in reviewed]
                else "pending",
            }

        return result

    async def list_research(
        self, status: Optional[str] = None, limit: int = 50
    ) -> List[Dict[str, Any]]:
        """List all research projects.

        Args:
            status: Filter by status (active, completed, etc.)
            limit: Maximum number of results

        Returns:
            List of research project dictionaries
        """
        research_list = await self.context_memory.get("research:list") or []

        results = []
        for research_id in research_list:
            research_status = await self.context_memory.get(
                f"research:{research_id}:status"
            )

            # Apply status filter
            if status and research_status != status:
                continue

            # Get basic info
            goal = await self.context_memory.get(f"research:{research_id}:goal")
            domain = await self.context_memory.get(f"research:{research_id}:domain")
            created_at = await self.context_memory.get(
                f"research:{research_id}:created_at"
            )

            # Get hypothesis count
            hypotheses = await self.context_memory.get(
                f"research:{research_id}:hypotheses"
            ) or []

            results.append(
                {
                    "research_id": research_id,
                    "goal": goal,
                    "status": research_status,
                    "domain": domain,
                    "hypothesis_count": len(hypotheses),
                    "created_at": created_at,
                }
            )

            if len(results) >= limit:
                break

        return results

    async def pause_research(self, research_id: str) -> bool:
        """Pause a research project.

        Args:
            research_id: Research project ID

        Returns:
            True if successful, False otherwise
        """
        # Check if research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            return False

        # Update status
        await self.context_memory.set(f"research:{research_id}:status", "paused")
        await self.context_memory.set(
            f"research:{research_id}:paused_at", datetime.now().isoformat()
        )

        return True

    async def resume_research(self, research_id: str) -> bool:
        """Resume a paused research project.

        Args:
            research_id: Research project ID

        Returns:
            True if successful, False otherwise
        """
        # Check if research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            return False

        status = await self.context_memory.get(f"research:{research_id}:status")
        if status != "paused":
            return False

        # Update status
        await self.context_memory.set(f"research:{research_id}:status", "active")
        await self.context_memory.set(
            f"research:{research_id}:resumed_at", datetime.now().isoformat()
        )

        return True

    async def stop_research(self, research_id: str) -> bool:
        """Stop a research project.

        Args:
            research_id: Research project ID

        Returns:
            True if successful, False otherwise
        """
        # Check if research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            return False

        # Update status
        await self.context_memory.set(f"research:{research_id}:status", "stopped")
        await self.context_memory.set(
            f"research:{research_id}:stopped_at", datetime.now().isoformat()
        )

        return True
