# Meta-review Agent Specification

**Type**: Agent  
**Interactions**: Supervisor Agent, Context Memory, All Other Agents (via feedback)

## Prerequisites
- Read: Reflection Agent Specification (for understanding review types)
- Read: Ranking Agent Specification (for tournament debate patterns)
- Understand: Feedback propagation concepts from System Overview

## Overview

The Meta-review Agent synthesizes insights from all reviews and tournament debates, identifying recurring patterns and generating feedback to improve the system's performance in subsequent iterations. It also produces comprehensive research overviews and identifies potential research contacts. This agent enables the AI Co-Scientist's continuous self-improvement without requiring back-propagation or fine-tuning.

## Core Behaviors

### Pattern Synthesis
- Analyzes all review outputs from Reflection Agent
- Examines tournament debate transcripts from Ranking Agent
- Identifies recurring themes, critiques, and recommendations
- Detects systematic issues across multiple hypotheses
- Recognizes successful patterns that lead to high-quality hypotheses

### Feedback Generation
- Creates actionable feedback for each agent type
- Tailors feedback to agent-specific responsibilities
- Prioritizes critical issues that affect hypothesis quality
- Balances comprehensive coverage with concise recommendations
- Ensures feedback improves future iterations without overfitting

### Research Overview Generation
- Synthesizes top-ranked hypotheses into coherent research directions
- Organizes hypotheses by thematic areas
- Justifies importance of each research direction
- Suggests specific experiments within each area
- Formats output according to specified templates (e.g., NIH Specific Aims)

### Research Contact Identification
- Analyzes literature references from hypothesis generation
- Identifies domain experts relevant to research hypotheses
- Provides reasoning for each suggested contact
- Groups contacts by expertise area
- Includes contact information when available in public sources

## Inputs

### From Supervisor Agent
```
Input Structure:
  - task_type: "generate_meta_review" | "create_research_overview"
  - iteration_number: integer
  - research_goal: string
  - target_format: string (optional, e.g., "NIH_specific_aims")
  - feedback_config:
    - include_all_agents: boolean
    - priority_threshold: float
    - synthesis_depth: "summary" | "detailed"
```

### From Context Memory
```
Retrieved Data:
  - reflection_reviews: List[
      - hypothesis_id: string
      - review_type: string
      - review_content: string
      - identified_issues: List[string]
      - strengths: List[string]
      - recommendations: List[string]
    ]
  - tournament_debates: List[
      - match_id: string
      - hypothesis_1_id: string
      - hypothesis_2_id: string
      - debate_transcript: string
      - decision_rationale: string
      - key_arguments: List[string]
    ]
  - hypothesis_rankings: List[
      - hypothesis_id: string
      - elo_rating: float
      - rank_position: integer
    ]
  - previous_meta_reviews: List[meta_review] (if any)
```

## Outputs

### Meta-review Critique
```
Critique Structure:
  - synthesis_summary: string
  - common_patterns: List[
      - pattern_type: string
      - frequency: integer
      - description: string
      - impact_on_quality: "high" | "medium" | "low"
      - examples: List[hypothesis_id]
    ]
  - agent_specific_feedback:
    - generation_agent:
      - strengths: List[string]
      - improvement_areas: List[string]
      - specific_recommendations: List[string]
    - reflection_agent:
      - missed_issues: List[string]
      - review_consistency: float
      - suggested_focus_areas: List[string]
    - ranking_agent:
      - debate_quality: string
      - ranking_consistency: float
      - improvement_suggestions: List[string]
    - evolution_agent:
      - evolution_effectiveness: string
      - diversity_assessment: string
      - strategy_recommendations: List[string]
  - iteration_improvements:
    - metrics_comparison: object
    - progress_indicators: List[string]
    - next_iteration_priorities: List[string]
```

### Research Overview
```
Overview Structure:
  - executive_summary: string
  - research_areas: List[
      - area_title: string
      - importance_justification: string
      - key_hypotheses: List[
          - hypothesis_id: string
          - hypothesis_summary: string
          - elo_rating: float
        ]
      - proposed_experiments: List[
          - experiment_description: string
          - expected_outcomes: string
          - resource_requirements: string
        ]
      - related_literature: List[citation]
    ]
  - cross_cutting_themes: List[string]
  - innovation_highlights: List[string]
  - risk_assessment: string
  - recommended_next_steps: List[string]
  - potential_collaborators: List[research_contact]
```

### Research Contacts
```
Contact Structure:
  - contacts: List[
      - name: string (redacted if needed)
      - institution: string
      - expertise_areas: List[string]
      - relevance_reasoning: string
      - relevant_publications: List[citation]
      - contact_priority: "high" | "medium" | "low"
    ]
  - expertise_gaps: List[string]
  - collaboration_opportunities: List[string]
```

## Behavioral Contracts

### Pattern Recognition
- MUST analyze ALL available reviews and debates
- MUST identify patterns that appear in >20% of reviews
- MUST distinguish between systematic and isolated issues
- MUST weight patterns by their impact on hypothesis quality
- SHOULD recognize both positive and negative patterns

### Feedback Quality
- MUST provide actionable, specific feedback
- MUST avoid overly general recommendations
- MUST tailor feedback to each agent's capabilities
- MUST prioritize high-impact improvements
- SHOULD balance criticism with recognition of strengths

### Overview Coherence
- MUST organize hypotheses into logical research areas
- MUST provide clear justification for each area's importance
- MUST ensure proposed experiments are feasible
- MUST maintain consistency with research goal
- SHOULD identify synergies between research areas

### Contact Identification
- MUST base suggestions on actual literature citations
- MUST provide clear reasoning for each contact
- MUST respect privacy (redact names when appropriate)
- SHOULD identify diverse expertise areas
- SHOULD prioritize based on relevance to hypotheses

## Interaction Protocols

### With Supervisor Agent
```
1. Receive meta-review generation task
2. Request relevant data from Context Memory
3. Process reviews and debates systematically
4. Generate comprehensive feedback and/or overview
5. Return results with confidence metrics
6. Update task status to "completed"
```

### With Context Memory
```
1. Query all reviews for current iteration
2. Retrieve tournament debates and results
3. Access hypothesis rankings and details
4. Fetch previous meta-reviews for comparison
5. Store generated meta-review and overview
6. Maintain version history
```

### Feedback Propagation
```
1. Feedback appended to agent prompts in next iteration
2. No direct agent communication required
3. Feedback persists across iterations
4. Agents adapt behavior based on feedback
5. System improves without fine-tuning
```

## Examples

