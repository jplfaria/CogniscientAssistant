"""Business logic layer managers for AI Co-Scientist.

This module provides manager classes that encapsulate business logic
and coordinate between agents, context memory, and task queue.
These managers are shared by both CLI and MCP interfaces.
"""

from src.managers.research import ResearchManager
from src.managers.hypotheses import HypothesisManager

__all__ = ["ResearchManager", "HypothesisManager"]
