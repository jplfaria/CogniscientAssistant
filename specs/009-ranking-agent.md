# Ranking Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Context Memory, Proximity Agent  
**Prerequisites**: 
- Read: 007-generation-agent.md
- Read: 008-reflection-agent.md  
- Read: 011-proximity-agent.md (when available)
- Understand: Elo rating system concepts

## Overview

The Ranking Agent evaluates and prioritizes hypotheses through a tournament-based comparison system. It maintains Elo ratings for all hypotheses and conducts pairwise comparisons to determine relative scientific merit based on novelty, correctness, and testability.

## Core Behaviors

### Tournament Management
- Maintains an Elo-based rating system for all hypotheses
- Organizes pairwise hypothesis comparisons
- Prioritizes matches between similar hypotheses using proximity data
- Updates ratings based on comparison outcomes

### Scientific Debate Simulation
- Conducts multi-turn scientific debates for top-ranked hypotheses
- Performs single-turn comparisons for lower-ranked hypotheses
- Evaluates debates based on scientific merit criteria
- Generates structured debate outcomes with rationale

### Rating Maintenance
- Assigns initial Elo rating of 1200 to new hypotheses
- Updates ratings after each comparison using standard Elo formulas
- Maintains win/loss records for each hypothesis
- Tracks tournament participation history

## Inputs

### From Supervisor Agent
```
Input Structure:
  - task_type: "evaluate_hypotheses"
  - hypotheses_to_rank: List[hypothesis_id]
  - tournament_config:
    - max_comparisons: integer (resource limit)
    - debate_depth: "multi_turn" | "single_turn"
    - priority_threshold: float (Elo rating for multi-turn debates)
  - context_requirements:
    - include_proximity: boolean
    - include_reviews: boolean
```

### From Context Memory
```
Retrieved Data:
  - hypothesis_pool:
    - hypothesis_id: string
    - current_elo: float
    - win_count: integer
    - loss_count: integer
    - last_evaluated: timestamp
    - content: hypothesis details
  - tournament_state:
    - active_matches: List[match_id]
    - completed_matches: List[match_result]
```

### From Proximity Agent
```
Similarity Data:
  - similarity_graph:
    - hypothesis_pairs: List[{h1_id, h2_id, similarity_score}]
  - clusters:
    - cluster_id: string
    - member_hypotheses: List[hypothesis_id]
```

## Outputs

### Tournament Results
```
Output Structure:
  - updated_ratings:
    - hypothesis_id: string
    - new_elo: float
    - previous_elo: float
    - matches_played: integer
  - match_results:
    - match_id: string
    - hypothesis_1: hypothesis_id
    - hypothesis_2: hypothesis_id
    - winner: hypothesis_id
    - debate_summary: string
    - decision_rationale: string
```

### Ranking Report
```
Ranking Structure:
  - ranked_hypotheses: List[
      - rank: integer
      - hypothesis_id: string
      - elo_rating: float
      - win_rate: float
      - key_strengths: List[string]
    ]
  - tournament_metadata:
    - total_matches: integer
    - convergence_metric: float
    - computation_time: duration
```

## Behavioral Contracts

### Tournament Execution
- MUST compare each hypothesis at least once when resources allow
- MUST use proximity data to prioritize similar hypothesis comparisons
- MUST apply multi-turn debates only for hypotheses above priority_threshold
- MUST update Elo ratings immediately after each match
- MUST NOT compare a hypothesis against itself

### Scientific Evaluation
- MUST evaluate based on novelty, correctness, and testability
- MUST generate debate content that reflects scientific discourse
- MUST provide clear rationale for each comparison outcome
- SHOULD mitigate ordering bias through structured debate format
- SHOULD ensure consistent evaluation criteria across all matches

### Rating System
- MUST initialize new hypotheses with Elo rating of 1200
- MUST use standard Elo K-factor (typically 32) for rating updates
- MUST maintain monotonic consistency in rankings
- MUST preserve rating history for audit purposes

