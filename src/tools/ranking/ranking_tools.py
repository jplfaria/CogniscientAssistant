"""Tool handlers for ranking-related operations.

These tools support the Ranking Agent's tournament-based hypothesis comparison
system, enabling selective data loading, Elo rating management, and match
result tracking.
"""

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class GetHypothesisDetailsTool:
    """Fetch hypothesis details for tournament comparison.

    Provides selective loading to minimize token usage during tournaments.
    LLM can request only the data needed for each specific comparison.
    """

    def __init__(self, context_memory):
        """Initialize tool with context memory.

        Args:
            context_memory: ContextMemory instance for data access
        """
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                hypothesis_id: str - ID of hypothesis to fetch (required)
                include_embedding: bool - Include embedding vector (default: False)

        Returns:
            Tool execution result:
            On success:
                {
                    "hypothesis_id": str,
                    "content": str,
                    "domain": str,
                    "elo_rating": float,
                    "win_count": int,
                    "loss_count": int,
                    "match_count": int,
                    "created_at": str,
                    "embedding": list (if include_embedding=True)
                }
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            hypothesis_id = parameters["hypothesis_id"]
            include_embedding = parameters.get("include_embedding", False)

            logger.info(f"Fetching hypothesis details for {hypothesis_id}")

            # Get hypothesis from context memory
            hypothesis = await self.context_memory.get_hypothesis(hypothesis_id)

            if not hypothesis:
                return {
                    "error": f"Hypothesis {hypothesis_id} not found",
                    "error_type": "not_found",
                    "can_retry": False
                }

            # Build base result
            result = {
                "hypothesis_id": str(hypothesis.id),
                "content": hypothesis.summary,
                "full_description": hypothesis.full_description,
                "domain": hypothesis.category.value,
                "elo_rating": hypothesis.elo_rating or 1200.0,
                "win_count": 0,  # Will be calculated from match history
                "loss_count": 0,
                "match_count": 0,
                "created_at": hypothesis.created_at.isoformat()
            }

            # Calculate win/loss counts from match history
            matches = await self.context_memory.get_match_history(hypothesis_id)
            if matches:
                result["match_count"] = len(matches)
                result["win_count"] = sum(
                    1 for m in matches
                    if m.get("winner_id") == hypothesis_id
                )
                result["loss_count"] = result["match_count"] - result["win_count"]

            # Optionally include embedding
            if include_embedding and hasattr(hypothesis, 'embedding'):
                result["embedding"] = hypothesis.embedding

            return result

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Tool execution failed: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


class GetHypothesisReviewsTool:
    """Fetch reviews for a hypothesis, optionally filtered by type.

    Enables LLM to access review scores and feedback when tournament
    comparisons need deeper analysis beyond basic Elo ratings.
    """

    def __init__(self, context_memory):
        """Initialize tool with context memory.

        Args:
            context_memory: ContextMemory instance for data access
        """
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                hypothesis_id: str - ID of hypothesis (required)
                review_type: str - Filter by review type (optional)
                    Options: "novelty", "correctness", "testability", or None for all

        Returns:
            List of review dictionaries or error dict:
            On success:
                [
                    {
                        "review_id": str,
                        "review_type": str,
                        "score": float,
                        "critique": str,
                        "strengths": list[str],
                        "weaknesses": list[str]
                    },
                    ...
                ]
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            hypothesis_id = parameters["hypothesis_id"]
            review_type = parameters.get("review_type")

            logger.info(
                f"Fetching reviews for {hypothesis_id}, "
                f"type filter: {review_type or 'all'}"
            )

            # Get reviews from context memory
            reviews = await self.context_memory.get_reviews(hypothesis_id)

            if not reviews:
                # Return empty list, not an error (no reviews is valid state)
                return []

            # Filter by type if specified
            if review_type:
                reviews = [
                    r for r in reviews
                    if r.get("review_type") == review_type
                ]

            # Format reviews for LLM consumption
            formatted_reviews = []
            for review in reviews:
                formatted_reviews.append({
                    "review_id": str(review.get("id", "unknown")),
                    "review_type": review.get("review_type", "unknown"),
                    "score": review.get("overall_score", 0.0),
                    "critique": review.get("critique", ""),
                    "strengths": review.get("strengths", []),
                    "weaknesses": review.get("weaknesses", [])
                })

            return formatted_reviews

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Failed to fetch reviews: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