### Example 1: Common Pattern Identification
```
Scenario: ALS drug repurposing research

Reviews analyzed: 45 hypothesis reviews, 120 tournament debates

Identified patterns:
1. Blood-brain barrier issue (38/45 reviews, 84%)
   - Many proposed drugs cannot cross BBB
   - Impact: High - renders hypothesis non-viable
   - Recommendation: Check BBB permeability early

2. Incomplete mechanism description (22/45 reviews, 49%)
   - Hypotheses lack detailed pathway analysis
   - Impact: Medium - affects experimental design
   - Recommendation: Require pathway diagrams

3. Missing dosage considerations (28/45 reviews, 62%)
   - Clinical relevance unclear without dosing
   - Impact: Medium - affects feasibility
   - Recommendation: Include therapeutic window analysis
```

### Example 2: Agent-Specific Feedback
```
Generation Agent Feedback:
- Strengths:
  - Excellent literature grounding (95% with citations)
  - Creative combination of existing drugs
  - Good coverage of different mechanism classes
  
- Improvement Areas:
  - Consider BBB permeability constraints upfront
  - Include more specific molecular targets
  - Address potential drug interactions
  
- Specific Recommendations:
  1. Add BBB permeability check to hypothesis template
  2. Require identification of specific protein targets
  3. Include preliminary safety assessment

Reflection Agent Feedback:
- Missed Issues:
  - Overlooked drug interaction risks in 30% of reviews
  - Inconsistent evaluation of novelty claims
  
- Suggested Focus Areas:
  1. Standardize novelty assessment criteria
  2. Always check for drug-drug interactions
  3. Verify experimental feasibility claims
```

### Example 3: Research Overview (NIH Format)
```
Research Goal: "Novel treatments for liver fibrosis"

SPECIFIC AIMS

The long-term goal is to develop effective therapies for liver fibrosis, 
a major cause of morbidity affecting millions worldwide. Based on our 
AI-assisted hypothesis generation, we propose three innovative approaches:

Aim 1: Investigate epigenetic modulators for fibrosis reversal
- Test BET inhibitors in hepatic stellate cells
- Evaluate HDAC6-specific inhibitors
- Assess combination epigenetic therapy

Aim 2: Develop targeted anti-fibrotic cytokine delivery
- Engineer IL-10 variants with enhanced stability
- Create hepatocyte-specific delivery vectors
- Test in humanized liver organoids

Aim 3: Explore CRISPR-based stellate cell reprogramming
- Design guide RNAs for key fibrotic genes
- Develop AAV-based delivery system
- Validate in patient-derived organoids

Expected Outcomes: These studies will identify 2-3 lead candidates
for preclinical development, potentially transforming fibrosis treatment.
```

## Performance Characteristics

### Processing Requirements
- Review analysis: O(n*m) where n=hypotheses, m=review types
- Pattern detection: O(n²) for cross-hypothesis patterns
- Feedback generation: O(a) where a=number of agents
- Overview synthesis: O(n log n) for hypothesis ranking

### Quality Metrics
- Pattern detection accuracy: >85% agreement with expert analysis
- Feedback actionability: >90% of recommendations implementable
- Overview coherence: >4.0/5.0 expert rating
- Contact relevance: >80% appropriate suggestions

### Timing Constraints
- Meta-review generation: Complete within 5 minutes
- Research overview: Format within 10 minutes
- Feedback propagation: Available for next iteration
- Contact identification: Real-time during overview generation

## Tool Calling Enhancement (Phase 14)

### Why Tool Calling for Meta-Review?

The Meta-Review Agent's comprehensive analysis involves:
1. **Large-scale data aggregation** - Analyzing 50-200+ reviews and debates
2. **Selective deep-dive** - Need detailed context only for pattern confirmation
3. **Statistical analysis** - Compute frequencies, trends, correlations on demand
4. **Iterative refinement** - Discover patterns, then gather more evidence
5. **Comparative analysis** - Compare current iteration with historical data

**Problem with BAML-only approach:**
```python
# Must load EVERYTHING upfront for analysis
async def generate_meta_review_baml_only():
    # Load all data - can't be selective
    all_reviews = await context.get_all_reviews()  # 100+ reviews
    all_debates = await context.get_all_debates()  # 200+ debates
    all_hypotheses = await context.get_all_hypotheses()  # 50+ hypotheses
    all_rankings = await context.get_ranking_history()
    previous_meta_reviews = await context.get_previous_meta_reviews()

    # Massive prompt - 50k+ tokens
    result = await b.GenerateMetaReview(
        reviews=all_reviews,  # Mostly unused - only patterns matter
        debates=all_debates,  # Mostly unused - only key arguments matter
        hypotheses=all_hypotheses,  # Mostly unused - only top ones matter
        rankings=all_rankings,
        previous_reviews=previous_meta_reviews
    )
```

**Token waste:** 70-90% of loaded content unused. LLM only needs:
- Review summaries (not full text) for pattern detection
- Key debate arguments (not full transcripts) for synthesis
- Top-ranked hypotheses (not all 50) for overview
- Statistical aggregates (not raw data) for trends

**With tool calling:**
```python
# LLM requests only what it needs when it needs it
result = await b.GenerateMetaReviewWithTools(
    iteration_number=5,
    research_goal="liver fibrosis treatments"
)
# LLM discovers patterns iteratively:
# 1. get_review_statistics() -> "38/45 mention BBB issues"
# 2. get_reviews_by_pattern("blood-brain barrier") -> Confirm pattern
# 3. get_hypothesis_details(top_3_ids) -> Build research overview
# 4. get_iteration_comparison(4, 5) -> Assess progress
```

**Benefits:**
- **70-90% token reduction** - Load summaries, not full content
- **Iterative pattern discovery** - Explore trends dynamically
- **Statistical focus** - Aggregate first, deep-dive second
- **Scalable analysis** - Works with 10 or 1000 hypotheses

### Tool Definitions