## Interaction Protocols

### With Supervisor Agent
```
1. Receive evaluation task with hypothesis list
2. Acknowledge task and estimate completion time
3. Report progress at 25%, 50%, 75% completion
4. Submit final rankings with full tournament results
5. Update task status to "completed"
```

### With Context Memory
```
1. Query current hypothesis pool and ratings
2. Lock hypotheses being evaluated
3. Write match results after each comparison
4. Update Elo ratings atomically
5. Release locks after evaluation
```

### With Proximity Agent
```
1. Request similarity graph for hypothesis set
2. Use similarity scores to create match priority queue
3. Prefer matches between hypotheses with similarity > 0.7
4. Fall back to random matching if no similar pairs available
```

## Examples

### Example 1: Multi-turn Scientific Debate
```
Input:
  - Hypothesis A: "CRISPR-edited T cells targeting CD19/CD22 dual antigens"
  - Hypothesis B: "CAR-T cells with synthetic Notch receptors for tumor specificity"
  - Current Elo: A=1450, B=1425
  - Debate type: multi_turn

Process:
  Round 1: Opening statements highlighting key innovations
  Round 2: Cross-examination of feasibility and safety
  Round 3: Evidence presentation from literature
  Round 4: Final arguments on clinical impact

Output:
  - Winner: Hypothesis A
  - New Elo: A=1466, B=1409
  - Rationale: "Superior safety profile and established clinical precedent"
```

### Example 2: Tournament Organization
```
Input:
  - 10 new hypotheses for liver fibrosis treatment
  - Max comparisons: 20
  - Priority threshold: 1300

Process:
  1. Query proximity agent for similarity clusters
  2. Create priority queue: similar pairs > high-rated > new
  3. Conduct 15 single-turn comparisons
  4. Conduct 5 multi-turn debates for top hypotheses
  5. Update all Elo ratings

Output:
  - Top 3 hypotheses with Elo > 1250
  - Complete ranking of all 10 hypotheses
  - Tournament efficiency: 0.85 (information gain per match)
```

### Example 3: Bias Mitigation
```
Scenario: Comparing two antimicrobial resistance hypotheses

Approach:
  - Hypothesis order randomized in debate
  - Evaluation criteria explicitly stated upfront
  - Both hypotheses argue from strengths first
  - Symmetric rebuttal opportunities
  - Decision based on predefined rubric
```

## Performance Characteristics

### Computational Efficiency
- Single-turn comparison: ~30 seconds
- Multi-turn debate: ~2-3 minutes  
- Full tournament (100 hypotheses): ~20-30 minutes
- Scales as O(n log n) with hypothesis count

### Quality Metrics
- Ranking stability: >0.9 correlation after 3n comparisons
- Inter-rater agreement: >0.85 with human expert rankings
- Bias detection: <0.1 correlation with hypothesis order
- Convergence rate: Elo ratings stabilize within 5 rounds

### Resource Usage
- LLM calls: 2-8 per comparison depending on debate depth
- Memory: O(n²) for similarity matrix, O(n) for ratings
- Concurrent matches: Up to 10 parallel evaluations
- State persistence: After every 5 matches

## Convergence and Termination Conditions

### Tournament Convergence Criteria

```yaml
convergence_detection:
  elo_stability:
    metric: "Standard deviation of top 20% Elo ratings"
    threshold: "< 50 points"
    duration: "Stable for 5 consecutive iterations"
    
  ranking_stability:
    metric: "Rank correlation between iterations"
    threshold: "> 0.95 Spearman correlation"
    duration: "3 consecutive iterations"
    
  match_saturation:
    metric: "New information per match"
    threshold: "< 0.1 bits information gain"
    duration: "10 consecutive matches"
```

### Termination Triggers

