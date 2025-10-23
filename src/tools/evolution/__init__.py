"""Evolution agent tool handlers.

This module provides tool handlers for hypothesis evolution operations,
enabling LLM-driven selective data loading for enhancement, combination,
simplification, and paradigm-shift evolution strategies.
"""

from src.tools.evolution.weakness_analysis import (
    GetHypothesisWeaknessesTool,
    SearchImprovementEvidenceTool
)
from src.tools.evolution.hypothesis_selection import (
    GetComplementaryHypothesesTool
)
from src.tools.evolution.validation import (
    ValidateEvolvedHypothesisTool,
    GetEvolutionPrecedentsTool
)

__all__ = [
    'GetHypothesisWeaknessesTool',
    'SearchImprovementEvidenceTool',
    'GetComplementaryHypothesesTool',
    'ValidateEvolvedHypothesisTool',
    'GetEvolutionPrecedentsTool',
]