```python
tool get_review_statistics(
    iteration_number: int? = None,  # None for current iteration
    group_by: string = "pattern"  # "pattern", "review_type", "hypothesis"
) -> ReviewStats {
    description: "Get aggregate statistics about reviews (pattern frequencies, average scores, etc.)"
}

tool get_reviews_by_pattern(
    pattern_keyword: string,
    min_frequency: int = 3,
    include_full_text: bool = False
) -> Review[] {
    description: "Fetch reviews mentioning a specific pattern. Set include_full_text=False for summaries only"
}

tool get_debate_key_arguments(
    min_elo_threshold: float = 1300.0,
    limit: int = 20
) -> DebateArgument[] {
    description: "Extract key arguments from high-stakes debates (hypothesis ratings above threshold)"
}

tool get_top_hypotheses(
    limit: int = 10,
    include_reviews: bool = False
) -> Hypothesis[] {
    description: "Fetch top-ranked hypotheses by Elo rating"
}

tool get_hypothesis_cluster_summary(
    cluster_id: string
) -> ClusterSummary {
    description: "Get summary of hypothesis cluster (theme, member count, average Elo)"
}

tool get_iteration_comparison(
    iteration_1: int,
    iteration_2: int
) -> IterationComparison {
    description: "Compare metrics between two iterations (Elo distribution, review quality, etc.)"
}

tool get_agent_performance_metrics(
    agent_name: string,
    metric_type: string  # "quality", "consistency", "coverage"
) -> AgentMetrics {
    description: "Get performance metrics for specific agent"
}

tool get_literature_citations(
    min_citation_count: int = 2
) -> Citation[] {
    description: "Fetch literature citations appearing in multiple hypotheses"
}

tool identify_domain_experts(
    literature_citations: Citation[],
    min_publications: int = 3
) -> Expert[] {
    description: "Identify experts based on citation authorship patterns"
}

tool compute_pattern_correlation(
    pattern_1: string,
    pattern_2: string
) -> CorrelationResult {
    description: "Compute correlation between two review patterns"
}
```

### Enhanced BAML Functions

#### Meta-Review Generation with Tool Calling

```baml
function GenerateMetaReviewWithTools(
    iteration_number: int,
    research_goal: string
) -> MetaReview {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a meta-analyst synthesizing insights from AI-generated research reviews and debates.

        Available tools:
        - get_review_statistics: Get aggregate stats (pattern frequencies, scores)
        - get_reviews_by_pattern: Fetch reviews mentioning specific patterns
        - get_debate_key_arguments: Extract key arguments from high-stakes debates
        - get_top_hypotheses: Get top-ranked hypotheses
        - get_hypothesis_cluster_summary: Understand hypothesis themes
        - get_iteration_comparison: Compare with previous iterations
        - get_agent_performance_metrics: Assess individual agent quality
        - compute_pattern_correlation: Find relationships between patterns

        {{ _.role("user") }}
        Generate comprehensive meta-review for iteration {{ iteration_number }}:
        Research goal: {{ research_goal }}

        PROCESS:
        1. Get review statistics to identify common patterns
        2. For each pattern with frequency >20%:
           - Fetch example reviews to confirm pattern
           - Assess impact on hypothesis quality
        3. Extract key debate arguments from high-Elo matches
        4. Compare iteration metrics with previous iteration
        5. Get agent performance metrics for each agent
        6. Generate actionable feedback for each agent
        7. Identify cross-cutting themes and improvements

        OUTPUT FORMAT:
        - synthesis_summary: High-level overview of findings
        - common_patterns: List of patterns with frequency, impact, examples
        - agent_specific_feedback: Tailored recommendations per agent
        - iteration_improvements: Progress metrics and next priorities
    "#
}
```

#### Research Overview Generation with Tool Calling

```baml
function GenerateResearchOverviewWithTools(
    research_goal: string,
    target_format: string = "NIH_specific_aims"
) -> ResearchOverview {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a research strategist synthesizing AI-generated hypotheses into coherent research directions.

        Available tools:
        - get_top_hypotheses: Fetch highest-rated hypotheses
        - get_hypothesis_cluster_summary: Understand thematic groupings
        - get_literature_citations: Find frequently cited papers
        - identify_domain_experts: Suggest potential collaborators

        {{ _.role("user") }}
        Create research overview for: {{ research_goal }}
        Target format: {{ target_format }}

        PROCESS:
        1. Fetch top 15-20 hypotheses by Elo rating
        2. Get cluster summaries to identify research areas
        3. For each research area:
           - Select 3-5 representative hypotheses
           - Justify area importance
           - Propose specific experiments
        4. Get literature citations for context
        5. Identify domain experts for collaboration
        6. Synthesize into {{ target_format }} format

        OUTPUT FORMAT (NIH Specific Aims):
        - executive_summary: Long-term goal and rationale
        - research_areas: 3-4 specific aims with experiments
        - innovation_highlights: Novel aspects
        - potential_collaborators: Relevant experts
    "#
}
```

#### Contact Identification with Tool Calling

```baml
function IdentifyResearchContactsWithTools(
    hypothesis_ids: string[]
) -> ContactList {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a research networking specialist identifying potential collaborators.

        Available tools:
        - get_literature_citations: Get citations from hypotheses
        - identify_domain_experts: Find experts based on publications
        - get_hypothesis_cluster_summary: Understand expertise areas needed

        {{ _.role("user") }}
        Identify research contacts relevant to these hypotheses:
        {{ hypothesis_ids }}

        PROCESS:
        1. Get all literature citations from the hypotheses
        2. Identify authors who appear in 3+ citations
        3. Get cluster summaries to understand expertise gaps
        4. Prioritize experts by relevance and publication count
        5. Group by expertise area
        6. Provide reasoning for each suggested contact

        OUTPUT FORMAT:
        - contacts: List with name, institution, expertise, reasoning
        - expertise_gaps: Areas lacking identified experts
        - collaboration_opportunities: Suggested synergies
    "#
}
```

### Tool Handler Implementations

#### Statistical Analysis Handlers