```yaml
tournament_termination:
  mandatory_termination:
    - "Maximum iteration limit reached"
    - "Resource budget exhausted"
    - "User-requested stop"
    
  quality_based_termination:
    - "Top 10 hypotheses Elo > 1600"
    - "Clear separation between tiers (gap > 200 points)"
    - "Convergence criteria met"
    
  efficiency_based_termination:
    - "Diminishing returns detected"
    - "All high-value matches completed"
    - "Proximity clusters fully evaluated"
```

### Incomplete Tournament Handling

```yaml
partial_completion:
  minimum_coverage:
    - "Each hypothesis compared at least 3 times"
    - "Top 30% compared at least 10 times"
    - "All proximity pairs evaluated"
    
  graceful_termination:
    - "Complete current match round"
    - "Finalize Elo updates"
    - "Mark confidence levels on rankings"
    - "Document coverage gaps"
```

## Conflict Resolution Protocols

### Concurrent Match Conflicts

```yaml
match_scheduling_conflicts:
  hypothesis_locking:
    - "Exclusive lock during comparison"
    - "Maximum lock duration: 5 minutes"
    - "Automatic release on timeout"
    
  elo_update_synchronization:
    - "Queue Elo updates sequentially"
    - "Batch updates every 30 seconds"
    - "Maintain update order consistency"
    
  parallel_tournament_handling:
    - "Separate Elo pools per tournament"
    - "Merge strategies for combined rankings"
    - "Conflict resolution via weighted average"
```

### Rating Consistency

```yaml
rating_integrity:
  update_atomicity:
    - "Both hypotheses updated together"
    - "Rollback on partial failure"
    - "Version tracking for updates"

  conflict_detection:
    - "Check for concurrent modifications"
    - "Alert on rating anomalies"
    - "Audit trail for all changes"
```

## Tool Calling Enhancement (Phase 11)

### Why Tool Calling for Ranking?

The Ranking Agent's tournament system involves:
1. **Context-heavy comparisons** - Each debate needs full hypothesis details, reviews, and similarity data
2. **Selective data retrieval** - LLM should only load what's needed for each specific comparison
3. **Dynamic match prioritization** - System should adapt based on proximity and rating data
4. **Iterative refinement** - Debates may need additional context mid-comparison

**Problem with BAML-only approach:**
```python
# Every comparison loads ALL context upfront
async def compare_hypotheses_baml_only(h1_id: str, h2_id: str):
    # MUST load everything - can't selectively fetch
    h1 = await context.get_hypothesis(h1_id)
    h1_reviews = await context.get_reviews(h1_id)  # Might not need
    h1_neighbors = await proximity.get_neighbors(h1_id)  # Might not need
    h2 = await context.get_hypothesis(h2_id)
    h2_reviews = await context.get_reviews(h2_id)  # Might not need
    h2_neighbors = await proximity.get_neighbors(h2_id)  # Might not need

    # Pass everything to LLM - wastes tokens on unused context
    result = await b.CompareHypotheses(h1, h1_reviews, h1_neighbors, h2, ...)
```

**Token waste:** 40-60% of loaded context unused in typical comparisons.

**With tool calling:**
```python
# LLM decides what context it needs during comparison
result = await b.CompareHypothesesWithTools(
    hypothesis_1_id=h1_id,
    hypothesis_2_id=h2_id,
    debate_depth="multi_turn"
)
# LLM calls tools only for context it actually needs:
# - get_hypothesis_details(h1_id) - always needed
# - get_hypothesis_details(h2_id) - always needed
# - get_hypothesis_reviews(h1_id) - only if controversy detected
# - get_similar_hypotheses(h1_id) - only if precedent needed
```

**Benefits:**
- **40-60% token reduction** - Load only required context
- **Adaptive depth** - LLM can deep-dive into specific aspects
- **Iterative reasoning** - Can request more data mid-debate
- **Context-aware** - Different comparisons need different data

### Tool Definitions

