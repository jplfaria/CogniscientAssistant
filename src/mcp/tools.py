"""MCP Tools Implementation.

This module implements FastMCP tools for the AI Co-Scientist system,
providing structured tool calls for AI assistants like Claude Desktop and Cursor.

All tools integrate with the business logic layer (managers) to ensure
consistency with the CLI interface.
"""

import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)


# Tool implementation stubs - will be connected to FastMCP in full implementation
# These functions demonstrate the tool interface per spec 017b


async def start_research(
    goal: str,
    domain: Optional[str] = None,
    hypothesis_count: int = 20,
    context: Optional[Any] = None
) -> Dict[str, Any]:
    """Start a new research project.

    This tool initiates a research project by:
    1. Parsing the research goal for scientific intent
    2. Identifying the scientific domain
    3. Initializing the hypothesis generation pipeline

    The system will generate hypotheses, review them through multiple
    evaluation processes, rank them using tournament-based comparison,
    and evolve top candidates.

    Args:
        goal: Research objective in natural language
              Examples:
              - "Find novel therapeutic targets for liver fibrosis"
              - "Identify drug repurposing candidates for AML"
              - "Investigate mechanisms of antimicrobial resistance"
        domain: Optional scientific domain (biology, chemistry, physics, etc.)
               If not provided, system will infer from goal
        hypothesis_count: Number of hypotheses to generate (default: 20, max: 100)
        context: MCP context with authentication and session info

    Returns:
        dict: Research project details
              {
                  "research_id": str,  # Use this ID for status queries
                  "goal": str,
                  "domain": str,
                  "status": "initializing",
                  "estimated_time_hours": float
              }

    Raises:
        PermissionError: If user lacks research:write scope
        ValueError: If goal is too short, unsafe, or invalid
        RuntimeError: If system resources unavailable

    Scope Required: research:write
    """
    # Authentication check (will be enforced by FastMCP decorator)
    if context and not _has_scope(context, "research:write"):
        raise PermissionError("research:write scope required")

    # Validate parameters
    if hypothesis_count > 100:
        raise ValueError("Maximum 100 hypotheses per generation")

    # Get manager instance
    from src.managers.research import ResearchManager
    manager = _get_research_manager()

    # Call shared business logic
    project = await manager.start_research(goal, domain, hypothesis_count)

    # Log action for audit
    if context:
        await _log_action(context, "start_research", {
            "goal": goal,
            "domain": domain,
            "hypothesis_count": hypothesis_count
        })

    # Return as dict for MCP
    return project.to_dict()


async def get_research_status(
    research_id: str,
    context: Optional[Any] = None
) -> Dict[str, Any]:
    """Get current status of a research project.

    Provides real-time status of an active or completed research project,
    including progress metrics, hypothesis counts, and top candidates.

    Args:
        research_id: Research project identifier (from start_research)
        context: MCP context

    Returns:
        dict: Current project status
              {
                  "research_id": str,
                  "goal": str,
                  "status": str,  # "initializing", "active", "paused", "completed"
                  "progress": float,  # 0.0 to 1.0
                  "hypotheses_generated": int,
                  "hypotheses_reviewed": int,
                  "top_hypothesis": {
                      "id": str,
                      "summary": str,
                      "elo_score": float,
                      "status": str
                  } | None,
              }

    Raises:
        PermissionError: If user lacks research:read scope
        ValueError: If research_id not found

    Scope Required: research:read
    """
    if context and not _has_scope(context, "research:read"):
        raise PermissionError("research:read scope required")

    # Get manager
    manager = _get_research_manager()

    # Call shared business logic
    status = await manager.get_research_status(research_id)

    return status.to_dict()


async def list_research_projects(
    status: Optional[str] = None,
    limit: int = 20,
    context: Optional[Any] = None
) -> List[Dict[str, Any]]:
    """List research projects for the authenticated user.

    Args:
        status: Optional filter by status (active, completed, paused)
        limit: Maximum number of projects to return (default 20, max 100)
        context: MCP context

    Returns:
        list[dict]: List of research project summaries
                    Each project includes: id, goal, domain, status,
                    hypothesis_count, created_at

    Scope Required: research:read
    """
    if context and not _has_scope(context, "research:read"):
        raise PermissionError("research:read scope required")

    if limit > 100:
        raise ValueError("Maximum 100 projects per request")

    # Get manager
    manager = _get_research_manager()

    # Call shared business logic
    projects = await manager.list_research_projects(status, limit)

    return [p.to_dict() for p in projects]