```python
class GetReviewStatisticsTool(ToolHandler):
    """Compute aggregate review statistics."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Get review statistics grouped by pattern."""
        iteration = parameters.get("iteration_number")
        group_by = parameters.get("group_by", "pattern")

        try:
            reviews = await self.context.get_reviews(iteration=iteration)

            if group_by == "pattern":
                # Extract and count patterns
                pattern_counts = {}
                for review in reviews:
                    for issue in review.identified_issues:
                        pattern_counts[issue] = pattern_counts.get(issue, 0) + 1

                return {
                    "total_reviews": len(reviews),
                    "pattern_frequencies": [
                        {
                            "pattern": pattern,
                            "count": count,
                            "percentage": round(count / len(reviews) * 100, 1)
                        }
                        for pattern, count in sorted(
                            pattern_counts.items(),
                            key=lambda x: x[1],
                            reverse=True
                        )
                    ],
                    "average_scores": {
                        "novelty": np.mean([r.novelty_score for r in reviews]),
                        "correctness": np.mean([r.correctness_score for r in reviews]),
                        "testability": np.mean([r.testability_score for r in reviews])
                    }
                }

            elif group_by == "review_type":
                # Group by review type
                by_type = {}
                for review in reviews:
                    rt = review.review_type
                    if rt not in by_type:
                        by_type[rt] = []
                    by_type[rt].append(review)

                return {
                    "review_type_distribution": {
                        rtype: len(revs)
                        for rtype, revs in by_type.items()
                    }
                }

        except Exception as e:
            return {
                "error": f"Failed to compute statistics: {str(e)}"
            }


class GetReviewsByPatternTool(ToolHandler):
    """Fetch reviews matching a specific pattern."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Find reviews mentioning pattern."""
        pattern = parameters["pattern_keyword"].lower()
        min_freq = parameters.get("min_frequency", 3)
        include_full = parameters.get("include_full_text", False)

        try:
            reviews = await self.context.get_all_reviews()

            # Filter by pattern
            matching = [
                r for r in reviews
                if any(pattern in issue.lower() for issue in r.identified_issues)
            ]

            if len(matching) < min_freq:
                return {
                    "message": f"Pattern '{pattern}' found in only {len(matching)} reviews (below threshold {min_freq})"
                }

            # Return summaries or full text
            if include_full:
                return [
                    {
                        "hypothesis_id": r.hypothesis_id,
                        "review_type": r.review_type,
                        "full_critique": r.critique,
                        "pattern_mentions": [
                            issue for issue in r.identified_issues
                            if pattern in issue.lower()
                        ]
                    }
                    for r in matching
                ]
            else:
                # Return summaries only
                return [
                    {
                        "hypothesis_id": r.hypothesis_id,
                        "pattern_summary": r.identified_issues,
                        "scores": {
                            "novelty": r.novelty_score,
                            "correctness": r.correctness_score,
                            "testability": r.testability_score
                        }
                    }
                    for r in matching
                ]

        except Exception as e:
            return {
                "error": f"Failed to fetch reviews: {str(e)}"
            }


class GetDebateKeyArgumentsTool(ToolHandler):
    """Extract key arguments from tournament debates."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Get key arguments from high-stakes debates."""
        min_elo = parameters.get("min_elo_threshold", 1300.0)
        limit = parameters.get("limit", 20)

        try:
            # Get debates involving high-rated hypotheses
            debates = await self.context.get_tournament_debates(
                min_elo=min_elo,
                limit=limit
            )

            # Extract key arguments (not full transcript)
            return [
                {
                    "match_id": d.id,
                    "hypothesis_ids": [d.hypothesis_1_id, d.hypothesis_2_id],
                    "winner_id": d.winner_id,
                    "key_arguments": d.key_arguments,  # Pre-extracted summaries
                    "decision_rationale": d.decision_rationale,
                    "avg_elo": (d.h1_elo + d.h2_elo) / 2
                }
                for d in debates
            ]

        except Exception as e:
            return {
                "error": f"Failed to fetch debates: {str(e)}"
            }


class GetIterationComparisonTool(ToolHandler):
    """Compare metrics between iterations."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Compare two iterations."""
        iter_1 = parameters["iteration_1"]
        iter_2 = parameters["iteration_2"]

        try:
            # Get hypotheses from both iterations
            hyps_1 = await self.context.get_hypotheses(iteration=iter_1)
            hyps_2 = await self.context.get_hypotheses(iteration=iter_2)

            # Compare Elo distributions
            elos_1 = [h.elo_rating for h in hyps_1]
            elos_2 = [h.elo_rating for h in hyps_2]

            # Get reviews for quality comparison
            reviews_1 = await self.context.get_reviews(iteration=iter_1)
            reviews_2 = await self.context.get_reviews(iteration=iter_2)

            return {
                "hypothesis_count": {
                    "iteration_1": len(hyps_1),
                    "iteration_2": len(hyps_2),
                    "change": len(hyps_2) - len(hyps_1)
                },
                "elo_distribution": {
                    "iteration_1": {
                        "mean": np.mean(elos_1),
                        "median": np.median(elos_1),
                        "max": max(elos_1),
                        "top_10_avg": np.mean(sorted(elos_1, reverse=True)[:10])
                    },
                    "iteration_2": {
                        "mean": np.mean(elos_2),
                        "median": np.median(elos_2),
                        "max": max(elos_2),
                        "top_10_avg": np.mean(sorted(elos_2, reverse=True)[:10])
                    },
                    "improvement": {
                        "mean_change": np.mean(elos_2) - np.mean(elos_1),
                        "top_10_change": np.mean(sorted(elos_2, reverse=True)[:10]) - np.mean(sorted(elos_1, reverse=True)[:10])
                    }
                },
                "review_quality": {
                    "iteration_1": {
                        "avg_novelty": np.mean([r.novelty_score for r in reviews_1]),
                        "avg_correctness": np.mean([r.correctness_score for r in reviews_1])
                    },
                    "iteration_2": {
                        "avg_novelty": np.mean([r.novelty_score for r in reviews_2]),
                        "avg_correctness": np.mean([r.correctness_score for r in reviews_2])
                    }
                }
            }

        except Exception as e:
            return {
                "error": f"Failed to compare iterations: {str(e)}"
            }


class GetAgentPerformanceMetricsTool(ToolHandler):
    """Get agent-specific performance metrics."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> dict:
        """Fetch performance metrics for agent."""
        agent_name = parameters["agent_name"]
        metric_type = parameters["metric_type"]

        try:
            if agent_name == "generation_agent":
                hypotheses = await self.context.get_all_hypotheses()
                reviews = await self.context.get_all_reviews()

                return {
                    "agent": "generation_agent",
                    "total_hypotheses": len(hypotheses),
                    "avg_elo": np.mean([h.elo_rating for h in hypotheses]),
                    "citation_coverage": sum(1 for h in hypotheses if h.citations) / len(hypotheses),
                    "avg_review_scores": {
                        "novelty": np.mean([r.novelty_score for r in reviews]),
                        "correctness": np.mean([r.correctness_score for r in reviews])
                    }
                }

            elif agent_name == "reflection_agent":
                reviews = await self.context.get_all_reviews()

                return {
                    "agent": "reflection_agent",
                    "total_reviews": len(reviews),
                    "review_consistency": self._compute_consistency(reviews),
                    "coverage": {
                        "novelty_reviews": sum(1 for r in reviews if r.review_type == "novelty"),
                        "correctness_reviews": sum(1 for r in reviews if r.review_type == "correctness")
                    }
                }

            elif agent_name == "ranking_agent":
                debates = await self.context.get_all_tournament_debates()

                return {
                    "agent": "ranking_agent",
                    "total_debates": len(debates),
                    "avg_debate_quality": self._assess_debate_quality(debates),
                    "ranking_convergence": self._compute_convergence()
                }

        except Exception as e:
            return {
                "error": f"Failed to fetch metrics: {str(e)}"
            }
```

