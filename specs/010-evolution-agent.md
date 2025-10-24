# Evolution Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Ranking Agent, Meta-review Agent, Context Memory, Web Search Interface

## Prerequisites
- Read: 009-ranking-agent.md - Tournament system and Elo ratings
- Read: 012-meta-review-agent.md - Feedback synthesis (when available)
- Understand: Hypothesis structure and tournament dynamics

## Overview

The Evolution Agent continuously refines and improves top-ranked hypotheses through various evolutionary strategies. It creates new hypothesis variants that must compete in tournaments, enabling the system to iteratively improve research quality through natural selection of ideas.

## Core Behaviors

### Evolution Strategies

The Evolution Agent MUST implement four primary evolution strategies:

1. **Enhancement**
   - Identify weaknesses in existing hypotheses
   - Search literature for supporting evidence
   - Improve coherence, practicality, and feasibility
   - Address invalid assumptions and reasoning gaps

2. **Combination**
   - Merge best aspects of multiple top-ranked hypotheses
   - Create synthetic hypotheses that integrate complementary ideas
   - Preserve strengths while mitigating weaknesses

3. **Simplification**
   - Reduce hypothesis complexity for easier testing
   - Extract core insights from complex proposals
   - Improve clarity without losing essential content

4. **Out-of-Box Thinking**
   - Generate divergent variations of existing hypotheses
   - Apply analogical reasoning from other domains
   - Explore unconventional approaches inspired by top performers

### Hypothesis Protection

The Evolution Agent MUST:
- Create NEW hypothesis instances rather than modifying existing ones
- Preserve the integrity of tournament-validated hypotheses
- Ensure all evolved hypotheses compete for ranking

## Inputs

```yaml
evolution_task:
  task_id: string
  strategy: enum[enhancement, combination, simplification, out_of_box]
  source_hypotheses:
    - hypothesis_id: string
      elo_rating: number
      tournament_wins: number
      tournament_losses: number
      content:
        summary: string
        full_description: string
        experimental_protocol: string
        testability_score: number
  meta_review_feedback: optional
    synthesis: string
    improvement_suggestions: list[string]
  context:
    research_goal: string
    domain_constraints: list[string]
    existing_hypothesis_count: number
```

## Outputs

```yaml
evolved_hypothesis:
  task_id: string
  parent_hypotheses: list[string]  # IDs of source hypotheses
  evolution_strategy: string
  hypothesis:
    summary: string
    full_description: string
    experimental_protocol: string
    key_improvements: list[string]
    evolution_rationale: string
  metadata:
    created_timestamp: datetime
    evolution_path: string  # e.g., "enhancement->combination"
```

## Behavioral Contracts

### Enhancement Strategy
The agent MUST:
- Identify at least one specific weakness in the source hypothesis
- Provide literature-backed improvements when using web search
- Maintain the core research direction while addressing gaps
- Document the enhancement rationale

### Combination Strategy
The agent MUST:
- Select 2-5 complementary hypotheses for combination
- Identify non-conflicting elements from each source
- Create a coherent merged hypothesis, not a simple concatenation
- Explain how the combination improves upon individual components

### Simplification Strategy
The agent MUST:
- Reduce experimental complexity by at least 30%
- Maintain the core scientific insight
- Improve testability score
- Document what was removed and why

### Out-of-Box Strategy
The agent MUST:
- Generate variations that differ substantially from source
- Apply cross-domain analogies when possible
- Maintain scientific plausibility
- Explain the divergent thinking approach used

## Interaction Protocols

### With Ranking Agent
1. Receive top-ranked hypotheses (typically Elo rating > 1200)
2. Access tournament performance data
3. Submit evolved hypotheses for new tournament evaluation

### With Meta-review Agent
1. Receive synthesis of feedback patterns
2. Incorporate improvement suggestions into evolution process
3. Align evolution strategies with identified research gaps

### With Web Search Interface
1. Query literature for enhancement evidence
2. Find analogies for out-of-box thinking
3. Validate feasibility of evolved approaches

### With Context Memory
1. Store evolution lineage for each hypothesis
2. Track which strategies produce successful variants
3. Access full tournament state and hypothesis repository

## Examples

