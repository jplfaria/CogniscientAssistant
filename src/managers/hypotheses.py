"""Hypothesis Manager - Central manager for hypothesis operations.

This manager encapsulates business logic for hypothesis lifecycle management,
including generation, evolution, listing, and custom hypothesis submission.
It is used by both CLI and MCP interfaces.
"""

import uuid
import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime

from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.models import Hypothesis, HypothesisCategory

logger = logging.getLogger(__name__)


class HypothesisManager:
    """Manages hypothesis lifecycle.

    Used by BOTH CLI and MCP interfaces to provide consistent
    hypothesis management functionality.
    """

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor: SupervisorAgent
    ):
        """Initialize HypothesisManager with dependencies.

        Args:
            context_memory: Context memory for state persistence
            supervisor: Supervisor agent for orchestration
        """
        self.context_memory = context_memory
        self.supervisor = supervisor

    async def generate_hypotheses(
        self,
        research_id: str,
        count: int = 10,
        method: str = "literature_based"
    ) -> List[Dict[str, Any]]:
        """Generate new hypotheses.

        Used by:
        - CLI: co-scientist hypotheses generate
        - MCP: generate_hypotheses tool

        Args:
            research_id: Research project identifier
            count: Number of hypotheses to generate (max 50)
            method: Generation method (literature_based, debate, etc.)

        Returns:
            List of generated hypothesis dictionaries

        Raises:
            ValueError: If count > 50 or research_id not found
        """
        # Validate parameters
        if count > 50:
            raise ValueError("Maximum 50 hypotheses per generation")

        if count < 1:
            raise ValueError("Must generate at least 1 hypothesis")

        # Get research goal
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            raise ValueError(f"Research not found: {research_id}")

        domain = await self.context_memory.get(f"research:{research_id}:domain") or "general"

        # Submit generation task to Supervisor
        task = await self.supervisor.create_task(
            agent_type="generation",
            priority=3,
            parameters={
                "research_id": research_id,
                "goal": goal,
                "domain": domain,
                "count": count,
                "method": method
            }
        )

        logger.info(
            f"Submitted hypothesis generation task {task.id} "
            f"for research {research_id} (count={count}, method={method})"
        )

        # Note: In real implementation, this would wait for task completion
        # For now, we return task info
        # TODO: Implement _wait_for_task() method to poll task queue
        return [{
            "task_id": str(task.id),
            "research_id": research_id,
            "status": "submitted",
            "count": count,
            "method": method
        }]

    async def get_hypothesis(self, hypothesis_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific hypothesis by ID.

        Used by:
        - CLI: co-scientist hypotheses show
        - MCP: get_hypothesis tool

        Args:
            hypothesis_id: Hypothesis identifier

        Returns:
            Hypothesis dictionary or None if not found

        Raises:
            ValueError: If hypothesis_id not found
        """
        # Get all hypotheses
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        # Find hypothesis by ID
        hypothesis = next(
            (h for h in all_hypotheses if h.get("id") == hypothesis_id),
            None
        )

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        return hypothesis

    async def list_hypotheses(
        self,
        research_id: str,
        min_elo: Optional[float] = None,
        status: Optional[str] = None,
        category: Optional[str] = None,
        sort_by: str = "elo",
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """List hypotheses with filtering and sorting.

        Used by:
        - CLI: co-scientist hypotheses list
        - MCP: list_hypotheses tool

        Args:
            research_id: Research project identifier
            min_elo: Minimum ELO score filter
            status: Status filter (pending, reviewed, evolved, etc.)
            category: Category filter (mechanistic, therapeutic, etc.)
            sort_by: Sort field (elo, created_at, confidence)
            limit: Maximum number of results (default 50)

        Returns:
            List of hypothesis dictionaries matching filters

        Raises:
            ValueError: If research_id not found
        """
        # Verify research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            raise ValueError(f"Research not found: {research_id}")

        # Get all hypotheses
        all_hypotheses = await self.context_memory.get("hypotheses") or []

        # Filter by research ID
        hypotheses = [
            h for h in all_hypotheses
            if h.get("research_id") == research_id
        ]

        # Apply filters
        if min_elo is not None:
            hypotheses = [
                h for h in hypotheses
                if h.get("elo_score", 1000) >= min_elo
            ]

        if status is not None:
            hypotheses = [
                h for h in hypotheses
                if h.get("status") == status
            ]

        if category is not None:
            hypotheses = [
                h for h in hypotheses
                if h.get("category") == category
            ]

        # Sort based on sort_by parameter
        if sort_by == "elo":
            hypotheses.sort(key=lambda h: h.get("elo_score", 1000), reverse=True)
        elif sort_by == "created_at":
            hypotheses.sort(
                key=lambda h: h.get("created_at", ""),
                reverse=True
            )
        elif sort_by == "confidence":
            hypotheses.sort(
                key=lambda h: h.get("confidence_score", 0),
                reverse=True
            )
        else:
            # Default to ELO
            hypotheses.sort(key=lambda h: h.get("elo_score", 1000), reverse=True)

        # Limit results
        return hypotheses[:limit]

    async def evolve_hypothesis(
        self,
        hypothesis_id: str,
        strategy: str = "refine"
    ) -> Dict[str, Any]:
        """Evolve existing hypothesis.

        Used by:
        - CLI: co-scientist hypotheses evolve
        - MCP: evolve_hypothesis tool

        Args:
            hypothesis_id: Hypothesis identifier
            strategy: Evolution strategy (refine, combine, simplify, paradigm_shift)

        Returns:
            Task submission information

        Raises:
            ValueError: If hypothesis_id not found or invalid strategy
        """
        # Validate strategy
        valid_strategies = ["refine", "combine", "simplify", "paradigm_shift"]
        if strategy not in valid_strategies:
            raise ValueError(
                f"Invalid strategy: {strategy}. "
                f"Must be one of: {', '.join(valid_strategies)}"
            )

        # Get original hypothesis
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        hypothesis = next(
            (h for h in all_hypotheses if h.get("id") == hypothesis_id),
            None
        )

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        research_id = hypothesis.get("research_id")

        # Submit evolution task
        task = await self.supervisor.create_task(
            agent_type="evolution",
            priority=2,
            parameters={
                "hypothesis_id": hypothesis_id,
                "research_id": research_id,
                "strategy": strategy
            }
        )

        logger.info(
            f"Submitted evolution task {task.id} "
            f"for hypothesis {hypothesis_id} (strategy={strategy})"
        )

        # Return task info
        # TODO: Implement _wait_for_task() to get evolved hypothesis
        return {
            "task_id": str(task.id),
            "original_hypothesis_id": hypothesis_id,
            "strategy": strategy,
            "status": "submitted"
        }

    async def submit_custom_hypothesis(
        self,
        research_id: str,
        summary: str,
        category: str,
        full_description: str,
        novelty_claim: str,
        assumptions: List[str],
        confidence_score: float
    ) -> Dict[str, Any]:
        """Submit a custom hypothesis created by the user.

        Used by:
        - CLI: co-scientist hypotheses submit
        - MCP: submit_custom_hypothesis tool

        Args:
            research_id: Research project identifier
            summary: One-sentence hypothesis summary
            category: Hypothesis category
            full_description: Detailed hypothesis description
            novelty_claim: What makes this hypothesis novel
            assumptions: List of key assumptions
            confidence_score: User's confidence (0.0-1.0)

        Returns:
            Created hypothesis dictionary

        Raises:
            ValueError: If validation fails or research_id not found
        """
        # Verify research exists
        goal = await self.context_memory.get(f"research:{research_id}:goal")
        if not goal:
            raise ValueError(f"Research not found: {research_id}")

        # Validate inputs
        if len(summary.strip()) < 10:
            raise ValueError("Summary must be at least 10 characters")

        if len(full_description.strip()) < 50:
            raise ValueError("Full description must be at least 50 characters")

        if len(assumptions) < 1:
            raise ValueError("At least one assumption is required")

        if not 0.0 <= confidence_score <= 1.0:
            raise ValueError("Confidence score must be between 0.0 and 1.0")

        # Validate category
        try:
            HypothesisCategory(category)
        except ValueError:
            valid_categories = [c.value for c in HypothesisCategory]
            raise ValueError(
                f"Invalid category: {category}. "
                f"Must be one of: {', '.join(valid_categories)}"
            )

        # TODO: Add safety validation (spec 020 - Safety Framework)
        # For now, basic unsafe keyword check
        unsafe_keywords = ["bioweapon", "harmful", "dangerous", "weaponize"]
        combined_text = f"{summary} {full_description} {novelty_claim}".lower()
        if any(keyword in combined_text for keyword in unsafe_keywords):
            raise ValueError("Hypothesis contains unsafe content")

        # Generate hypothesis ID
        hypothesis_id = str(uuid.uuid4())

        # Create hypothesis object
        hypothesis = {
            "id": hypothesis_id,
            "research_id": research_id,
            "summary": summary.strip(),
            "category": category,
            "full_description": full_description.strip(),
            "novelty_claim": novelty_claim.strip(),
            "assumptions": assumptions,
            "confidence_score": confidence_score,
            "generation_method": "user_submitted",
            "created_at": datetime.utcnow().isoformat(),
            "elo_score": 1000.0,  # Start with default ELO
            "review_count": 0,
            "evolution_count": 0,
            "status": "pending"
        }

        # Store in Context Memory
        all_hypotheses = await self.context_memory.get("hypotheses") or []
        all_hypotheses.append(hypothesis)
        await self.context_memory.set("hypotheses", all_hypotheses)

        # Update research hypothesis count
        hypothesis_count = await self.context_memory.get(
            f"research:{research_id}:hypothesis_count"
        ) or 0
        await self.context_memory.set(
            f"research:{research_id}:hypothesis_count",
            hypothesis_count + 1
        )

        logger.info(
            f"User submitted custom hypothesis {hypothesis_id} "
            f"for research {research_id}"
        )

        return hypothesis