```python
tool get_hypothesis_details(
    hypothesis_id: string,
    include_embedding: bool = False
) -> Hypothesis {
    description: "Fetch full hypothesis details including content, Elo rating, and match history"
}

tool get_hypothesis_reviews(
    hypothesis_id: string,
    review_type: string? = None  # "novelty", "correctness", "testability", or None for all
) -> Review[] {
    description: "Fetch reviews for a hypothesis, optionally filtered by review type"
}

tool get_similar_hypotheses(
    hypothesis_id: string,
    min_similarity: float = 0.7,
    limit: int = 5
) -> Hypothesis[] {
    description: "Fetch hypotheses similar to given hypothesis using proximity graph"
}

tool get_match_history(
    hypothesis_id: string,
    limit: int = 10
) -> TournamentMatch[] {
    description: "Fetch recent tournament matches for a hypothesis to understand performance trends"
}

tool get_cluster_context(
    hypothesis_id: string
) -> ClusterInfo {
    description: "Get cluster membership and cluster statistics for context"
}

tool update_elo_rating(
    winner_id: string,
    loser_id: string,
    k_factor: int = 32
) -> EloUpdate {
    description: "Calculate and apply Elo rating updates for match result"
}

tool record_match_result(
    hypothesis_1_id: string,
    hypothesis_2_id: string,
    winner_id: string,
    debate_summary: string,
    rationale: string
) -> string {  # Returns match_id
    description: "Record tournament match result with debate details"
}
```

### Enhanced BAML Functions

#### Multi-Turn Debate with Tool Calling

```baml
function CompareHypothesesWithTools(
    hypothesis_1_id: string,
    hypothesis_2_id: string,
    debate_depth: DebateDepth
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a scientific debate moderator conducting a tournament comparison.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis content and metadata
        - get_hypothesis_reviews: Fetch existing reviews (novelty, correctness, testability)
        - get_similar_hypotheses: Find similar hypotheses for precedent/context
        - get_match_history: Check how hypothesis performed in past matches
        - get_cluster_context: Understand hypothesis's cluster membership

        Evaluation criteria (equal weight):
        - Novelty: Originality and innovation
        - Correctness: Scientific validity and feasibility
        - Testability: Experimental validation potential

        {{ _.role("user") }}
        Compare hypotheses and determine winner:
        - Hypothesis 1 ID: {{ hypothesis_1_id }}
        - Hypothesis 2 ID: {{ hypothesis_2_id }}
        - Debate depth: {{ debate_depth }}

        PROCESS:
        1. Fetch both hypothesis details
        2. For multi_turn debates:
           - Conduct structured 4-round debate
           - Fetch reviews/context as needed during debate
           - Check similar hypotheses if precedent needed
        3. For single_turn debates:
           - Quick head-to-head comparison
           - Fetch reviews only if evaluation is unclear
        4. Determine winner based on evaluation criteria
        5. Provide clear rationale

        OUTPUT FORMAT:
        - winner_id: The winning hypothesis ID
        - rationale: Clear explanation of decision
        - novelty_comparison: Which scored higher and why
        - correctness_comparison: Which scored higher and why
        - testability_comparison: Which scored higher and why
        - confidence: HIGH/MEDIUM/LOW
    "#
}
```

#### Match Prioritization with Tool Calling