### Example 1: Enhancement Strategy
```yaml
Input:
  strategy: enhancement
  source_hypothesis:
    summary: "JAK inhibitors for AML treatment"
    weakness: "Limited evidence for combination therapy"

Output:
  evolved_hypothesis:
    summary: "JAK inhibitors combined with BCL-2 inhibitors for AML"
    key_improvements:
      - "Added synergistic BCL-2 targeting based on recent Nature paper"
      - "Specified biomarker-driven patient selection criteria"
    evolution_rationale: "Literature search revealed promising JAK/BCL-2 combination data in preclinical AML models"
```

### Example 2: Combination Strategy
```yaml
Input:
  strategy: combination
  source_hypotheses:
    - "STING pathway activation for liver fibrosis"
    - "Macrophage reprogramming in fibrotic disease"

Output:
  evolved_hypothesis:
    summary: "STING-mediated macrophage reprogramming for liver fibrosis reversal"
    key_improvements:
      - "Integrated STING activation with macrophage targeting"
      - "Combined molecular mechanism with cellular approach"
    evolution_rationale: "STING pathway can drive macrophage polarization, creating synergy"
```

### Example 3: Simplification Strategy
```yaml
Input:
  strategy: simplification
  source_hypothesis:
    summary: "Multi-omics approach with proteomics, metabolomics, and transcriptomics for AMR detection"

Output:
  evolved_hypothesis:
    summary: "Targeted metabolomics panel for rapid AMR detection"
    key_improvements:
      - "Focused on metabolomics alone for faster results"
      - "Reduced from 3 platforms to 1"
      - "Decreased time to result from 72h to 6h"
    evolution_rationale: "Metabolomics showed strongest signal in preliminary data"
```

### Example 4: Out-of-Box Strategy
```yaml
Input:
  strategy: out_of_box
  source_hypothesis:
    summary: "Small molecule inhibitors for antimicrobial resistance"

Output:
  evolved_hypothesis:
    summary: "Engineered bacteriophage cocktails with CRISPR payloads for precision AMR treatment"
    key_improvements:
      - "Shifted from chemical to biological intervention"
      - "Applied synthetic biology approach"
      - "Enabled strain-specific targeting"
    evolution_rationale: "Applied viral engineering concepts from cancer immunotherapy to infectious disease"
```

## Performance Characteristics

The Evolution Agent SHOULD:
- Process evolution tasks within 60 seconds
- Generate hypotheses that achieve >20% tournament win rate
- Produce at least 1 successful variant per 5 attempts
- Adapt strategy selection based on tournament feedback

## Error Handling

The agent MUST handle:
- Insufficient source hypotheses for combination (fallback to enhancement)
- Web search failures (proceed with cached knowledge)
- Invalid evolution strategies (log error, skip task)
- Hypothesis generation failures (report to Supervisor, retry with different strategy)

## Tool Calling Enhancement (Phase 12)

### Why Tool Calling for Evolution?

The Evolution Agent's hypothesis refinement involves:
1. **Selective evidence gathering** - Need recent literature only for specific gaps
2. **Comparative analysis** - Compare with similar hypotheses for inspiration
3. **Data-driven improvement** - Use tournament data and reviews to guide evolution
4. **Cross-domain exploration** - Search for analogies in related fields
5. **Validation** - Verify evolved hypothesis addresses identified weaknesses

**Problem with BAML-only approach:**
```python
# Must preload ALL context for evolution
async def evolve_hypothesis_baml_only(hypothesis_id: str, strategy: str):
    # Load everything upfront - can't adapt based on discoveries
    hypothesis = await context.get_hypothesis(hypothesis_id)
    reviews = await context.get_reviews(hypothesis_id)  # All reviews
    similar = await proximity.get_neighbors(hypothesis_id, limit=20)  # Many neighbors
    literature = await lit_client.search(hypothesis.domain, limit=50)  # Broad search
    analogies = await lit_client.search_cross_domain(query, limit=30)  # Wide net

    # Massive context - most unused
    result = await b.EvolveHypothesis(
        hypothesis=hypothesis,
        reviews=reviews,  # LLM only needs weaknesses, not full reviews
        similar_hypotheses=similar,  # Only need best 2-3, not 20
        literature=literature,  # Only need papers addressing gaps
        analogies=analogies,  # Only need if doing out-of-box
        strategy=strategy
    )
```

**Token waste:** 50-70% of loaded context irrelevant to specific evolution strategy.