#### Research Contact Handlers

```python
class GetLiteratureCitationsTool(ToolHandler):
    """Fetch literature citations from hypotheses."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: dict) -> List[dict]:
        """Get citations appearing in multiple hypotheses."""
        min_count = parameters.get("min_citation_count", 2)

        try:
            hypotheses = await self.context.get_all_hypotheses()

            # Extract all citations
            citation_map = {}
            for hyp in hypotheses:
                for citation in hyp.citations:
                    key = citation.doi or citation.title
                    if key not in citation_map:
                        citation_map[key] = {
                            "citation": citation,
                            "hypothesis_ids": []
                        }
                    citation_map[key]["hypothesis_ids"].append(hyp.id)

            # Filter by min_count
            frequent_citations = [
                {
                    "title": data["citation"].title,
                    "authors": data["citation"].authors,
                    "year": data["citation"].year,
                    "doi": data["citation"].doi,
                    "hypothesis_count": len(data["hypothesis_ids"]),
                    "hypothesis_ids": data["hypothesis_ids"]
                }
                for data in citation_map.values()
                if len(data["hypothesis_ids"]) >= min_count
            ]

            return sorted(
                frequent_citations,
                key=lambda x: x["hypothesis_count"],
                reverse=True
            )

        except Exception as e:
            return {
                "error": f"Failed to fetch citations: {str(e)}"
            }


class IdentifyDomainExpertsTool(ToolHandler):
    """Identify domain experts from citations."""

    def __init__(self, literature_client: LiteratureClient):
        self.lit_client = literature_client

    async def execute(self, parameters: dict) -> List[dict]:
        """Find experts based on authorship patterns."""
        citations = parameters["literature_citations"]
        min_pubs = parameters.get("min_publications", 3)

        try:
            # Count author appearances
            author_counts = {}
            author_details = {}

            for citation in citations:
                for author in citation["authors"]:
                    if author not in author_counts:
                        author_counts[author] = []
                    author_counts[author].append(citation)

            # Filter by min_publications
            experts = []
            for author, pubs in author_counts.items():
                if len(pubs) >= min_pubs:
                    # Fetch author details (institution, etc.)
                    details = await self.lit_client.get_author_details(author)

                    experts.append({
                        "name": author,
                        "institution": details.get("institution", "Unknown"),
                        "publication_count": len(pubs),
                        "relevant_publications": [
                            {
                                "title": p["title"],
                                "year": p["year"]
                            }
                            for p in pubs
                        ],
                        "expertise_areas": self._infer_expertise(pubs)
                    })

            return sorted(
                experts,
                key=lambda x: x["publication_count"],
                reverse=True
            )

        except Exception as e:
            return {
                "error": f"Failed to identify experts: {str(e)}"
            }

    def _infer_expertise(self, publications: List[dict]) -> List[str]:
        """Infer expertise areas from publication titles."""
        # Simple keyword extraction - could use more sophisticated NLP
        keywords = set()
        for pub in publications:
            title = pub["title"].lower()
            # Extract key domain terms (simplified)
            if "fibrosis" in title:
                keywords.add("liver fibrosis")
            if "crispr" in title:
                keywords.add("gene editing")
            # ... more patterns ...

        return list(keywords)
```

### Integration with MetaReviewAgent

```python
class MetaReviewAgent:
    """Meta-analysis agent with tool calling enhancement."""

    def __init__(
        self,
        context_memory: ContextMemory,
        literature_client: LiteratureClient,
        tool_registry: ToolRegistry
    ):
        self.context = context_memory
        self.lit_client = literature_client
        self.tool_registry = tool_registry
        self._register_tools()

    def _register_tools(self):
        """Register meta-review specific tools."""
        self.tool_registry.register(
            "get_review_statistics",
            GetReviewStatisticsTool(self.context)
        )
        self.tool_registry.register(
            "get_reviews_by_pattern",
            GetReviewsByPatternTool(self.context)
        )
        self.tool_registry.register(
            "get_debate_key_arguments",
            GetDebateKeyArgumentsTool(self.context)
        )
        self.tool_registry.register(
            "get_top_hypotheses",
            GetTopHypothesesTool(self.context)
        )
        self.tool_registry.register(
            "get_iteration_comparison",
            GetIterationComparisonTool(self.context)
        )
        self.tool_registry.register(
            "get_agent_performance_metrics",
            GetAgentPerformanceMetricsTool(self.context)
        )
        self.tool_registry.register(
            "get_literature_citations",
            GetLiteratureCitationsTool(self.context)
        )
        self.tool_registry.register(
            "identify_domain_experts",
            IdentifyDomainExpertsTool(self.lit_client)
        )

    async def generate_meta_review(
        self,
        iteration_number: int,
        research_goal: str
    ) -> MetaReview:
        """Generate meta-review using tool-enhanced analysis."""
        from baml_client import b

        # LLM discovers patterns iteratively using tools
        meta_review = await b.GenerateMetaReviewWithTools(
            iteration_number=iteration_number,
            research_goal=research_goal
        )

        return meta_review

    async def generate_research_overview(
        self,
        research_goal: str,
        target_format: str = "NIH_specific_aims"
    ) -> ResearchOverview:
        """Generate research overview using tool-enhanced synthesis."""
        from baml_client import b

        overview = await b.GenerateResearchOverviewWithTools(
            research_goal=research_goal,
            target_format=target_format
        )

        return overview
```

### Example Meta-Review Flow

#### Efficient Pattern Discovery

```
Task: Generate meta-review for iteration 5 (45 hypotheses, 135 reviews, 180 debates)

LLM reasoning (via tool calls):
1. [Calls get_review_statistics(iteration_number=5, group_by="pattern")]
   -> Gets: {
        "pattern_frequencies": [
          {"pattern": "blood-brain barrier", "count": 38, "percentage": 84.4},
          {"pattern": "incomplete mechanism", "count": 28, "percentage": 62.2},
          ...
        ],
        "average_scores": {"novelty": 0.72, "correctness": 0.68}
      }
   -> INSIGHT: BBB is major issue (84% frequency)

2. [Calls get_reviews_by_pattern("blood-brain barrier", include_full_text=False)]
   -> Gets: 38 review summaries confirming BBB concerns
   -> PATTERN CONFIRMED: High-impact pattern requiring feedback

3. [Calls get_debate_key_arguments(min_elo_threshold=1300, limit=15)]
   -> Gets: Key arguments from top debates
   -> INSIGHT: Top hypotheses focus on BBB-permeable compounds

4. [Calls get_iteration_comparison(4, 5)]
   -> Gets: {
        "elo_distribution": {
          "improvement": {"mean_change": +45, "top_10_change": +62}
        }
      }
   -> INSIGHT: Significant improvement over iteration 4

5. [Calls get_agent_performance_metrics("generation_agent", "quality")]
   -> Gets: {"citation_coverage": 0.95, "avg_elo": 1285}
   -> FEEDBACK: Strong citation usage, could improve hypothesis quality

6. [Generates comprehensive meta-review with actionable feedback]

Token savings: ~78%
- Used statistics instead of loading all 135 reviews
- Fetched summaries instead of full debate transcripts
- Computed aggregates instead of passing raw data
- Only deep-dived into high-frequency patterns
```