async def generate_hypotheses(
    research_id: str,
    count: int = 10,
    method: str = "literature_based",
    context: Optional[Any] = None
) -> List[Dict[str, Any]]:
    """Generate new hypotheses for a research project.

    This tool creates novel scientific hypotheses using various generation
    strategies. Each hypothesis includes a summary, rationale, experimental
    protocol, and literature grounding.

    Args:
        research_id: Research project identifier
        count: Number of hypotheses to generate (default 10, max 50)
        method: Generation method
                - "literature_based": Extract from scientific literature
                - "debate": Generate through simulated expert debate
                - "assumptions": Challenge existing assumptions
                - "expansion": Expand on existing high-scoring hypotheses
        context: MCP context

    Returns:
        list[dict]: Generated hypotheses
                    Each hypothesis includes:
                    - id: Unique identifier
                    - summary: Concise description (50-100 words)
                    - rationale: Scientific justification
                    - experimental_protocol: Validation approach
                    - elo_score: Initial rating (1000)
                    - status: "pending"

    Raises:
        PermissionError: If user lacks hypotheses:generate scope
        ValueError: If count > 50 or invalid method
        RuntimeError: If research_id not found

    Scope Required: hypotheses:generate
    """
    if context and not _has_scope(context, "hypotheses:generate"):
        raise PermissionError("hypotheses:generate scope required")

    if count > 50:
        raise ValueError("Maximum 50 hypotheses per generation")

    valid_methods = ["literature_based", "debate", "assumptions", "expansion"]
    if method not in valid_methods:
        raise ValueError(f"Invalid method. Must be one of: {', '.join(valid_methods)}")

    # Get manager
    from src.managers.hypotheses import HypothesisManager
    manager = _get_hypothesis_manager()

    # Call shared business logic
    hypotheses = await manager.generate_hypotheses(research_id, count, method)

    # Log action
    if context:
        await _log_action(context, "generate_hypotheses", {
            "research_id": research_id,
            "count": count,
            "method": method
        })

    return hypotheses


async def list_hypotheses(
    research_id: str,
    status: Optional[str] = None,
    min_elo: Optional[float] = None,
    limit: int = 50,
    context: Optional[Any] = None
) -> List[Dict[str, Any]]:
    """List hypotheses for a research project.

    Args:
        research_id: Research project identifier
        status: Optional filter by status (pending, reviewed, evolved)
        min_elo: Optional minimum ELO score
        limit: Maximum results (default 50, max 200)
        context: MCP context

    Returns:
        list[dict]: Hypotheses sorted by ELO score (descending)

    Scope Required: hypotheses:generate OR research:read
    """
    if context and not (_has_scope(context, "hypotheses:generate") or
                        _has_scope(context, "research:read")):
        raise PermissionError("hypotheses:generate or research:read scope required")

    if limit > 200:
        raise ValueError("Maximum 200 hypotheses per request")

    # Get manager
    manager = _get_hypothesis_manager()

    # Call shared business logic
    hypotheses = await manager.list_hypotheses(research_id, status, min_elo, limit)

    return hypotheses


async def evolve_hypothesis(
    hypothesis_id: str,
    strategy: str = "refine",
    context: Optional[Any] = None
) -> Dict[str, Any]:
    """Evolve an existing hypothesis using specified strategy.

    Evolution strategies improve hypotheses through different approaches,
    creating new variations while preserving the core insight.

    Args:
        hypothesis_id: Hypothesis identifier to evolve
        strategy: Evolution strategy
                  - "refine": Improve specificity and testability
                  - "combine": Merge with complementary hypothesis
                  - "simplify": Reduce complexity while preserving insight
                  - "paradigm_shift": Challenge fundamental assumptions
        context: MCP context

    Returns:
        dict: Evolved hypothesis with new ID
              Original hypothesis remains in system for comparison

    Scope Required: hypotheses:generate
    """
    if context and not _has_scope(context, "hypotheses:generate"):
        raise PermissionError("hypotheses:generate scope required")

    valid_strategies = ["refine", "combine", "simplify", "paradigm_shift"]
    if strategy not in valid_strategies:
        raise ValueError(f"Invalid strategy. Must be one of: {', '.join(valid_strategies)}")

    # Get manager
    manager = _get_hypothesis_manager()

    # Call shared business logic
    evolved = await manager.evolve_hypothesis(hypothesis_id, strategy)

    # Log action
    if context:
        await _log_action(context, "evolve_hypothesis", {
            "hypothesis_id": hypothesis_id,
            "strategy": strategy,
            "evolved_id": evolved.get("id")
        })

    return evolved


async def review_hypothesis(
    hypothesis_id: str,
    review_type: str = "initial",
    context: Optional[Any] = None
) -> Dict[str, Any]:
    """Review and evaluate a hypothesis.

    The system conducts a thorough scientific review using multiple
    criteria including plausibility, novelty, testability, and safety.

    Args:
        hypothesis_id: Hypothesis to review
        review_type: Type of review
                     - "initial": Quick initial assessment
                     - "deep_verification": Thorough literature-based review
                     - "simulation": Simulated experimental outcomes
        context: MCP context

    Returns:
        dict: Review results
              {
                  "review_id": str,
                  "hypothesis_id": str,
                  "review_type": str,
                  "scores": {
                      "plausibility": float,  # 0.0-1.0
                      "novelty": float,
                      "testability": float,
                      "safety": float,
                      "overall": float
                  },
                  "strengths": list[str],
                  "weaknesses": list[str],
                  "recommendations": list[str],
                  "citations": list[str],
                  "created_at": str
              }

    Scope Required: reviews:write
    """
    if context and not _has_scope(context, "reviews:write"):
        raise PermissionError("reviews:write scope required")

    valid_types = ["initial", "deep_verification", "simulation"]
    if review_type not in valid_types:
        raise ValueError(f"Invalid review_type. Must be one of: {', '.join(valid_types)}")

    # Get manager
    from src.managers.review import ReviewManager
    manager = _get_review_manager()

    # Call shared business logic
    review = await manager.create_review(hypothesis_id, review_type)

    # Log action
    if context:
        await _log_action(context, "review_hypothesis", {
            "hypothesis_id": hypothesis_id,
            "review_type": review_type,
            "review_id": review.get("id")
        })

    return review