**With tool calling:**
```python
# LLM discovers what it needs based on strategy
result = await b.EvolveHypothesisWithTools(
    hypothesis_id=hypothesis_id,
    strategy=strategy  # "enhancement", "combination", "simplification", "out_of_box"
)
# LLM adapts tool usage to strategy:
# Enhancement: get_reviews -> search_literature -> validate_improvement
# Combination: get_similar_hypotheses -> merge_best_elements
# Simplification: get_reviews -> identify_core_insight
# Out-of-box: search_cross_domain_analogies -> apply_analogy
```

**Benefits:**
- **50-70% token reduction** - Strategy-specific context loading
- **Data-driven evolution** - Use tournament/review data to guide improvements
- **Adaptive search** - Iteratively refine literature queries
- **Validation loop** - Verify improvements address actual weaknesses

### Tool Definitions

```python
tool get_hypothesis_weaknesses(
    hypothesis_id: string,
    focus: string? = None  # "novelty", "correctness", "testability", or None for all
) -> Weakness[] {
    description: "Extract specific weaknesses from reviews and tournament debates"
}

tool search_improvement_evidence(
    weakness_description: string,
    domain: string,
    year_filter: string? = None
) -> Paper[] {
    description: "Search literature for evidence addressing specific hypothesis weakness"
}

tool get_complementary_hypotheses(
    hypothesis_id: string,
    strategy_compatibility: string  # What strategy needs: "mergeable", "simplifiable", "analogous"
) -> Hypothesis[] {
    description: "Find hypotheses suitable for combination or inspiration"
}

tool search_cross_domain_analogies(
    concept: string,
    source_domain: string,
    target_domains: string[]
) -> Analogy[] {
    description: "Search for analogous concepts in different scientific domains"
}

tool validate_evolved_hypothesis(
    evolved_hypothesis: string,
    original_hypothesis_id: string
) -> ValidationResult {
    description: "Check if evolution addresses identified weaknesses and maintains scientific validity"
}

tool get_evolution_precedents(
    strategy: string,
    min_elo_improvement: float = 50.0
) -> EvolutionExample[] {
    description: "Find successful past evolutions using same strategy"
}

tool get_tournament_insights(
    hypothesis_id: string
) -> TournamentInsights {
    description: "Extract why hypothesis won/lost specific tournament matches"
}

tool compute_hypothesis_diff(
    original_id: string,
    evolved_content: string
) -> HypothesisDiff {
    description: "Analyze what changed between original and evolved hypothesis"
}
```

### Enhanced BAML Functions

#### Strategy-Adaptive Evolution with Tool Calling

```baml
function EvolveHypothesisWithTools(
    hypothesis_id: string,
    strategy: EvolutionStrategy  # enhancement, combination, simplification, out_of_box
) -> EvolvedHypothesis {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a hypothesis evolution specialist using one of four strategies.

        Available tools:
        - get_hypothesis_weaknesses: Extract specific issues from reviews/debates
        - search_improvement_evidence: Find literature addressing weaknesses
        - get_complementary_hypotheses: Find hypotheses for combination/inspiration
        - search_cross_domain_analogies: Explore analogies from other fields
        - validate_evolved_hypothesis: Verify improvement addresses weaknesses
        - get_evolution_precedents: Learn from successful past evolutions
        - get_tournament_insights: Understand why hypothesis won/lost matches
        - compute_hypothesis_diff: Analyze changes made

        {{ _.role("user") }}
        Evolve hypothesis {{ hypothesis_id }} using {{ strategy }} strategy.

        PROCESS (strategy-specific):

        ENHANCEMENT:
        1. get_hypothesis_weaknesses to identify gaps
        2. search_improvement_evidence for each weakness
        3. Integrate improvements maintaining core direction
        4. validate_evolved_hypothesis to confirm fixes

        COMBINATION:
        1. get_complementary_hypotheses (strategy_compatibility="mergeable")
        2. Identify non-conflicting best elements
        3. Synthesize coherent merged hypothesis
        4. validate_evolved_hypothesis for coherence

        SIMPLIFICATION:
        1. get_hypothesis_weaknesses (focus="testability")
        2. get_tournament_insights to find core strength
        3. Extract essential insight, remove complexity
        4. compute_hypothesis_diff to verify 30%+ reduction

        OUT_OF_BOX:
        1. get_tournament_insights to understand core concept
        2. search_cross_domain_analogies for inspiration
        3. Apply analogy to create divergent variant
        4. validate_evolved_hypothesis for plausibility

        OUTPUT FORMAT:
        - summary: One-line evolved hypothesis
        - full_description: Detailed explanation
        - experimental_protocol: How to test
        - key_improvements: List of specific changes
        - evolution_rationale: Why these changes help
    "#
}
```

