"""Agent implementations for the AI Co-Scientist system."""

from .evolution import EvolutionAgent
from .generation import GenerationAgent
from .meta_review import MetaReviewAgent
from .proximity import ProximityAgent
from .ranking import RankingAgent
from .reflection import ReflectionAgent
from .supervisor import SupervisorAgent

__all__ = [
    'EvolutionAgent',
    'GenerationAgent',
    'MetaReviewAgent',
    'ProximityAgent',
    'RankingAgent',
    'ReflectionAgent',
    'SupervisorAgent',
]