```baml
function PrioritizeMatchesWithTools(
    hypothesis_pool: string[],  # List of hypothesis IDs
    max_comparisons: int,
    priority_threshold: float = 1300.0
) -> MatchSchedule {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a tournament scheduler optimizing match selection for maximum information gain.

        Available tools:
        - get_hypothesis_details: Check Elo ratings and match counts
        - get_similar_hypotheses: Find similarity relationships
        - get_cluster_context: Understand cluster structure
        - get_match_history: Check if hypotheses already competed

        Prioritization strategy:
        1. Similar hypotheses (similarity > 0.7) - highest information gain
        2. High-rated vs high-rated (both > priority_threshold) - multi-turn debates
        3. New hypotheses (< 3 matches) - establish baselines
        4. Cluster leaders vs cluster leaders - identify best clusters

        {{ _.role("user") }}
        Create match schedule for tournament:
        - Available hypotheses: {{ hypothesis_pool | length }} hypotheses
        - Max comparisons: {{ max_comparisons }}
        - Priority threshold for multi-turn: {{ priority_threshold }}

        PROCESS:
        1. Fetch details for all hypotheses (Elo, match count)
        2. Identify similarity clusters
        3. Create priority queue based on strategy
        4. Ensure minimum coverage (each hypothesis matched 3+ times)
        5. Balance between exploration and exploitation

        OUTPUT FORMAT:
        - matches: List of (h1_id, h2_id, debate_depth)
        - expected_info_gain: Estimated information per match
        - coverage_gaps: Hypotheses with insufficient matches
    "#
}
```

### Tool Handler Implementations

#### Context Retrieval Handlers

```python
class GetHypothesisDetailsTool(ToolHandler):
    """Fetch hypothesis details for comparison."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Fetch hypothesis details."""
        hypothesis_id = parameters["hypothesis_id"]
        include_embedding = parameters.get("include_embedding", False)

        try:
            hypothesis = await self.context.get_hypothesis(hypothesis_id)

            result = {
                "hypothesis_id": hypothesis.id,
                "content": hypothesis.content,
                "domain": hypothesis.domain,
                "elo_rating": hypothesis.elo_rating,
                "win_count": hypothesis.win_count,
                "loss_count": hypothesis.loss_count,
                "match_count": hypothesis.win_count + hypothesis.loss_count,
                "created_at": hypothesis.created_at.isoformat()
            }

            if include_embedding:
                result["embedding"] = hypothesis.embedding

            return result

        except Exception as e:
            return {
                "error": f"Failed to fetch hypothesis: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetHypothesisReviewsTool(ToolHandler):
    """Fetch reviews for hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch reviews, optionally filtered by type."""
        hypothesis_id = parameters["hypothesis_id"]
        review_type = parameters.get("review_type")

        try:
            reviews = await self.context.get_reviews(hypothesis_id)

            # Filter by type if specified
            if review_type:
                reviews = [r for r in reviews if r.review_type == review_type]

            return [
                {
                    "review_id": r.id,
                    "review_type": r.review_type,
                    "score": r.score,
                    "critique": r.critique,
                    "strengths": r.strengths,
                    "weaknesses": r.weaknesses
                }
                for r in reviews
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch reviews: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetSimilarHypothesesTool(ToolHandler):
    """Fetch similar hypotheses using proximity graph."""

    def __init__(self, proximity_agent: ProximityAgent):
        self.proximity = proximity_agent

    async def execute(self, parameters: dict) -> List[dict]:
        """Find similar hypotheses."""
        hypothesis_id = parameters["hypothesis_id"]
        min_similarity = parameters.get("min_similarity", 0.7)
        limit = parameters.get("limit", 5)

        try:
            neighbors = await self.proximity.get_neighbors(
                hypothesis_id=hypothesis_id,
                min_similarity=min_similarity,
                limit=limit
            )

            return [
                {
                    "hypothesis_id": n.hypothesis_id,
                    "similarity_score": n.similarity,
                    "content_preview": n.content[:200]  # First 200 chars
                }
                for n in neighbors
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch similar hypotheses: {str(e)}",
                "hypothesis_id": hypothesis_id
            }


class GetMatchHistoryTool(ToolHandler):
    """Fetch tournament match history."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch recent matches."""
        hypothesis_id = parameters["hypothesis_id"]
        limit = parameters.get("limit", 10)

        try:
            matches = await self.context.get_match_history(
                hypothesis_id=hypothesis_id,
                limit=limit
            )

            return [
                {
                    "match_id": m.id,
                    "opponent_id": m.opponent_id,
                    "result": "WIN" if m.winner_id == hypothesis_id else "LOSS",
                    "elo_before": m.elo_before,
                    "elo_after": m.elo_after,
                    "date": m.created_at.isoformat()
                }
                for m in matches
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch match history: {str(e)}",
                "hypothesis_id": hypothesis_id
            }
```

