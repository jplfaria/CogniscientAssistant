"""Agent implementations for the AI Co-Scientist system."""

from .evolution import EvolutionAgent
from .generation import GenerationAgent
from .ranking import RankingAgent
from .reflection import ReflectionAgent
from .supervisor import SupervisorAgent

__all__ = [
    'EvolutionAgent',
    'GenerationAgent',
    'RankingAgent',
    'ReflectionAgent',
    'SupervisorAgent',
]