class GetSimilarHypothesesTool:
    """Find hypotheses similar to a given hypothesis using proximity graph.

    Enables prioritization of meaningful tournament matches by identifying
    similar hypotheses that can be effectively compared.
    """

    def __init__(self, proximity_agent):
        """Initialize tool with proximity agent.

        Args:
            proximity_agent: ProximityAgent instance for similarity searches
        """
        self.proximity_agent = proximity_agent

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                hypothesis_id: str - ID of hypothesis (required)
                min_similarity: float - Minimum similarity threshold (default: 0.7)
                limit: int - Maximum results to return (default: 5)

        Returns:
            List of similar hypothesis dictionaries or error dict:
            On success:
                [
                    {
                        "hypothesis_id": str,
                        "similarity_score": float,
                        "content_preview": str
                    },
                    ...
                ]
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            hypothesis_id = parameters["hypothesis_id"]
            min_similarity = parameters.get("min_similarity", 0.7)
            limit = parameters.get("limit", 5)

            logger.info(
                f"Finding similar hypotheses to {hypothesis_id}, "
                f"min_similarity={min_similarity}, limit={limit}"
            )

            # Get neighbors from proximity agent
            # Note: Actual ProximityAgent implementation may vary
            neighbors = await self.proximity_agent.get_neighbors(
                hypothesis_id=hypothesis_id,
                min_similarity=min_similarity,
                limit=limit
            )

            if not neighbors:
                return []

            # Format neighbors for LLM
            formatted_neighbors = []
            for neighbor in neighbors:
                formatted_neighbors.append({
                    "hypothesis_id": neighbor.get("hypothesis_id"),
                    "similarity_score": neighbor.get("similarity", 0.0),
                    "content_preview": neighbor.get("content", "")[:200]  # First 200 chars
                })

            return formatted_neighbors

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Failed to fetch similar hypotheses: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


class GetMatchHistoryTool:
    """Fetch tournament match history for a hypothesis.

    Enables analysis of performance trends and historical tournament results
    to inform future match selections and rating predictions.
    """

    def __init__(self, context_memory):
        """Initialize tool with context memory.

        Args:
            context_memory: ContextMemory instance for data access
        """
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                hypothesis_id: str - ID of hypothesis (required)
                limit: int - Maximum results to return (default: 10)

        Returns:
            List of match dictionaries or error dict:
            On success:
                [
                    {
                        "match_id": str,
                        "opponent_id": str,
                        "result": "WIN" | "LOSS",
                        "elo_before": float,
                        "elo_after": float,
                        "date": str
                    },
                    ...
                ]
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            hypothesis_id = parameters["hypothesis_id"]
            limit = parameters.get("limit", 10)

            logger.info(f"Fetching match history for {hypothesis_id}, limit={limit}")

            # Get match history from context memory
            matches = await self.context_memory.get_match_history(hypothesis_id)

            if not matches:
                return []

            # Sort by date (most recent first) and limit
            matches = sorted(
                matches,
                key=lambda m: m.get("created_at", ""),
                reverse=True
            )[:limit]

            # Format matches for LLM
            formatted_matches = []
            for match in matches:
                winner_id = match.get("winner_id")
                result = "WIN" if winner_id == hypothesis_id else "LOSS"

                # Determine opponent ID
                h1_id = match.get("hypothesis_1_id")
                h2_id = match.get("hypothesis_2_id")
                opponent_id = h2_id if h1_id == hypothesis_id else h1_id

                formatted_matches.append({
                    "match_id": str(match.get("id", "unknown")),
                    "opponent_id": opponent_id,
                    "result": result,
                    "elo_before": match.get("elo_before", 1200.0),
                    "elo_after": match.get("elo_after", 1200.0),
                    "date": match.get("created_at", datetime.now().isoformat())
                })

            return formatted_matches

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Failed to fetch match history: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


