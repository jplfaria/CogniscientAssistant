"""
CLI Managers

Business logic managers for CLI operations.
Shared between CLI and MCP interfaces.
"""

from src.cli.managers.research import ResearchManager
from src.cli.managers.hypothesis import HypothesisManager
from src.cli.managers.review import ReviewManager

__all__ = ["ResearchManager", "HypothesisManager", "ReviewManager"]