async def get_results(
    research_id: str,
    format: str = "summary",
    top_n: int = 10,
    context: Optional[Any] = None
) -> Dict[str, Any]:
    """Get research results for a project.

    Args:
        research_id: Research project identifier
        format: Result format
                - "summary": Executive summary with top hypotheses
                - "detailed": Full hypotheses with protocols
                - "nih_aims": NIH Specific Aims page format
        top_n: Number of top hypotheses to include (default 10)
        context: MCP context

    Returns:
        dict: Research results formatted per spec 019 (Output Formats)

    Scope Required: research:read AND hypotheses:generate
    """
    if context and not (_has_scope(context, "research:read") and
                        _has_scope(context, "hypotheses:generate")):
        raise PermissionError("research:read and hypotheses:generate scopes required")

    valid_formats = ["summary", "detailed", "nih_aims"]
    if format not in valid_formats:
        raise ValueError(f"Invalid format. Must be one of: {', '.join(valid_formats)}")

    # Get managers
    research_manager = _get_research_manager()
    hypothesis_manager = _get_hypothesis_manager()

    # Get research status
    status = await research_manager.get_research_status(research_id)

    # Get top hypotheses
    hypotheses = await hypothesis_manager.list_hypotheses(
        research_id=research_id,
        limit=top_n
    )

    # Build results based on format
    if format == "summary":
        results = {
            "research_id": research_id,
            "goal": status.goal,
            "status": status.status,
            "progress": status.progress,
            "executive_summary": _generate_executive_summary(status, hypotheses),
            "top_hypotheses": hypotheses[:top_n]
        }
    elif format == "detailed":
        results = {
            "research_id": research_id,
            "goal": status.goal,
            "status": status.status,
            "progress": status.progress,
            "hypotheses": hypotheses[:top_n]
        }
    else:  # nih_aims
        results = {
            "research_id": research_id,
            "goal": status.goal,
            "nih_aims": _generate_nih_aims(status, hypotheses)
        }

    return results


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


async def _log_action(context: Any, action: str, parameters: Dict[str, Any]) -> None:
    """Log action for audit trail.

    Args:
        context: MCP context
        action: Action name
        parameters: Action parameters
    """
    if hasattr(context, 'log_action'):
        await context.log_action(action, parameters)
    else:
        logger.info(f"Action: {action}, Parameters: {parameters}")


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
    # For now, create instances directly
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


def _get_review_manager():
    """Get ReviewManager instance.

    Returns:
        ReviewManager: Initialized manager
    """
    from src.managers.review import ReviewManager
    from src.core.context_memory import ContextMemory

    # TODO: Replace with proper dependency injection
    context_memory = ContextMemory()

    return ReviewManager(context_memory)


def _generate_executive_summary(status, hypotheses: List[Dict[str, Any]]) -> str:
    """Generate executive summary for research results.

    Args:
        status: Research status
        hypotheses: List of top hypotheses

    Returns:
        str: Executive summary
    """
    summary_parts = [
        f"Research on '{status.goal}' has generated {status.hypotheses_generated} hypotheses.",
        f"Progress: {status.progress * 100:.0f}% complete.",
        f"Top {len(hypotheses)} hypotheses have been identified and ranked."
    ]

    if hypotheses:
        top = hypotheses[0]
        summary_parts.append(
            f"Leading hypothesis (ELO: {top.get('elo_score', 'N/A')}): {top.get('summary', 'N/A')}"
        )

    return " ".join(summary_parts)


def _generate_nih_aims(status, hypotheses: List[Dict[str, Any]]) -> str:
    """Generate NIH Specific Aims page.

    Args:
        status: Research status
        hypotheses: List of top hypotheses

    Returns:
        str: NIH Specific Aims formatted text
    """
    # Placeholder for NIH formatting per spec 019
    aims = f"""
# Specific Aims

**Research Goal**: {status.goal}

## Background

This research has identified {len(hypotheses)} promising hypotheses through
systematic hypothesis generation, evaluation, and ranking.

## Specific Aims

"""

    for i, hyp in enumerate(hypotheses[:3], 1):
        aims += f"""
### Aim {i}: {hyp.get('summary', 'N/A')}

{hyp.get('rationale', 'N/A')}

**Experimental Approach**: {hyp.get('experimental_protocol', 'N/A')}

"""

    return aims.strip()


# Export all tools
__all__ = [
    "start_research",
    "get_research_status",
    "list_research_projects",
    "generate_hypotheses",
    "list_hypotheses",
    "evolve_hypothesis",
    "review_hypothesis",
    "get_results"
]