### Testing Strategy

#### Unit Tests

```python
# tests/unit/test_meta_review_agent_tools.py

@pytest.mark.asyncio
async def test_get_review_statistics_tool():
    """Test review statistics computation."""
    context = MockContextMemory()
    tool = GetReviewStatisticsTool(context)

    result = await tool.execute({
        "iteration_number": 5,
        "group_by": "pattern"
    })

    assert result["total_reviews"] > 0
    assert "pattern_frequencies" in result
    assert "average_scores" in result

@pytest.mark.asyncio
async def test_get_iteration_comparison_tool():
    """Test iteration comparison."""
    context = MockContextMemory()
    tool = GetIterationComparisonTool(context)

    result = await tool.execute({
        "iteration_1": 4,
        "iteration_2": 5
    })

    assert "hypothesis_count" in result
    assert "elo_distribution" in result
    assert "improvement" in result["elo_distribution"]
```

#### Integration Tests

```python
# tests/integration/test_phase14_meta_review_real.py

@pytest.mark.real_llm
async def test_meta_review_with_tools():
    """Test tool-enhanced meta-review generation."""
    meta_agent = MetaReviewAgent(context, lit_client, tool_registry)

    # Real LLM meta-review with tools
    meta_review = await meta_agent.generate_meta_review(
        iteration_number=5,
        research_goal="liver fibrosis treatments"
    )

    # Verify comprehensive analysis
    assert len(meta_review.common_patterns) >= 3
    assert all(p.frequency >= 3 for p in meta_review.common_patterns)
    assert "generation_agent" in meta_review.agent_specific_feedback
    assert len(meta_review.iteration_improvements.next_iteration_priorities) > 0

    # Verify tool efficiency
    assert meta_review.tool_calls_made > 5  # Used multiple tools
    assert "get_review_statistics" in meta_review.tools_used
```

### Performance Metrics

#### Token Reduction

```
Without tools (BAML-only):
- 45 hypotheses × 1000 tokens = 45,000 tokens
- 135 reviews × 500 tokens = 67,500 tokens
- 180 debates × 800 tokens = 144,000 tokens
- Total context: ~256,000 tokens (exceeds limits!)

With tools:
- Statistics call: ~500 tokens
- Pattern summaries: ~5,000 tokens
- Key arguments: ~8,000 tokens
- Iteration comparison: ~2,000 tokens
- Agent metrics: ~3,000 tokens
- Total context: ~18,500 tokens (-93% reduction!)
```

#### Quality Metrics

```
Success criteria:
- Pattern detection accuracy: >90% vs manual analysis
- Feedback actionability: >85% implementable recommendations
- Overview coherence: >4.5/5 expert rating
- Contact relevance: >85% appropriate suggestions
```

### Migration Plan

#### Week 1-2: Statistical Tools
- Implement review statistics and pattern detection tools
- Implement iteration comparison tools
- Write unit tests for statistical computations

#### Week 3-4: Analysis Tools
- Implement debate argument extraction
- Implement agent performance metrics
- Test with mocked data

#### Week 5-6: Contact Identification
- Implement literature citation tools
- Implement domain expert identification
- Integrate with literature APIs

#### Week 7-8: BAML Integration & Testing
- Implement GenerateMetaReviewWithTools BAML function
- Implement GenerateResearchOverviewWithTools
- Real LLM testing with full iteration data
- Measure token reduction and quality

#### Week 9-10: Production Deployment
- Deploy tool-enhanced meta-review
- Run side-by-side with BAML-only for validation
- Monitor feedback quality
- Full migration after validation

### Success Metrics

```yaml
phase_14_success_criteria:
  token_efficiency:
    target: "70-90% reduction in context tokens"
    measurement: "Average tokens for meta-review generation"

  scalability:
    target: "Handle 100+ hypotheses without context overflow"
    measurement: "Maximum hypothesis count processable"

  pattern_detection:
    target: ">90% pattern detection accuracy"
    measurement: "Agreement with expert manual analysis"

  feedback_quality:
    target: ">85% actionable recommendations"
    measurement: "Expert review of feedback implementability"
```

## Autonomous Monitoring Loops (ACADEMY-Inspired Pattern)

### Overview

The Meta-Review Agent can optionally run in **autonomous monitoring mode**, continuously watching research progress and proactively intervening when issues are detected. This pattern is inspired by ACADEMY's `@loop` decorator for autonomous agent behavior.

### Motivation

**Current (Reactive)**: Meta-Review Agent generates reports only when explicitly requested by Supervisor
- Supervisor must detect issues manually
- Feedback only provided after iteration completes
- No proactive quality assurance

**Enhanced (Autonomous)**: Meta-Review Agent continuously monitors research health
- Detects stagnation, quality degradation, conflicting patterns automatically
- Triggers interventions without waiting for Supervisor
- Provides real-time quality assurance
- Reduces user intervention requirements

### Behavioral Contract

**Autonomous Monitoring Mode**:
- MUST run in background without blocking other agent operations
- MUST check research health at configurable intervals (default: 10 minutes)
- MUST gracefully shutdown when requested
- SHOULD log all detected issues and interventions
- SHOULD avoid duplicate interventions (track recent actions)

**Intervention Triggers**:
- Research stagnation: No high-quality hypotheses in >4 hours
- Quality degradation: Average review score <0.3
- Conflicting evidence: >5 hypotheses with contradictory reviews
- Ranking convergence failure: Elo ratings not stabilizing
- Agent performance decline: Metrics drop below thresholds

### Implementation

#### Agent Class Structure