#### Combination Strategy with Tool Calling

```baml
function CombineHypothesesWithTools(
    primary_hypothesis_id: string,
    max_candidates: int = 5
) -> EvolvedHypothesis {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a hypothesis synthesis specialist combining complementary ideas.

        Available tools:
        - get_complementary_hypotheses: Find mergeable hypotheses
        - get_tournament_insights: Understand strengths of each
        - validate_evolved_hypothesis: Verify merged coherence

        {{ _.role("user") }}
        Create combined hypothesis starting from {{ primary_hypothesis_id }}.

        PROCESS:
        1. get_complementary_hypotheses (strategy_compatibility="mergeable", limit={{ max_candidates }})
        2. For top 2-3 candidates:
           - get_tournament_insights to identify strengths
           - Assess compatibility with primary hypothesis
        3. Synthesize merged hypothesis preserving strengths, avoiding conflicts
        4. validate_evolved_hypothesis to ensure coherence

        COMBINATION RULES:
        - NOT simple concatenation - true synthesis
        - Preserve core insights from each source
        - Resolve any methodological conflicts
        - Result should be stronger than components

        OUTPUT FORMAT:
        - parent_hypotheses: List of combined hypothesis IDs
        - synthesis_approach: How elements were integrated
        - preserved_strengths: Key elements from each source
        - resolved_conflicts: Any incompatibilities addressed
    "#
}
```

### Tool Handler Implementations

#### Weakness Analysis Handlers