#### Tournament Action Handlers

```python
class UpdateEloRatingTool(ToolHandler):
    """Calculate and update Elo ratings."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Update Elo ratings for winner and loser."""
        winner_id = parameters["winner_id"]
        loser_id = parameters["loser_id"]
        k_factor = parameters.get("k_factor", 32)

        try:
            # Get current ratings
            winner = await self.context.get_hypothesis(winner_id)
            loser = await self.context.get_hypothesis(loser_id)

            # Calculate expected scores
            expected_winner = 1 / (1 + 10 ** ((loser.elo_rating - winner.elo_rating) / 400))
            expected_loser = 1 - expected_winner

            # Calculate new ratings
            new_winner_elo = winner.elo_rating + k_factor * (1 - expected_winner)
            new_loser_elo = loser.elo_rating + k_factor * (0 - expected_loser)

            # Update in context memory
            await self.context.update_elo_rating(winner_id, new_winner_elo)
            await self.context.update_elo_rating(loser_id, new_loser_elo)

            return {
                "winner": {
                    "hypothesis_id": winner_id,
                    "old_elo": winner.elo_rating,
                    "new_elo": new_winner_elo,
                    "change": new_winner_elo - winner.elo_rating
                },
                "loser": {
                    "hypothesis_id": loser_id,
                    "old_elo": loser.elo_rating,
                    "new_elo": new_loser_elo,
                    "change": new_loser_elo - loser.elo_rating
                }
            }

        except Exception as e:
            return {
                "error": f"Failed to update Elo ratings: {str(e)}",
                "winner_id": winner_id,
                "loser_id": loser_id
            }


class RecordMatchResultTool(ToolHandler):
    """Record tournament match result."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Save match result to context memory."""
        hypothesis_1_id = parameters["hypothesis_1_id"]
        hypothesis_2_id = parameters["hypothesis_2_id"]
        winner_id = parameters["winner_id"]
        debate_summary = parameters["debate_summary"]
        rationale = parameters["rationale"]

        try:
            match_result = TournamentMatch(
                hypothesis_1_id=hypothesis_1_id,
                hypothesis_2_id=hypothesis_2_id,
                winner_id=winner_id,
                debate_summary=debate_summary,
                rationale=rationale
            )

            match_id = await self.context.save_match_result(match_result)

            return {
                "match_id": match_id,
                "status": "recorded",
                "timestamp": match_result.created_at.isoformat()
            }

        except Exception as e:
            return {
                "error": f"Failed to record match: {str(e)}",
                "hypotheses": [hypothesis_1_id, hypothesis_2_id]
            }
```

### Integration with RankingAgent