```python
class MetaReviewAgent:
    """Meta-analysis agent with autonomous monitoring."""

    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor_agent: Optional['SupervisorAgent'] = None,
        literature_client: Optional[LiteratureClient] = None,
        tool_registry: Optional[ToolRegistry] = None,
        monitoring_config: Optional[dict] = None
    ):
        self.context = context_memory
        self.supervisor = supervisor_agent
        self.lit_client = literature_client
        self.tool_registry = tool_registry

        # Autonomous monitoring state
        self.monitoring_task: Optional[asyncio.Task] = None
        self._shutdown_event = asyncio.Event()
        self._last_interventions: dict[str, float] = {}  # Track recent actions

        # Configuration
        self.config = monitoring_config or {
            'check_interval': 600,  # 10 minutes
            'stagnation_threshold_hours': 4,
            'quality_threshold': 0.3,
            'conflict_threshold': 5,
            'intervention_cooldown': 3600  # 1 hour between same intervention
        }

    async def start_monitoring(self):
        """Start autonomous research health monitoring loop.

        This enables proactive quality assurance and intervention.
        The monitoring loop runs in the background without blocking
        other agent operations.

        Raises:
            RuntimeError: If monitoring is already running
        """
        if self.monitoring_task is not None:
            raise RuntimeError("Monitoring loop is already running")

        logger.info("Starting autonomous monitoring loop")
        self.monitoring_task = asyncio.create_task(self._monitoring_loop())

    async def stop_monitoring(self):
        """Gracefully stop autonomous monitoring loop.

        Waits for current monitoring cycle to complete before stopping.
        """
        if self.monitoring_task is None:
            logger.warning("Monitoring loop not running")
            return

        logger.info("Stopping autonomous monitoring loop")
        self._shutdown_event.set()

        try:
            await asyncio.wait_for(self.monitoring_task, timeout=30.0)
        except asyncio.TimeoutError:
            logger.error("Monitoring loop did not stop gracefully, cancelling")
            self.monitoring_task.cancel()

        self.monitoring_task = None
        self._shutdown_event.clear()

    async def _monitoring_loop(self):
        """Main autonomous monitoring loop (inspired by ACADEMY @loop pattern).

        Continuously monitors research health and triggers interventions
        when issues are detected. Runs until shutdown_event is set.
        """
        while not self._shutdown_event.is_set():
            try:
                await self._check_research_health()
            except Exception as e:
                logger.error(f"Error in monitoring loop: {e}", exc_info=True)

            # Wait for next check interval or shutdown
            try:
                await asyncio.wait_for(
                    self._shutdown_event.wait(),
                    timeout=self.config['check_interval']
                )
            except asyncio.TimeoutError:
                pass  # Normal - time to check again

    async def _check_research_health(self):
        """Check research health and trigger interventions if needed.

        Monitors multiple dimensions:
        - Hypothesis quality and generation rate
        - Review consistency and scores
        - Ranking convergence
        - Agent performance metrics

        Triggers interventions when thresholds are exceeded.
        """
        logger.debug("Checking research health...")

        # Get current research statistics
        stats = await self.context.get_review_statistics()

        # Check for stagnation
        await self._check_stagnation(stats)

        # Check for quality issues
        await self._check_quality(stats)

        # Check for conflicting evidence
        await self._check_conflicts(stats)

        # Check for ranking convergence
        await self._check_ranking_convergence()

        # Check agent performance
        await self._check_agent_performance()

    async def _check_stagnation(self, stats: dict):
        """Detect research stagnation and trigger paradigm shift if needed.

        Args:
            stats: Current research statistics
        """
        hours_since_good_hyp = stats.get('hours_since_last_good_hypothesis', 0)
        threshold = self.config['stagnation_threshold_hours']

        if hours_since_good_hyp > threshold:
            # Check intervention cooldown
            if self._should_intervene('stagnation'):
                logger.warning(
                    f"Research stagnation detected: "
                    f"{hours_since_good_hyp:.1f} hours since last good hypothesis"
                )

                if self.supervisor:
                    await self.supervisor.suggest_paradigm_shift(
                        reason="Stagnation detected by autonomous monitoring"
                    )

                self._record_intervention('stagnation')

    async def _check_quality(self, stats: dict):
        """Detect quality degradation and trigger mass evolution if needed.

        Args:
            stats: Current research statistics
        """
        avg_score = stats.get('avg_review_score', 1.0)
        threshold = self.config['quality_threshold']

        if avg_score < threshold:
            if self._should_intervene('quality'):
                logger.warning(
                    f"Low hypothesis quality detected: "
                    f"avg_score={avg_score:.2f} (threshold={threshold})"
                )

                # Trigger meta-review to identify specific issues
                meta_review = await self.generate_meta_review(
                    iteration_number=stats.get('current_iteration', 0),
                    research_goal=stats.get('research_goal', 'unknown')
                )

                # Share findings with supervisor for evolution trigger
                if self.supervisor:
                    await self.supervisor.handle_quality_alert(
                        meta_review=meta_review,
                        avg_score=avg_score
                    )

                self._record_intervention('quality')

    async def _check_conflicts(self, stats: dict):
        """Detect conflicting reviews and synthesize resolution.

        Args:
            stats: Current research statistics
        """
        conflicts = stats.get('conflicting_reviews_count', 0)
        threshold = self.config['conflict_threshold']

        if conflicts > threshold:
            if self._should_intervene('conflicts'):
                logger.info(
                    f"Found {conflicts} conflicting reviews, "
                    f"synthesizing conflict resolution"
                )

                # Generate conflict resolution analysis
                await self._synthesize_conflict_resolution()

                self._record_intervention('conflicts')

    async def _check_ranking_convergence(self):
        """Monitor ranking convergence and detect issues."""
        try:
            # Get Elo rating stability metrics
            convergence = await self.context.get_ranking_convergence_metrics()

            if not convergence.get('is_converging', True):
                logger.warning(
                    f"Ranking not converging: "
                    f"variance={convergence.get('variance', 0):.2f}"
                )

                # Could trigger additional ranking rounds or analysis

        except Exception as e:
            logger.error(f"Error checking ranking convergence: {e}")

    async def _check_agent_performance(self):
        """Monitor individual agent performance metrics."""
        try:
            for agent_name in ['generation', 'reflection', 'ranking', 'evolution']:
                metrics = await self.context.get_agent_state(f'{agent_name}_agent')

                # Check for performance degradation
                if metrics.get('recent_quality_score', 1.0) < 0.5:
                    logger.warning(
                        f"{agent_name} agent performance degraded: "
                        f"score={metrics.get('recent_quality_score', 0):.2f}"
                    )

        except Exception as e:
            logger.error(f"Error checking agent performance: {e}")

    async def _synthesize_conflict_resolution(self):
        """Synthesize resolution for conflicting reviews.

        Analyzes conflicting reviews and generates meta-analysis
        to help resolve contradictions.
        """
        # Get conflicting reviews
        conflicts = await self.context.get_conflicting_reviews()

        # Generate synthesis using BAML
        from baml_client import b

        resolution = await b.SynthesizeConflictResolution(
            conflicts=conflicts
        )

        # Store resolution for supervisor/user review
        await self.context.store_conflict_resolution(resolution)

        logger.info(f"Synthesized resolution for {len(conflicts)} conflicts")

    def _should_intervene(self, intervention_type: str) -> bool:
        """Check if intervention should be triggered (respects cooldown).

        Args:
            intervention_type: Type of intervention (stagnation, quality, conflicts)

        Returns:
            bool: True if intervention should proceed
        """
        import time

        last_time = self._last_interventions.get(intervention_type, 0)
        cooldown = self.config['intervention_cooldown']

        return (time.time() - last_time) > cooldown

    def _record_intervention(self, intervention_type: str):
        """Record intervention timestamp to prevent duplicate actions.

        Args:
            intervention_type: Type of intervention performed
        """
        import time
        self._last_interventions[intervention_type] = time.time()
```