class UpdateEloRatingTool:
    """Calculate and update Elo ratings for tournament match results.

    Implements standard Elo rating algorithm with configurable K-factor
    for rating updates based on match outcomes.
    """

    def __init__(self, context_memory):
        """Initialize tool with context memory.

        Args:
            context_memory: ContextMemory instance for data access and updates
        """
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                winner_id: str - ID of winning hypothesis (required)
                loser_id: str - ID of losing hypothesis (required)
                k_factor: int - Elo K-factor for rating change (default: 32)

        Returns:
            Tool execution result:
            On success:
                {
                    "winner": {
                        "hypothesis_id": str,
                        "old_elo": float,
                        "new_elo": float,
                        "change": float
                    },
                    "loser": {
                        "hypothesis_id": str,
                        "old_elo": float,
                        "new_elo": float,
                        "change": float
                    }
                }
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            winner_id = parameters["winner_id"]
            loser_id = parameters["loser_id"]
            k_factor = parameters.get("k_factor", 32)

            logger.info(
                f"Updating Elo ratings: {winner_id} beats {loser_id}, "
                f"K={k_factor}"
            )

            # Get current ratings
            winner = await self.context_memory.get_hypothesis(winner_id)
            loser = await self.context_memory.get_hypothesis(loser_id)

            if not winner:
                return {
                    "error": f"Winner hypothesis {winner_id} not found",
                    "error_type": "not_found",
                    "can_retry": False
                }

            if not loser:
                return {
                    "error": f"Loser hypothesis {loser_id} not found",
                    "error_type": "not_found",
                    "can_retry": False
                }

            # Get current Elo ratings
            winner_elo = winner.elo_rating or 1200.0
            loser_elo = loser.elo_rating or 1200.0

            # Calculate expected scores using Elo formula
            expected_winner = 1 / (1 + 10 ** ((loser_elo - winner_elo) / 400))
            expected_loser = 1 - expected_winner

            # Calculate new ratings
            # Winner gets actual score of 1, expected was expected_winner
            new_winner_elo = winner_elo + k_factor * (1 - expected_winner)
            # Loser gets actual score of 0, expected was expected_loser
            new_loser_elo = loser_elo + k_factor * (0 - expected_loser)

            # Update in context memory
            await self.context_memory.update_elo_rating(winner_id, new_winner_elo)
            await self.context_memory.update_elo_rating(loser_id, new_loser_elo)

            return {
                "winner": {
                    "hypothesis_id": winner_id,
                    "old_elo": winner_elo,
                    "new_elo": new_winner_elo,
                    "change": new_winner_elo - winner_elo
                },
                "loser": {
                    "hypothesis_id": loser_id,
                    "old_elo": loser_elo,
                    "new_elo": new_loser_elo,
                    "change": new_loser_elo - loser_elo
                }
            }

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Failed to update Elo ratings: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


