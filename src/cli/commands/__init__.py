"""
CLI Commands

Subcommand implementations for the AI Co-Scientist CLI.
"""

# Import commands to register them with the main app
from src.cli.commands import research, hypotheses

__all__ = ["research", "hypotheses"]