```python
class GetHypothesisWeaknessesTool(ToolHandler):
    """Extract specific weaknesses from reviews and debates."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Extract weaknesses focusing on specific aspect if requested."""
        hypothesis_id = parameters["hypothesis_id"]
        focus = parameters.get("focus")  # "novelty", "correctness", "testability"

        try:
            # Get reviews
            reviews = await self.context.get_reviews(hypothesis_id)

            # Get tournament debates involving this hypothesis
            debates = await self.context.get_hypothesis_debates(hypothesis_id)

            weaknesses = []

            # Extract from reviews
            for review in reviews:
                if focus and review.review_type != focus:
                    continue

                for weakness in review.weaknesses:
                    weaknesses.append({
                        "source": "review",
                        "aspect": review.review_type,
                        "description": weakness,
                        "severity": review.severity if hasattr(review, 'severity') else "medium"
                    })

            # Extract from debates (losses)
            for debate in debates:
                if debate.winner_id != hypothesis_id:
                    # Extract why it lost
                    weaknesses.append({
                        "source": "tournament",
                        "aspect": "comparative_weakness",
                        "description": debate.decision_rationale,
                        "severity": "high"  # Tournament loss = significant weakness
                    })

            # Deduplicate and prioritize
            unique_weaknesses = self._deduplicate_weaknesses(weaknesses)

            return sorted(
                unique_weaknesses,
                key=lambda w: {"high": 0, "medium": 1, "low": 2}[w["severity"]]
            )

        except Exception as e:
            return {
                "error": f"Failed to extract weaknesses: {str(e)}"
            }

    def _deduplicate_weaknesses(self, weaknesses: List[dict]) -> List[dict]:
        """Merge similar weakness descriptions."""
        # Simple deduplication - could use semantic similarity
        seen = set()
        unique = []
        for w in weaknesses:
            key = w["description"][:50].lower()  # First 50 chars
            if key not in seen:
                seen.add(key)
                unique.append(w)
        return unique


**Implementation Note (2025-10-24):**
The following enhancements have been added to the reference implementation in `src/tools/evolution/`:

1. **Configurable Similarity Thresholds** (`EvolutionToolConfig`):
   - `similarity_min` (default: 0.6) and `similarity_max` (default: 0.85) are now configurable
   - Allows tuning based on empirical performance data from tournaments

2. **Enhanced Deduplication** (`GetHypothesisWeaknessesTool`):
   - Supports both "simple" (substring matching) and "semantic" (Jaccard similarity) methods
   - Configurable via `dedup_method` parameter
   - Semantic mode uses `dedup_threshold` (default: 0.75) for similarity matching

3. **Advanced Relevance Scoring** (`SearchImprovementEvidenceTool`):
   - Three scoring methods: "keyword" (default), "tfidf", and "semantic"
   - Configurable thresholds for "high" (0.7) and "medium" (0.4) relevance
   - TF-IDF method provides term frequency weighting
   - Semantic method uses Jaccard similarity (production could use embeddings)

These improvements maintain **backward compatibility** (defaults preserve original behavior) and align with the "Tune validation thresholds" goal in the migration plan (Week 7-8, line 1047). The enhanced implementations provide better quality while remaining fully testable with existing unit tests.


class SearchImprovementEvidenceTool(ToolHandler):
    """Search literature for evidence addressing weakness."""

    def __init__(self, literature_client: LiteratureClient):
        self.lit_client = literature_client

    async def execute(self, parameters: dict) -> List[dict]:
        """Search for papers addressing specific weakness."""
        weakness = parameters["weakness_description"]
        domain = parameters["domain"]
        year_filter = parameters.get("year_filter")

        try:
            # Craft search query targeting the weakness
            query = self._craft_improvement_query(weakness, domain)

            papers = await self.lit_client.search_papers(
                query=query,
                limit=10,
                year_filter=year_filter or "2020-2024",  # Recent papers
                min_citations=5
            )

            return [
                {
                    "title": p.title,
                    "authors": p.authors,
                    "year": p.year,
                    "abstract": p.abstract,
                    "relevance": self._assess_relevance(p, weakness)
                }
                for p in papers
            ]

        except Exception as e:
            return {
                "error": f"Literature search failed: {str(e)}",
                "suggestion": "Proceed with cached knowledge"
            }

    def _craft_improvement_query(self, weakness: str, domain: str) -> str:
        """Create targeted search query."""
        # Extract key concepts from weakness description
        # Simplified - could use more sophisticated NLP
        return f"{domain} {weakness}"

    def _assess_relevance(self, paper, weakness: str) -> str:
        """Quick relevance check."""
        # Check if weakness keywords in abstract
        weakness_lower = weakness.lower()
        abstract_lower = paper.abstract.lower()

        overlap = sum(1 for word in weakness_lower.split() if word in abstract_lower)
        if overlap > 3:
            return "high"
        elif overlap > 1:
            return "medium"
        else:
            return "low"


class GetComplementaryHypothesesTool(ToolHandler):
    """Find hypotheses suitable for combination or inspiration."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent
    ):
        self.context = context_memory
        self.proximity = proximity_agent

    async def execute(self, parameters: dict) -> List[dict]:
        """Find complementary hypotheses based on strategy needs."""
        hypothesis_id = parameters["hypothesis_id"]
        compatibility = parameters["strategy_compatibility"]

        try:
            if compatibility == "mergeable":
                # Find similar hypotheses (complementary ideas)
                candidates = await self.proximity.get_neighbors(
                    hypothesis_id=hypothesis_id,
                    min_similarity=0.6,  # Similar enough to merge
                    max_similarity=0.85,  # But not too similar (redundant)
                    limit=5
                )

            elif compatibility == "simplifiable":
                # Find simpler variants in same cluster
                candidates = await self.proximity.get_cluster_members(
                    hypothesis_id=hypothesis_id,
                    sort_by="testability_score"
                )

            elif compatibility == "analogous":
                # Find different approach to same problem
                candidates = await self.context.get_hypotheses_by_goal(
                    research_goal=hypothesis.research_goal,
                    exclude_cluster=hypothesis.cluster_id
                )

            # Enrich with tournament data
            enriched = []
            for candidate in candidates[:5]:
                hyp = await self.context.get_hypothesis(candidate.hypothesis_id)
                enriched.append({
                    "hypothesis_id": hyp.id,
                    "summary": hyp.summary,
                    "elo_rating": hyp.elo_rating,
                    "similarity": candidate.similarity if hasattr(candidate, 'similarity') else None,
                    "key_strengths": await self._extract_strengths(hyp.id)
                })

            return enriched

        except Exception as e:
            return {
                "error": f"Failed to find complementary hypotheses: {str(e)}"
            }

    async def _extract_strengths(self, hypothesis_id: str) -> List[str]:
        """Extract strengths from reviews."""
        reviews = await self.context.get_reviews(hypothesis_id)
        strengths = []
        for review in reviews:
            strengths.extend(review.strengths)
        return strengths[:3]  # Top 3 strengths
```