```python
class RankingAgent:
    """Tournament-based hypothesis ranking with tool calling."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.proximity = proximity_agent
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register ranking-specific tools."""
        self.tool_registry.register(
            "get_hypothesis_details",
            GetHypothesisDetailsTool(self.context)
        )
        self.tool_registry.register(
            "get_hypothesis_reviews",
            GetHypothesisReviewsTool(self.context)
        )
        self.tool_registry.register(
            "get_similar_hypotheses",
            GetSimilarHypothesesTool(self.proximity)
        )
        self.tool_registry.register(
            "get_match_history",
            GetMatchHistoryTool(self.context)
        )
        self.tool_registry.register(
            "update_elo_rating",
            UpdateEloRatingTool(self.context)
        )
        self.tool_registry.register(
            "record_match_result",
            RecordMatchResultTool(self.context)
        )

    async def compare_hypotheses(
        self,
        h1_id: str,
        h2_id: str,
        debate_depth: DebateDepth
    ) -> ComparisonResult:
        """Compare two hypotheses using tool-enhanced debate."""
        from baml_client import b

        # LLM handles comparison with selective context fetching
        result = await b.CompareHypothesesWithTools(
            hypothesis_1_id=h1_id,
            hypothesis_2_id=h2_id,
            debate_depth=debate_depth
        )

        return result

    async def run_tournament(
        self,
        hypothesis_ids: List[str],
        max_comparisons: int,
        priority_threshold: float = 1300.0
    ) -> TournamentResults:
        """Run tournament with tool-optimized match selection."""
        from baml_client import b

        # LLM creates optimal match schedule
        schedule = await b.PrioritizeMatchesWithTools(
            hypothesis_pool=hypothesis_ids,
            max_comparisons=max_comparisons,
            priority_threshold=priority_threshold
        )

        # Execute matches
        results = []
        for match in schedule.matches:
            comparison = await self.compare_hypotheses(
                h1_id=match.hypothesis_1_id,
                h2_id=match.hypothesis_2_id,
                debate_depth=match.debate_depth
            )
            results.append(comparison)

        # Return final rankings
        return await self._compile_tournament_results(results)
```

### Example Comparison Flow

#### Efficient Multi-Turn Debate

```
User requests: Compare hypothesis_A vs hypothesis_B (multi-turn)

LLM reasoning (via tool calls):
1. [Calls get_hypothesis_details(hypothesis_A)]
   -> Gets: content, Elo=1450, 12 wins, 8 losses

2. [Calls get_hypothesis_details(hypothesis_B)]
   -> Gets: content, Elo=1425, 10 wins, 7 losses

3. [Starts multi-turn debate - Round 1: Opening statements]
   -> Both hypotheses seem strong on novelty

4. [Calls get_hypothesis_reviews(hypothesis_A, "novelty")]
   -> Gets: Novelty score 0.85, praised for "innovative approach"

5. [Calls get_hypothesis_reviews(hypothesis_B, "novelty")]
   -> Gets: Novelty score 0.78, "builds on existing work"
   -> Decision: hypothesis_A wins on novelty

6. [Round 2: Correctness evaluation]
   -> hypothesis_B claims strong clinical precedent

7. [Calls get_similar_hypotheses(hypothesis_B)]
   -> Gets: 3 similar hypotheses with successful validation
   -> Decision: hypothesis_B wins on correctness

8. [Round 3: Testability - appears tied]

9. [Calls get_match_history(hypothesis_A)]
   -> Gets: Won 8/10 recent matches on testability
   -> Decision: hypothesis_A slightly ahead on testability

10. [Final decision: hypothesis_A wins 2-1]
    [Calls update_elo_rating(hypothesis_A, hypothesis_B)]
    [Calls record_match_result(...)]

Token savings: ~55%
- Only fetched novelty reviews (not correctness/testability)
- Only checked similar hypotheses for hypothesis_B (not A)
- Only checked match history for hypothesis_A (not B)
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_ranking_agent_tools.py

@pytest.mark.asyncio
async def test_get_hypothesis_details_tool():
    """Test hypothesis details retrieval."""
    context = MockContextMemory()
    tool = GetHypothesisDetailsTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "include_embedding": False
    })

    assert result["hypothesis_id"] == "hyp_123"
    assert "elo_rating" in result
    assert "embedding" not in result

@pytest.mark.asyncio
async def test_update_elo_rating_tool():
    """Test Elo rating calculation."""
    context = MockContextMemory()
    tool = UpdateEloRatingTool(context)

    # Setup: Winner=1400, Loser=1400 (equal ratings)
    result = await tool.execute({
        "winner_id": "hyp_winner",
        "loser_id": "hyp_loser",
        "k_factor": 32
    })

    # Winner gains ~16 points, loser loses ~16
    assert result["winner"]["new_elo"] > 1400
    assert result["loser"]["new_elo"] < 1400
    assert abs(result["winner"]["change"] + result["loser"]["change"]) < 0.01
```