#### BAML Function for Conflict Resolution

```baml
// baml_src/meta_review.baml

function SynthesizeConflictResolution(
    conflicts: ConflictingReviewSet[]
) -> ConflictResolution {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert at resolving contradictions in scientific reviews.

        {{ _.role("user") }}
        Analyze these conflicting reviews and synthesize a resolution:

        {% for conflict in conflicts %}
        Hypothesis: {{ conflict.hypothesis_id }}
        Review 1: {{ conflict.review_1_summary }}
        Review 2: {{ conflict.review_2_summary }}
        Contradiction: {{ conflict.conflict_description }}
        {% endfor %}

        Provide:
        1. Root cause of each conflict
        2. Which review is more scientifically sound (if determinable)
        3. Synthesis that resolves the contradiction
        4. Recommended action (revise hypothesis, get expert review, etc.)
    "#
}
```

#### Supervisor Integration

```python
class SupervisorAgent:
    """Supervisor with autonomous monitoring support."""

    async def suggest_paradigm_shift(self, reason: str):
        """Triggered by meta-review autonomous monitoring.

        Args:
            reason: Explanation of why paradigm shift is needed
        """
        logger.info(f"Paradigm shift suggested: {reason}")

        # Log event for user
        await self.context.log_event({
            'type': 'paradigm_shift_suggestion',
            'reason': reason,
            'timestamp': datetime.now()
        })

        # Could automatically trigger new generation strategy
        # or notify user for decision

    async def handle_quality_alert(
        self,
        meta_review: MetaReview,
        avg_score: float
    ):
        """Handle quality degradation alert from autonomous monitoring.

        Args:
            meta_review: Detailed analysis of quality issues
            avg_score: Current average quality score
        """
        logger.warning(f"Quality alert: avg_score={avg_score:.2f}")

        # Extract actionable recommendations
        recommendations = meta_review.agent_specific_feedback.get(
            'evolution_agent',
            {}
        ).get('specific_recommendations', [])

        if recommendations:
            # Trigger evolution with specific improvements
            await self.evolution_agent.trigger_mass_evolution(
                focus_areas=recommendations
            )
```

### Configuration

```yaml
# .aicoscientist/config.yaml

meta_review_agent:
  autonomous_monitoring:
    enabled: true  # Enable/disable autonomous monitoring
    check_interval: 600  # Check every 10 minutes

    thresholds:
      stagnation_hours: 4  # Trigger if no good hyp in 4 hours
      quality_score: 0.3   # Trigger if avg score < 0.3
      conflicts: 5         # Trigger if >5 conflicting reviews

    intervention_cooldown: 3600  # 1 hour between same intervention

    log_interventions: true  # Log all interventions to file
```

### Testing

```python
# tests/unit/test_meta_review_monitoring.py

@pytest.mark.asyncio
async def test_autonomous_monitoring_start_stop():
    """Test monitoring loop lifecycle."""
    agent = MetaReviewAgent(mock_context)

    # Start monitoring
    await agent.start_monitoring()
    assert agent.monitoring_task is not None

    # Stop monitoring
    await agent.stop_monitoring()
    assert agent.monitoring_task is None

@pytest.mark.asyncio
async def test_stagnation_detection():
    """Test stagnation detection and intervention."""
    agent = MetaReviewAgent(mock_context, mock_supervisor)

    # Mock stagnant research
    mock_context.set_stats({'hours_since_last_good_hypothesis': 5})

    await agent._check_stagnation(mock_context.stats)

    # Verify intervention triggered
    assert mock_supervisor.suggest_paradigm_shift.called

@pytest.mark.asyncio
async def test_intervention_cooldown():
    """Test intervention cooldown prevents duplicates."""
    agent = MetaReviewAgent(mock_context)

    # First intervention should proceed
    assert agent._should_intervene('stagnation') == True
    agent._record_intervention('stagnation')

    # Second intervention should be blocked (cooldown)
    assert agent._should_intervene('stagnation') == False

# tests/integration/test_phase15_autonomous_monitoring_real.py

@pytest.mark.real_llm
async def test_autonomous_monitoring_real_workflow():
    """Test autonomous monitoring with real research data."""
    agent = MetaReviewAgent(context, supervisor, lit_client, tool_registry)

    # Start monitoring
    await agent.start_monitoring()

    # Simulate research workflow
    # ... generate hypotheses, reviews, etc ...

    # Wait for monitoring to detect issues (if any)
    await asyncio.sleep(15)  # Wait for one monitoring cycle

    # Stop monitoring
    await agent.stop_monitoring()

    # Verify monitoring logged health checks
    events = await context.get_logged_events(type='monitoring_check')
    assert len(events) > 0
```

### Benefits

1. **Proactive Quality Assurance**: Detects issues before user notices
2. **Reduced User Intervention**: System self-corrects quality problems
3. **Continuous Improvement**: Always monitoring for optimization opportunities
4. **Early Warning System**: Alerts before research goes off-track
5. **Scalable**: Works in background without blocking other operations

### Migration Path

**Phase 15a (Initial)**: Implement reactive meta-review (current spec)
**Phase 15b (Enhancement)**: Add autonomous monitoring loops
- Default disabled, opt-in via config
- Simple interventions (logging only)
- Gradually add Supervisor integration

**Phase 16+**: Full autonomous mode
- Enabled by default
- Sophisticated interventions
- Machine learning for threshold tuning