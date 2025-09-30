"""Agent implementations for the AI Co-Scientist system."""

from .generation import GenerationAgent
from .reflection import ReflectionAgent
from .supervisor import SupervisorAgent

__all__ = [
    'GenerationAgent',
    'ReflectionAgent',
    'SupervisorAgent',
]