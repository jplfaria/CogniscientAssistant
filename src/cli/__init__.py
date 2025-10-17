"""
AI Co-Scientist CLI Interface

Command-line interface for the AI Co-Scientist system.
Enables expert developers and researchers to interact with the system
through terminal commands.
"""

from src.cli.main import app, main

# Import commands to register them
from src.cli.commands import research, hypotheses

__all__ = ["app", "main", "research", "hypotheses"]
