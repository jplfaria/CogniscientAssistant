"""MCP Resources Implementation.

This module implements FastMCP resources for the AI Co-Scientist system,
exposing research data that AI assistants can read directly without tool calls.

Resources provide read-only access to:
- Research projects (research://projects/{project_id})
- Hypotheses (hypothesis://{hypothesis_id})

All resources are formatted as markdown for optimal AI assistant consumption.
"""

import logging
from typing import Optional, Any

logger = logging.getLogger(__name__)


async def get_research_resource(
    project_id: str,
    context: Optional[Any] = None
) -> str:
    """Expose research project as readable resource.

    Returns markdown-formatted research project details that AI assistants
    can read to understand project status and results.

    Args:
        project_id: Research project ID
        context: MCP context

    Returns:
        str: Markdown-formatted research project details

    Permissions:
        Requires: research:read scope

    Format:
        # Research Project: {project_id}

        ## Goal
        {goal}

        ## Status
        {status}

        ## Statistics
        - Hypotheses Generated: {count}
        - Average ELO Score: {average}

        ## Top Hypotheses
        1. **{summary}** (ELO: {elo_score})
           {rationale}...
        2. ...
    """
    # Check permissions
    if context and not _has_scope(context, "research:read"):
        raise PermissionError("research:read scope required")

    # Get managers
    from src.managers.research import ResearchManager
    from src.managers.hypotheses import HypothesisManager
    research_manager = _get_research_manager()
    hypothesis_manager = _get_hypothesis_manager()

    try:
        # Get research status
        status = await research_manager.get_research_status(project_id)

        # Get top hypotheses
        hypotheses = await hypothesis_manager.list_hypotheses(
            research_id=project_id,
            limit=10
        )

        # Calculate average ELO
        avg_elo = sum(h.get("elo_score", 1000) for h in hypotheses) / max(len(hypotheses), 1)

        # Format as markdown
        markdown = f"""# Research Project: {project_id}

## Goal
{status.goal}

## Status
{status.status} ({status.progress * 100:.0f}% complete)

## Statistics
- Hypotheses Generated: {status.hypotheses_generated}
- Hypotheses Reviewed: {status.hypotheses_reviewed}
- Average ELO Score: {avg_elo:.0f}

## Top Hypotheses
"""

        # Add top hypotheses
        for i, hyp in enumerate(hypotheses[:10], 1):
            summary = hyp.get("summary", "N/A")
            elo = hyp.get("elo_score", 1000)
            rationale = hyp.get("rationale", "N/A")

            # Truncate rationale to first 200 chars
            if len(rationale) > 200:
                rationale = rationale[:197] + "..."

            markdown += f"""
{i}. **{summary}** (ELO: {elo:.0f})
   {rationale}
"""

        # Add last update timestamp
        markdown += f"""
## Last Update
{status.last_update if hasattr(status, 'last_update') else 'N/A'}
"""

        return markdown.strip()

    except ValueError as e:
        # Research not found
        return f"# Research Project Not Found\n\nProject ID: {project_id}\n\nError: {str(e)}"
    except Exception as e:
        logger.error(f"Error generating research resource: {e}", exc_info=True)
        return f"# Error\n\nFailed to load research project: {str(e)}"