#### Integration Tests

```python
# tests/integration/test_phase11_ranking_real.py

@pytest.mark.real_llm
async def test_ranking_comparison_with_tools():
    """Test tool-enhanced hypothesis comparison."""
    ranking_agent = RankingAgent(context, proximity, tool_registry)

    # Real LLM comparison with tools
    result = await ranking_agent.compare_hypotheses(
        h1_id="hyp_cancer_A",
        h2_id="hyp_cancer_B",
        debate_depth=DebateDepth.MULTI_TURN
    )

    # Verify LLM made sensible decision
    assert result.winner_id in ["hyp_cancer_A", "hyp_cancer_B"]
    assert result.confidence in [Confidence.HIGH, Confidence.MEDIUM, Confidence.LOW]
    assert len(result.rationale) > 100  # Substantive explanation

    # Verify tool usage
    assert result.tool_calls_made > 2  # At least fetched both hypotheses
    assert "get_hypothesis_details" in result.tools_used

@pytest.mark.real_llm
async def test_tournament_prioritization_with_tools():
    """Test tool-enhanced match scheduling."""
    ranking_agent = RankingAgent(context, proximity, tool_registry)

    # Create match schedule
    schedule = await ranking_agent._prioritize_matches_with_tools(
        hypothesis_pool=["hyp_1", "hyp_2", "hyp_3", "hyp_4", "hyp_5"],
        max_comparisons=10
    )

    # Verify intelligent prioritization
    assert len(schedule.matches) <= 10
    assert schedule.expected_info_gain > 0.5  # Reasonable efficiency

    # Check that similar hypotheses prioritized
    similar_pairs = [m for m in schedule.matches if m.similarity > 0.7]
    assert len(similar_pairs) > 0  # Should prioritize similar pairs
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- Average tokens per comparison: 3,500
- Context loaded: Full hypothesis + all reviews + all neighbors
- Usage: 40-60% context unused

With tools:
- Average tokens per comparison: 1,800 (-48%)
- Context loaded: Only what LLM requests
- Usage: 90%+ context utilized
```

#### Quality Metrics

```
Success criteria:
- Ranking correlation with BAML-only: >0.95 (same quality)
- Tool call efficiency: <10 tool calls per comparison
- Debate coherence: Human evaluators rate >4/5
- Elo convergence: Same rate as BAML-only
```

### Migration Plan

#### Week 1-2: Tool Infrastructure
- Implement all 7 tool handlers
- Register tools in RankingAgent
- Write unit tests for each tool
- Validate tool execution independently

#### Week 3-4: BAML Integration
- Implement CompareHypothesesWithTools BAML function
- Implement PrioritizeMatchesWithTools BAML function
- Test with mocked tools
- Verify prompt engineering for tool selection

#### Week 5-6: Integration & Testing
- Real LLM testing with o3-mini (cost-effective)
- Compare rankings with BAML-only baseline
- Measure token reduction
- Tune tool selection prompts

#### Week 7-8: Production Deployment
- Deploy tool-enhanced ranking
- Run A/B test: 50% BAML-only, 50% tools
- Monitor quality metrics
- Full migration if metrics satisfied

### Success Metrics

```yaml
phase_11_success_criteria:
  token_efficiency:
    target: "40-60% reduction in tokens per comparison"
    measurement: "Average tokens per CompareHypothesesWithTools call"

  quality_preservation:
    target: ">0.95 correlation with BAML-only rankings"
    measurement: "Spearman correlation of final Elo rankings"

  tool_usage:
    target: "Intelligent, context-aware tool selection"
    measurement: "Tools called only when needed, not exhaustively"

  convergence:
    target: "Same or better convergence rate"
    measurement: "Iterations to stable rankings"
```