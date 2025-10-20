"""Research Manager - Central manager for research project operations.

This manager encapsulates business logic for research project lifecycle management,
including starting research, tracking status, and managing research state.
It is used by both CLI and MCP interfaces.
"""

import uuid
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass

from src.core.context_memory import ContextMemory
from src.core.task_queue import TaskQueue
from src.agents.supervisor import SupervisorAgent

logger = logging.getLogger(__name__)


@dataclass
class ResearchProject:
    """Research project model."""

    id: str
    goal: str
    domain: str
    status: str
    created_at: datetime
    hypothesis_count: int
    estimated_time_hours: Optional[float] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "research_id": self.id,
            "goal": self.goal,
            "domain": self.domain,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "hypothesis_count": self.hypothesis_count,
            "estimated_time_hours": self.estimated_time_hours
        }


@dataclass
class ResearchStatus:
    """Research project status."""

    research_id: str
    goal: str
    status: str
    progress: float
    hypotheses_generated: int
    hypotheses_reviewed: int
    top_hypothesis: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "research_id": self.research_id,
            "goal": self.goal,
            "status": self.status,
            "progress": self.progress,
            "hypotheses_generated": self.hypotheses_generated,
            "hypotheses_reviewed": self.hypotheses_reviewed,
            "top_hypothesis": self.top_hypothesis
        }