async def get_hypothesis_resource(
    hypothesis_id: str,
    context: Optional[Any] = None
) -> str:
    """Expose hypothesis as readable resource.

    Returns markdown-formatted hypothesis with full details including
    rationale, experimental protocol, and literature citations.

    Args:
        hypothesis_id: Hypothesis ID
        context: MCP context

    Returns:
        str: Markdown-formatted hypothesis

    Permissions:
        Requires: hypotheses:generate scope

    Format:
        # Hypothesis: {summary}

        **ID**: {id}
        **ELO Score**: {elo_score}
        **Status**: {status}

        ## Rationale
        {rationale}

        ## Experimental Protocol
        {protocol}

        ## Predictions
        1. {prediction_1}
        2. {prediction_2}

        ## Literature Grounding
        - {citation_1}
        - {citation_2}
    """
    # Check permissions
    if context and not _has_scope(context, "hypotheses:generate"):
        raise PermissionError("hypotheses:generate scope required")

    # Get manager
    hypothesis_manager = _get_hypothesis_manager()

    try:
        # Get hypothesis details
        # Note: We need to implement get_hypothesis method in HypothesisManager
        # For now, search through all hypotheses
        from src.core.context_memory import ContextMemory
        context_memory = ContextMemory()

        all_hypotheses = await context_memory.get("hypotheses") or []
        hypothesis = next((h for h in all_hypotheses if h.get("id") == hypothesis_id), None)

        if not hypothesis:
            raise ValueError(f"Hypothesis not found: {hypothesis_id}")

        # Extract fields
        summary = hypothesis.get("summary", "N/A")
        elo_score = hypothesis.get("elo_score", 1000)
        status = hypothesis.get("status", "pending")
        rationale = hypothesis.get("rationale", "N/A")
        protocol = hypothesis.get("experimental_protocol", "N/A")
        predictions = hypothesis.get("predictions", [])
        citations = hypothesis.get("citations", [])

        # Format as markdown
        markdown = f"""# Hypothesis: {summary}

**ID**: {hypothesis_id}
**ELO Score**: {elo_score:.0f}
**Status**: {status}

## Rationale
{rationale}

## Experimental Protocol
{protocol}
"""

        # Add predictions if available
        if predictions:
            markdown += "\n## Predictions\n"
            for i, pred in enumerate(predictions, 1):
                markdown += f"{i}. {pred}\n"

        # Add literature grounding if available
        if citations:
            markdown += "\n## Literature Grounding\n"
            for citation in citations:
                markdown += f"- {citation}\n"

        return markdown.strip()

    except ValueError as e:
        # Hypothesis not found
        return f"# Hypothesis Not Found\n\nHypothesis ID: {hypothesis_id}\n\nError: {str(e)}"
    except Exception as e:
        logger.error(f"Error generating hypothesis resource: {e}", exc_info=True)
        return f"# Error\n\nFailed to load hypothesis: {str(e)}"


# Helper functions

def _has_scope(context: Any, required_scope: str) -> bool:
    """Check if context has required scope.

    Args:
        context: MCP context
        required_scope: Required scope name

    Returns:
        bool: True if scope is present
    """
    if not hasattr(context, 'scopes'):
        return False
    return required_scope in context.scopes


def _get_research_manager():
    """Get ResearchManager instance.

    Returns:
        ResearchManager: Initialized manager

    Note:
        This is a placeholder. In full implementation, this will
        retrieve the manager from dependency injection container.
    """
    from src.managers.research import ResearchManager
    from src.core.context_memory import ContextMemory
    from src.core.task_queue import TaskQueue
    from src.agents.supervisor import SupervisorAgent

    # TODO: Replace with proper dependency injection
    context_memory = ContextMemory()
    task_queue = TaskQueue(context_memory)
    supervisor = SupervisorAgent(task_queue, context_memory)

    return ResearchManager(context_memory, task_queue, supervisor)


def _get_hypothesis_manager():
    """Get HypothesisManager instance.

    Returns:
        HypothesisManager: Initialized manager
    """
    from src.managers.hypotheses import HypothesisManager
    from src.core.context_memory import ContextMemory
    from src.core.task_queue import TaskQueue
    from src.agents.supervisor import SupervisorAgent

    # TODO: Replace with proper dependency injection
    context_memory = ContextMemory()
    task_queue = TaskQueue(context_memory)
    supervisor = SupervisorAgent(task_queue, context_memory)

    return HypothesisManager(context_memory, supervisor)


# Export all resources
__all__ = [
    "get_research_resource",
    "get_hypothesis_resource"
]