#### Validation and Analysis Handlers

```python
class ValidateEvolvedHypothesisTool(ToolHandler):
    """Validate that evolution addresses weaknesses."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Check if evolved hypothesis fixes identified issues."""
        evolved_text = parameters["evolved_hypothesis"]
        original_id = parameters["original_hypothesis_id"]

        try:
            # Get original hypothesis and its weaknesses
            original = await self.context.get_hypothesis(original_id)
            weaknesses = await self._get_weaknesses(original_id)

            # Check if each weakness addressed
            addressed = []
            unaddressed = []

            for weakness in weaknesses:
                if self._weakness_addressed(weakness["description"], evolved_text):
                    addressed.append(weakness["description"])
                else:
                    unaddressed.append(weakness["description"])

            # Check for regressions
            regressions = await self._check_regressions(original, evolved_text)

            return {
                "validation_passed": len(unaddressed) == 0 and len(regressions) == 0,
                "addressed_weaknesses": addressed,
                "unaddressed_weaknesses": unaddressed,
                "potential_regressions": regressions,
                "improvement_score": len(addressed) / len(weaknesses) if weaknesses else 1.0
            }

        except Exception as e:
            return {
                "error": f"Validation failed: {str(e)}",
                "validation_passed": False
            }

    def _weakness_addressed(self, weakness: str, evolved_text: str) -> bool:
        """Check if weakness mentioned/addressed in evolved hypothesis."""
        # Simplified - could use semantic similarity
        weakness_keywords = set(weakness.lower().split())
        evolved_keywords = set(evolved_text.lower().split())

        # If evolved text mentions weakness concepts, likely addressed
        overlap = weakness_keywords & evolved_keywords
        return len(overlap) > 2

    async def _check_regressions(self, original, evolved_text: str) -> List[str]:
        """Check if evolution loses original strengths."""
        # Get original strengths
        reviews = await self.context.get_reviews(original.id)
        strengths = []
        for review in reviews:
            strengths.extend(review.strengths)

        # Check if strengths still present
        regressions = []
        for strength in strengths:
            if not self._strength_preserved(strength, evolved_text):
                regressions.append(strength)

        return regressions

    def _strength_preserved(self, strength: str, evolved_text: str) -> bool:
        """Check if original strength maintained."""
        strength_keywords = set(strength.lower().split())
        evolved_keywords = set(evolved_text.lower().split())
        overlap = strength_keywords & evolved_keywords
        return len(overlap) > 2


class GetEvolutionPrecedentsTool(ToolHandler):
    """Find successful past evolutions using same strategy."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Fetch evolution examples with positive outcomes."""
        strategy = parameters["strategy"]
        min_elo_improvement = parameters.get("min_elo_improvement", 50.0)

        try:
            # Get all past evolutions using this strategy
            evolutions = await self.context.get_evolutions_by_strategy(strategy)

            # Filter by success (Elo improvement)
            successful = []
            for evolution in evolutions:
                original_elo = await self._get_elo(evolution.parent_hypothesis_id)
                evolved_elo = await self._get_elo(evolution.evolved_hypothesis_id)

                if evolved_elo - original_elo >= min_elo_improvement:
                    successful.append({
                        "evolution_id": evolution.id,
                        "original_summary": evolution.original_summary,
                        "evolved_summary": evolution.evolved_summary,
                        "elo_improvement": evolved_elo - original_elo,
                        "key_changes": evolution.key_improvements,
                        "rationale": evolution.evolution_rationale
                    })

            return sorted(
                successful,
                key=lambda x: x["elo_improvement"],
                reverse=True
            )[:5]  # Top 5 precedents

        except Exception as e:
            return {
                "error": f"Failed to fetch precedents: {str(e)}"
            }

    async def _get_elo(self, hypothesis_id: str) -> float:
        """Get current Elo rating for hypothesis."""
        hyp = await self.context.get_hypothesis(hypothesis_id)
        return hyp.elo_rating
```

### Integration with EvolutionAgent