class RecordMatchResultTool:
    """Record tournament match result to context memory.

    Persists match outcomes including debate details, winner determination,
    and rationale for audit trail and future analysis.
    """

    def __init__(self, context_memory):
        """Initialize tool with context memory.

        Args:
            context_memory: ContextMemory instance for data storage
        """
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM
                hypothesis_1_id: str - First hypothesis ID (required)
                hypothesis_2_id: str - Second hypothesis ID (required)
                winner_id: str - Winner hypothesis ID (required)
                debate_summary: str - Summary of debate (required)
                rationale: str - Rationale for decision (required)

        Returns:
            Tool execution result:
            On success:
                {
                    "match_id": str,
                    "status": "recorded",
                    "timestamp": str
                }
            On error:
                {
                    "error": str,
                    "error_type": str,
                    "can_retry": bool
                }
        """
        try:
            hypothesis_1_id = parameters["hypothesis_1_id"]
            hypothesis_2_id = parameters["hypothesis_2_id"]
            winner_id = parameters["winner_id"]
            debate_summary = parameters["debate_summary"]
            rationale = parameters["rationale"]

            logger.info(
                f"Recording match result: {hypothesis_1_id} vs {hypothesis_2_id}, "
                f"winner={winner_id}"
            )

            # Validate winner_id is one of the participants
            if winner_id not in [hypothesis_1_id, hypothesis_2_id]:
                return {
                    "error": "Winner must be one of the match participants",
                    "error_type": "validation_error",
                    "can_retry": True
                }

            # Get current Elo ratings for recording
            h1 = await self.context_memory.get_hypothesis(hypothesis_1_id)
            h2 = await self.context_memory.get_hypothesis(hypothesis_2_id)

            if not h1 or not h2:
                missing = hypothesis_1_id if not h1 else hypothesis_2_id
                return {
                    "error": f"Hypothesis {missing} not found",
                    "error_type": "not_found",
                    "can_retry": False
                }

            # Create match result record
            match_result = {
                "id": str(datetime.now().timestamp()),  # Simple ID for now
                "hypothesis_1_id": hypothesis_1_id,
                "hypothesis_2_id": hypothesis_2_id,
                "winner_id": winner_id,
                "loser_id": hypothesis_2_id if winner_id == hypothesis_1_id else hypothesis_1_id,
                "debate_summary": debate_summary,
                "rationale": rationale,
                "elo_before": {
                    hypothesis_1_id: h1.elo_rating or 1200.0,
                    hypothesis_2_id: h2.elo_rating or 1200.0
                },
                "created_at": datetime.now().isoformat()
            }

            # Store match result
            match_id = await self.context_memory.save_match_result(match_result)

            return {
                "match_id": match_id,
                "status": "recorded",
                "timestamp": match_result["created_at"]
            }

        except KeyError as e:
            logger.error(f"Missing required parameter: {e}")
            return {
                "error": f"Missing required parameter: {str(e)}",
                "error_type": "validation_error",
                "can_retry": True
            }
        except Exception as e:
            logger.error(f"Tool execution failed: {e}", exc_info=True)
            return {
                "error": f"Failed to record match: {str(e)}",
                "error_type": "execution_error",
                "can_retry": False
            }


# Tool metadata for registration
RANKING_TOOLS = {
    "get_hypothesis_details": {
        "handler_class": GetHypothesisDetailsTool,
        "description": """Fetch hypothesis details for tournament comparison.

Use this tool when you need to:
- Compare two hypotheses in a tournament match
- Check Elo ratings before a match
- Analyze hypothesis content for debate
- Review win/loss records

Do NOT use this tool for:
- Fetching reviews (use get_hypothesis_reviews)
- Finding similar hypotheses (use get_similar_hypotheses)

Parameters:
- hypothesis_id (required): ID of hypothesis to fetch
- include_embedding (optional): Include embedding vector (default: False)
""",
        "parameters": {
            "type": "object",
            "properties": {
                "hypothesis_id": {
                    "type": "string",
                    "description": "ID of hypothesis to fetch"
                },
                "include_embedding": {
                    "type": "boolean",
                    "description": "Include embedding vector",
                    "default": False
                }
            },
            "required": ["hypothesis_id"]
        }
    },
    "get_hypothesis_reviews": {
        "handler_class": GetHypothesisReviewsTool,
        "description": """Fetch reviews for a hypothesis, optionally filtered by type.

Use this tool when you need to:
- Access review scores during tournament comparison
- Check novelty/correctness assessments
- Review feedback for debate preparation
- Filter reviews by specific type

Parameters:
- hypothesis_id (required): ID of hypothesis
- review_type (optional): Filter by "novelty", "correctness", "testability", or None for all
""",
        "parameters": {
            "type": "object",
            "properties": {
                "hypothesis_id": {
                    "type": "string",
                    "description": "ID of hypothesis"
                },
                "review_type": {
                    "type": "string",
                    "enum": ["novelty", "correctness", "testability"],
                    "description": "Type of reviews to fetch"
                }
            },
            "required": ["hypothesis_id"]
        }
    },
    "get_similar_hypotheses": {
        "handler_class": GetSimilarHypothesesTool,
        "description": """Find hypotheses similar to a given hypothesis.