class ResearchManager:
    """Manages research project lifecycle.

    Used by BOTH CLI and MCP interfaces to provide consistent
    research project management functionality.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        task_queue: TaskQueue,
        supervisor: SupervisorAgent
    ):
        """Initialize ResearchManager with dependencies.

        Args:
            context_memory: Context memory for state persistence
            task_queue: Task queue for work distribution
            supervisor: Supervisor agent for orchestration
        """
        self.context_memory = context_memory
        self.task_queue = task_queue
        self.supervisor = supervisor

    async def start_research(
        self,
        goal: str,
        domain: Optional[str] = None,
        hypothesis_count: int = 20
    ) -> ResearchProject:
        """Start new research project.

        Used by:
        - CLI: co-scientist research start
        - MCP: start_research tool

        Args:
            goal: Natural language research objective
            domain: Optional scientific domain (biology, chemistry, etc.)
            hypothesis_count: Number of hypotheses to generate

        Returns:
            ResearchProject with id, goal, domain, status, etc.

        Raises:
            ValueError: If goal is too short, unsafe, or invalid
        """
        # Validate goal length
        if len(goal.strip()) < 10:
            raise ValueError("Research goal must be at least 10 characters")

        # TODO: Add safety validation (spec 020 - Safety Framework)
        # For now, basic validation
        unsafe_keywords = ["bioweapon", "harmful", "dangerous"]
        goal_lower = goal.lower()
        if any(keyword in goal_lower for keyword in unsafe_keywords):
            raise ValueError(f"Research goal contains unsafe content: {goal}")

        # Generate research ID
        research_id = f"res_{uuid.uuid4().hex[:8]}"

        # Store in Context Memory
        # Note: Context Memory doesn't allow ':' in keys, use '_' instead
        await self.context_memory.set(f"research_{research_id}_goal", goal)
        await self.context_memory.set(f"research_{research_id}_domain", domain or "general")
        await self.context_memory.set(f"research_{research_id}_status", "initializing")
        await self.context_memory.set(
            f"research_{research_id}_created_at",
            datetime.utcnow().isoformat()
        )
        await self.context_memory.set(f"research_{research_id}_hypothesis_count", 0)

        # Submit initial generation tasks via Supervisor
        await self.supervisor.create_task(
            agent_type="generation",
            priority=3,
            parameters={
                "research_id": research_id,
                "goal": goal,
                "domain": domain or "general",
                "count": hypothesis_count
            }
        )

        # Estimate time based on hypothesis count (rough estimate: 3 minutes per hypothesis)
        estimated_hours = (hypothesis_count * 3) / 60.0

        logger.info(f"Started research project {research_id}: {goal}")

        # Return project object
        return ResearchProject(
            id=research_id,
            goal=goal,
            domain=domain or "general",
            status="initializing",
            created_at=datetime.utcnow(),
            hypothesis_count=0,
            estimated_time_hours=estimated_hours
        )

    async def get_research_status(self, research_id: str) -> ResearchStatus:
        """Get research project status.

        Used by:
        - CLI: co-scientist research status
        - MCP: get_research_status tool

        Args:
            research_id: Research project identifier

        Returns:
            ResearchStatus with progress, hypothesis counts, top candidate

        Raises:
            ValueError: If research_id not found
        """
        # Fetch from Context Memory
        goal = await self.context_memory.get(f"research_{research_id}_goal")

        if not goal:
            raise ValueError(f"Research project not found: {research_id}")

        status = await self.context_memory.get(f"research_{research_id}_status")

        # Get hypotheses and reviews
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        all_reviews = await self.context_memory.get("reviews") or []

        # Filter by research ID
        hypotheses = [h for h in all_hypotheses if h.get("research_id") == research_id]
        reviews = [r for r in all_reviews if r.get("research_id") == research_id]

        # Get top hypothesis
        sorted_hyps = sorted(
            hypotheses,
            key=lambda h: h.get("elo_score", 1000),
            reverse=True
        )
        top_hypothesis = sorted_hyps[0] if sorted_hyps else None

        # Calculate progress (reviews / hypotheses, capped at 1.0)
        progress = min(len(reviews) / max(len(hypotheses), 1), 1.0)

        return ResearchStatus(
            research_id=research_id,
            goal=goal,
            status=status,
            progress=progress,
            hypotheses_generated=len(hypotheses),
            hypotheses_reviewed=len(reviews),
            top_hypothesis=top_hypothesis
        )

    async def list_research_projects(
        self,
        status: Optional[str] = None,
        limit: int = 20
    ) -> List[ResearchProject]:
        """List all research projects for authenticated user.

        Args:
            status: Optional filter by status (active, completed, paused)
            limit: Maximum number of projects to return

        Returns:
            List of ResearchProject objects
        """
        # Get all research project keys
        keys = await self.context_memory.list_keys(prefix="research_")

        # Extract unique research IDs
        research_ids = set()
        for key in keys:
            # Keys are like "research_res_abc123_goal"
            # Extract research ID: strip prefix "research_" and suffix like "_goal"
            if key.startswith("research_res_"):
                # Find the research ID between "research_" and the last "_"
                parts = key.split("_")
                if len(parts) >= 4:  # research_res_abc123_goal -> ['research', 'res', 'abc123', 'goal']
                    # Research ID is "res_<identifier>"
                    research_id = f"{parts[1]}_{parts[2]}"
                    research_ids.add(research_id)

        # Build project list
        projects = []
        for research_id in sorted(research_ids):
            try:
                goal = await self.context_memory.get(f"research_{research_id}_goal")
                if not goal:
                    continue

                project_status = await self.context_memory.get(
                    f"research_{research_id}_status"
                )

                # Filter by status if specified
                if status and project_status != status:
                    continue

                domain = await self.context_memory.get(
                    f"research_{research_id}_domain"
                )
                created_at_str = await self.context_memory.get(
                    f"research_{research_id}_created_at"
                )
                hypothesis_count = await self.context_memory.get(
                    f"research_{research_id}_hypothesis_count"
                ) or 0

                # Parse created_at
                created_at = datetime.fromisoformat(created_at_str) if created_at_str else datetime.utcnow()

                project = ResearchProject(
                    id=research_id,
                    goal=goal,
                    domain=domain or "general",
                    status=project_status or "unknown",
                    created_at=created_at,
                    hypothesis_count=hypothesis_count
                )
                projects.append(project)

                if len(projects) >= limit:
                    break

            except Exception as e:
                logger.warning(f"Failed to load research project {research_id}: {e}")
                continue

        # Sort by created_at (most recent first)
        projects.sort(key=lambda p: p.created_at, reverse=True)

        return projects[:limit]

    async def stop_research(self, research_id: str) -> bool:
        """Stop (pause) a research project.

        Args:
            research_id: Research project identifier

        Returns:
            True if stopped successfully

        Raises:
            ValueError: If research_id not found
        """
        # Check if project exists
        goal = await self.context_memory.get(f"research_{research_id}_goal")
        if not goal:
            raise ValueError(f"Research project not found: {research_id}")

        # Update status to paused
        await self.context_memory.set(f"research_{research_id}_status", "paused")

        logger.info(f"Paused research project {research_id}")
        return True

    async def get_research_metrics(self, research_id: str) -> Dict[str, Any]:
        """Get detailed metrics for a research project.

        Args:
            research_id: Research project identifier

        Returns:
            Dictionary with detailed metrics

        Raises:
            ValueError: If research_id not found
        """
        # Check if project exists
        goal = await self.context_memory.get(f"research_{research_id}_goal")
        if not goal:
            raise ValueError(f"Research project not found: {research_id}")

        # Get basic status
        status = await self.get_research_status(research_id)

        # Get additional metrics
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        hypotheses = [h for h in all_hypotheses if h.get("research_id") == research_id]

        # Calculate ELO distribution
        elo_scores = [h.get("elo_score", 1000) for h in hypotheses]
        avg_elo = sum(elo_scores) / len(elo_scores) if elo_scores else 0.0
        max_elo = max(elo_scores) if elo_scores else 0.0
        min_elo = min(elo_scores) if elo_scores else 0.0

        # Count by status
        by_status = {}
        for h in hypotheses:
            h_status = h.get("status", "unknown")
            by_status[h_status] = by_status.get(h_status, 0) + 1

        return {
            "research_id": research_id,
            "goal": goal,
            "status": status.status,
            "progress": status.progress,
            "hypotheses_generated": status.hypotheses_generated,
            "hypotheses_reviewed": status.hypotheses_reviewed,
            "elo_statistics": {
                "average": avg_elo,
                "maximum": max_elo,
                "minimum": min_elo
            },
            "hypotheses_by_status": by_status,
            "top_hypothesis": status.top_hypothesis
        }