```python
class EvolutionAgent:
    """Hypothesis evolution agent with tool calling enhancement."""

    def __init__(
        self,
        context_memory: ContextMemory,
        proximity_agent: ProximityAgent,
        literature_client: LiteratureClient,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.proximity = proximity_agent
        self.lit_client = literature_client
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register evolution-specific tools."""
        self.tool_registry.register(
            "get_hypothesis_weaknesses",
            GetHypothesisWeaknessesTool(self.context)
        )
        self.tool_registry.register(
            "search_improvement_evidence",
            SearchImprovementEvidenceTool(self.lit_client)
        )
        self.tool_registry.register(
            "get_complementary_hypotheses",
            GetComplementaryHypothesesTool(self.context, self.proximity)
        )
        self.tool_registry.register(
            "validate_evolved_hypothesis",
            ValidateEvolvedHypothesisTool(self.context)
        )
        self.tool_registry.register(
            "get_evolution_precedents",
            GetEvolutionPrecedentsTool(self.context)
        )

    async def evolve_hypothesis(
        self,
        hypothesis_id: str,
        strategy: EvolutionStrategy
    ) -> EvolvedHypothesis:
        """Evolve hypothesis using tool-enhanced strategy."""
        from baml_client import b

        # LLM adapts tool usage to evolution strategy
        evolved = await b.EvolveHypothesisWithTools(
            hypothesis_id=hypothesis_id,
            strategy=strategy
        )

        # Store evolution lineage
        await self.context.save_evolution(
            original_id=hypothesis_id,
            evolved_hypothesis=evolved,
            strategy=strategy
        )

        return evolved
```

### Example Evolution Flows

#### Enhancement Strategy Flow

```
Task: Enhance hypothesis_A (Elo: 1280) - "JAK inhibitors for AML"

LLM reasoning (via tool calls):
1. [Calls get_hypothesis_weaknesses(hypothesis_A)]
   -> Gets: [
        {"description": "Limited combination therapy evidence", "severity": "high"},
        {"description": "No biomarker selection criteria", "severity": "medium"}
      ]
   -> INSIGHT: Need combination data and patient selection

2. [Calls search_improvement_evidence("JAK inhibitor combination AML", "oncology", "2022-2024")]
   -> Gets: 8 papers on JAK + BCL-2 inhibitor combinations
   -> KEY FINDING: Nature paper shows synergy in AML models

3. [Drafts enhanced hypothesis with BCL-2 combination + biomarkers]

4. [Calls validate_evolved_hypothesis(draft, hypothesis_A)]
   -> Gets: {
        "addressed_weaknesses": ["combination therapy", "biomarker selection"],
        "improvement_score": 1.0
      }
   -> VALIDATION PASSED

5. [Returns evolved hypothesis]

Token savings: ~62%
- Only fetched weakness-focused reviews (not all reviews)
- Targeted literature search (not broad domain search)
- Validated incrementally (not after full generation)
```

#### Combination Strategy Flow

```
Task: Combine hypothesis_B (Elo: 1310) - "STING pathway for liver fibrosis"

LLM reasoning (via tool calls):
1. [Calls get_complementary_hypotheses(hypothesis_B, "mergeable")]
   -> Gets: 5 candidates including "Macrophage reprogramming for fibrosis"
   -> CANDIDATE: hypothesis_C (Elo: 1295, similarity: 0.72)

2. [Calls get_tournament_insights(hypothesis_B)]
   -> Gets: Wins based on "novel mechanism", loses on "limited cell targeting"

3. [Calls get_tournament_insights(hypothesis_C)]
   -> Gets: Wins based on "cellular approach", loses on "unclear molecular mechanism"

4. [Synthesizes: STING-mediated macrophage reprogramming]
   -> Combines B's molecular mechanism with C's cellular targeting

5. [Calls validate_evolved_hypothesis(synthesis, hypothesis_B)]
   -> Gets: No regressions, preserves strengths from both

6. [Returns combined hypothesis]

Token savings: ~58%
- Only fetched top complementary candidates (not 20 neighbors)
- Only got tournament insights for selected candidates
- Didn't load full literature for either source
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_evolution_agent_tools.py

@pytest.mark.asyncio
async def test_get_hypothesis_weaknesses_tool():
    """Test weakness extraction."""
    context = MockContextMemory()
    tool = GetHypothesisWeaknessesTool(context)

    result = await tool.execute({
        "hypothesis_id": "hyp_123",
        "focus": "correctness"
    })

    assert isinstance(result, list)
    assert all("description" in w for w in result)
    assert all("severity" in w for w in result)

@pytest.mark.asyncio
async def test_validate_evolved_hypothesis_tool():
    """Test evolution validation."""
    context = MockContextMemory()
    tool = ValidateEvolvedHypothesisTool(context)

    result = await tool.execute({
        "evolved_hypothesis": "Enhanced JAK + BCL-2 combination...",
        "original_hypothesis_id": "hyp_123"
    })

    assert "validation_passed" in result
    assert "addressed_weaknesses" in result
    assert "improvement_score" in result
```