Use this tool when you need to:
- Prioritize tournament matches with similar hypotheses
- Find precedents during debate
- Understand hypothesis cluster context

Parameters:
- hypothesis_id (required): ID of hypothesis
- min_similarity (optional): Minimum similarity threshold (default: 0.7)
- limit (optional): Maximum results (default: 5)
""",
        "parameters": {
            "type": "object",
            "properties": {
                "hypothesis_id": {
                    "type": "string",
                    "description": "ID of hypothesis"
                },
                "min_similarity": {
                    "type": "number",
                    "description": "Minimum similarity score (0.0-1.0)",
                    "default": 0.7,
                    "minimum": 0.0,
                    "maximum": 1.0
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results to return",
                    "default": 5,
                    "minimum": 1,
                    "maximum": 50
                }
            },
            "required": ["hypothesis_id"]
        }
    },
    "get_match_history": {
        "handler_class": GetMatchHistoryTool,
        "description": """Fetch tournament match history for a hypothesis.

Use this tool when you need to:
- Check past performance trends
- Analyze Elo rating progression
- Review previous match outcomes
- Understand tournament context

Parameters:
- hypothesis_id (required): ID of hypothesis
- limit (optional): Maximum results (default: 10)
""",
        "parameters": {
            "type": "object",
            "properties": {
                "hypothesis_id": {
                    "type": "string",
                    "description": "ID of hypothesis"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results to return",
                    "default": 10,
                    "minimum": 1,
                    "maximum": 100
                }
            },
            "required": ["hypothesis_id"]
        }
    },
    "update_elo_rating": {
        "handler_class": UpdateEloRatingTool,
        "description": """Calculate and update Elo ratings for match result.

Use this tool when you need to:
- Update ratings after tournament match
- Apply Elo algorithm to match outcome
- Record rating changes

Parameters:
- winner_id (required): ID of winning hypothesis
- loser_id (required): ID of losing hypothesis
- k_factor (optional): Elo K-factor (default: 32)
""",
        "parameters": {
            "type": "object",
            "properties": {
                "winner_id": {
                    "type": "string",
                    "description": "ID of winning hypothesis"
                },
                "loser_id": {
                    "type": "string",
                    "description": "ID of losing hypothesis"
                },
                "k_factor": {
                    "type": "integer",
                    "description": "Elo K-factor for rating changes",
                    "default": 32,
                    "minimum": 10,
                    "maximum": 64
                }
            },
            "required": ["winner_id", "loser_id"]
        }
    },
    "record_match_result": {
        "handler_class": RecordMatchResultTool,
        "description": """Record tournament match result to context memory.

Use this tool when you need to:
- Save match outcome for audit trail
- Record debate summary and rationale
- Persist match data for analysis

Parameters:
- hypothesis_1_id (required): First hypothesis ID
- hypothesis_2_id (required): Second hypothesis ID
- winner_id (required): Winner hypothesis ID
- debate_summary (required): Summary of debate
- rationale (required): Rationale for decision
""",
        "parameters": {
            "type": "object",
            "properties": {
                "hypothesis_1_id": {
                    "type": "string",
                    "description": "First hypothesis ID"
                },
                "hypothesis_2_id": {
                    "type": "string",
                    "description": "Second hypothesis ID"
                },
                "winner_id": {
                    "type": "string",
                    "description": "Winner hypothesis ID"
                },
                "debate_summary": {
                    "type": "string",
                    "description": "Summary of debate"
                },
                "rationale": {
                    "type": "string",
                    "description": "Rationale for decision"
                }
            },
            "required": [
                "hypothesis_1_id",
                "hypothesis_2_id",
                "winner_id",
                "debate_summary",
                "rationale"
            ]
        }
    }
}