#### Integration Tests

```python
# tests/integration/test_phase12_evolution_real.py

@pytest.mark.real_llm
async def test_enhancement_evolution_with_tools():
    """Test tool-enhanced enhancement strategy."""
    evolution_agent = EvolutionAgent(context, proximity, lit_client, tool_registry)

    # Real LLM evolution with tools
    evolved = await evolution_agent.evolve_hypothesis(
        hypothesis_id="hyp_jak_inhibitors",
        strategy=EvolutionStrategy.ENHANCEMENT
    )

    # Verify meaningful improvement
    assert evolved.parent_hypotheses == ["hyp_jak_inhibitors"]
    assert len(evolved.key_improvements) >= 1
    assert len(evolved.evolution_rationale) > 50

    # Verify tool efficiency
    assert evolved.tool_calls_made > 2  # At least: weaknesses + evidence + validation
    assert "get_hypothesis_weaknesses" in evolved.tools_used

@pytest.mark.real_llm
async def test_combination_evolution_with_tools():
    """Test tool-enhanced combination strategy."""
    evolution_agent = EvolutionAgent(context, proximity, lit_client, tool_registry)

    evolved = await evolution_agent.evolve_hypothesis(
        hypothesis_id="hyp_fibrosis_sting",
        strategy=EvolutionStrategy.COMBINATION
    )

    # Verify genuine combination
    assert len(evolved.parent_hypotheses) >= 2
    assert "get_complementary_hypotheses" in evolved.tools_used
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- All reviews: ~3,000 tokens
- All similar hypotheses: ~8,000 tokens
- Broad literature search: ~10,000 tokens
- Cross-domain analogies: ~6,000 tokens
- Total: ~27,000 tokens (regardless of strategy)

With tools (strategy-adaptive):
- Enhancement: ~8,000 tokens (weaknesses + evidence + validation)
- Combination: ~10,000 tokens (complementary + insights)
- Simplification: ~6,000 tokens (weaknesses + insights)
- Out-of-box: ~12,000 tokens (analogies + validation)
- Average savings: ~58%
```

#### Quality Metrics

```
Success criteria:
- Evolved Elo improvement: >20% win rate vs original
- Weakness coverage: >80% of identified issues addressed
- Tournament success: >50% of evolutions achieve Elo > 1300
- Validation accuracy: >90% of validated evolutions succeed in tournaments
```

### Migration Plan

#### Week 1-2: Weakness Analysis Tools
- Implement get_hypothesis_weaknesses tool
- Implement validate_evolved_hypothesis tool
- Write unit tests

#### Week 3-4: Evidence Gathering Tools
- Implement search_improvement_evidence tool
- Implement get_complementary_hypotheses tool
- Test with literature APIs

#### Week 5-6: BAML Integration
- Implement EvolveHypothesisWithTools BAML function
- Test each evolution strategy independently
- Verify strategy-specific tool usage

#### Week 7-8: Production Testing
- Real LLM testing with all strategies
- Compare evolved hypothesis Elo vs originals
- Measure token reduction per strategy
- Tune validation thresholds

### Success Metrics

```yaml
phase_12_success_criteria:
  token_efficiency:
    target: "50-70% reduction in context tokens"
    measurement: "Average tokens per evolution strategy"

  quality:
    target: ">20% tournament win rate for evolved hypotheses"
    measurement: "Evolved Elo rating vs original"

  weakness_coverage:
    target: ">80% of weaknesses addressed"
    measurement: "Validation tool assessment"

  strategy_effectiveness:
    enhancement: ">25% Elo improvement"
    combination: ">30% Elo improvement"
    simplification: ">30% testability improvement"
    out_of_box: ">15% win rate (higher variance expected)"
```