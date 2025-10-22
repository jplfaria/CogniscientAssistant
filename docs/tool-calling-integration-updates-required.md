# Tool Calling Integration: Required Updates

**Created:** 2025-10-22
**Status:** Planning
**Priority:** Very High

## Overview

This document outlines all required updates to specs, implementation plan, test expectations, and documentation to integrate Argo native tool/function calling into the AI Co-Scientist system.

## Executive Summary

### Phases Requiring Updates

| Phase | Status | Priority | Updates Required |
|-------|--------|----------|------------------|
| **Phase 19 (Literature Search)** | Not Implemented | Very High | ✅ Spec exists, needs tool calling section |
| **Phase 21 (Conversational AI)** | Not Implemented | Very High | ✅ Spec exists, needs tool calling section |
| **Phase 11 (Ranking Agent)** | Implemented | High | ⚠️ Spec needs tool calling enhancement section |
| **Phase 14 (Meta-Review Agent)** | Implemented | High | ⚠️ Spec needs tool calling enhancement section |
| **Phase 12 (Evolution Agent)** | Implemented | Medium | ⚠️ Spec needs tool calling enhancement section |

---

## 1. Specification Updates Required

### 1.1 Phase 19: Scientific Literature Search (`specs/029-scientific-literature-search.md`)

**Status:** ✅ Spec exists

**Updates Needed:**

Add new section after line 267 (after Phase 2 description):

```markdown
### Tool Calling Integration (Argo Native Functions)

**Approach:** Hybrid - BAML handles analysis, tools handle API interactions

#### Tool Definitions

**1. `search_semantic_scholar`**
```python
tool search_semantic_scholar(
    query: string,
    limit: int = 20,
    year_filter: string? = None,
    min_citations: int = 5
) -> Paper[] {
    description: "Search Semantic Scholar API for research papers"
}
```

**2. `get_paper_details`**
```python
tool get_paper_details(paper_id: string) -> Paper {
    description: "Fetch full metadata for a specific paper including references"
}
```

**3. `verify_citation`**
```python
tool verify_citation(doi: string) -> bool {
    description: "Check if a citation with given DOI exists in Semantic Scholar"
}
```

**4. `download_pdf`** (paper-qa integration)
```python
tool download_pdf(paper_id: string) -> string {
    description: "Download and index paper PDF for deep analysis, returns local_path"
}
```

#### Updated BAML Function

```baml
function GenerateHypothesisFromLiteratureWithTools(
    research_goal: string,
    domain: string
) -> HypothesisWithEvidence {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert scientific hypothesis generator with access to literature search tools.

        {{ _.role("user") }}
        Generate a hypothesis for: {{ research_goal }}
        Domain: {{ domain }}

        PROCESS:
        1. Use search_semantic_scholar to find relevant papers (limit=20, min_citations=5)
        2. Analyze the papers to extract key findings
        3. Generate a hypothesis grounded in the literature
        4. Use verify_citation to ensure all citations are valid before finalizing

        Requirements:
        - Build on existing findings but propose something novel
        - Cite specific papers as evidence
        - Include direct quotes when possible
        - Rate evidence strength honestly (STRONG/MODERATE/WEAK/SPECULATIVE)
    "#
}
```

#### Benefits Over BAML-Only Approach

1. **Zero Hallucinated Citations:** LLM can verify citations before returning
2. **Iterative Query Refinement:** LLM can refine search queries based on initial results
3. **On-Demand Paper Fetching:** LLM only retrieves papers it actually needs
4. **Reduced Token Usage:** ~30-40% reduction by fetching abstracts on-demand vs bulk loading

#### Implementation Priority

**Very High** - Literature search is API-heavy, perfect for tool calling.
```

---

### 1.2 Phase 21: Conversational AI (`specs/031-conversational-ai-architecture.md`)

**Status:** ✅ Spec exists

**Updates Needed:**

Add new section after line 455 (after BAML functions):

```markdown
### Tool Calling Integration (System Actions)

**Approach:** Hybrid - BAML handles conversation, tools handle system actions

**THE KILLER USE CASE:** Natural language interface to system operations

#### Core System Action Tools

**1. `start_research`**
```python
tool start_research(
    goal: string,
    domain: string,
    constraints: string[]
) -> string {  # Returns research_id
    description: "Start a new research project and return research_id"
}
```

**2. `get_research_status`**
```python
tool get_research_status(research_id: string) -> ResearchStatus {
    description: "Get current status of research project"
}
```

**3. `generate_hypotheses`**
```python
tool generate_hypotheses(
    research_id: string,
    count: int,
    method: string  # "literature_based", "first_principles", "analogical"
) -> string[] {  # Returns hypothesis_ids
    description: "Generate hypotheses and return hypothesis IDs"
}
```

**4. `review_hypothesis`**
```python
tool review_hypothesis(
    hypothesis_id: string,
    review_type: string  # "initial", "full", "deep_verification"
) -> Review {
    description: "Request critique of hypothesis and return review"
}
```

**5. `rank_hypotheses`**
```python
tool rank_hypotheses(
    research_id: string,
    method: string = "tournament"
) -> RankingResult {
    description: "Run tournament ranking and return top hypotheses"
}
```

**6. `get_top_hypotheses`**
```python
tool get_top_hypotheses(
    research_id: string,
    limit: int = 10
) -> Hypothesis[] {
    description: "Fetch top-ranked hypotheses by Elo rating"
}
```

**7. `evolve_hypothesis`**
```python
tool evolve_hypothesis(
    hypothesis_id: string,
    strategy: string  # "refine", "combine", "paradigm_shift"
) -> string {  # Returns new_hypothesis_id
    description: "Evolve hypothesis using specified strategy"
}
```

#### Updated Conversation Handler

```baml
function HandleUserMessageWithTools(
    message: string,
    conversation_history: Message[],
    session_state: ConversationState
) -> string {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are AI Co-Scientist, a helpful research assistant with access to system tools.

        Available tools:
        - start_research: Begin new research
        - get_research_status: Check progress
        - generate_hypotheses: Create new hypotheses
        - review_hypothesis: Request critique
        - rank_hypotheses: Run tournament
        - get_top_hypotheses: Fetch results
        - evolve_hypothesis: Improve hypothesis

        {{ _.role("user") }}
        User: {{ message }}

        Conversation History:
        {% for msg in conversation_history[-5:] %}
        {{ msg.role }}: {{ msg.content }}
        {% endfor %}

        Current Session State:
        Research ID: {{ session_state.research_id or "None" }}
        Active Hypotheses: {{ session_state.active_hypotheses | length }}

        Respond naturally and use tools as needed to fulfill the user's request.
        After using tools, explain what you did and present results clearly.
    "#
}
```

#### Example User Experience

```
User: "Find treatments for liver fibrosis"
AI: [Calls start_research("liver fibrosis treatments", "biology", [])]
    "I've started research project res_abc123 on liver fibrosis treatments!
     Would you like me to generate hypotheses now?"

User: "Yes, generate 10 hypotheses using literature"
AI: [Calls generate_hypotheses("res_abc123", 10, "literature_based")]
    "Generating 10 literature-based hypotheses... Done! Top hypothesis:
     'Target KDM4A histone demethylase to reverse fibrosis' (Elo: 1405)
     Would you like me to review this hypothesis?"

User: "Yes, give me a full review"
AI: [Calls review_hypothesis("hyp_001", "full")]
    "Full review complete! The hypothesis scores:
     - Correctness: 0.85
     - Novelty: 0.78
     - Feasibility: 0.82

     Key strengths: Strong experimental protocol, good literature grounding

     Would you like to see the detailed review or generate more hypotheses?"
```

#### Benefits Over Intent Handler Approach

1. **Natural Workflow:** No command parsing, LLM directly calls functions
2. **Context-Aware Actions:** LLM uses conversation history to make intelligent tool calls
3. **Error Handling:** LLM can retry failed actions or ask clarifying questions
4. **Multi-Step Workflows:** LLM chains tools naturally (start → generate → review → rank)

#### Implementation Priority

**Very High** - This is THE killer feature for user experience.
```

---

### 1.3 Phase 11: Ranking Agent (`specs/009-ranking-agent.md`)

**Status:** ⚠️ Needs enhancement section added

**Updates Needed:**

Add new section (after Implementation Details):

```markdown
## Tool Calling Enhancement (Post-Implementation)

**Status:** Enhancement to existing implementation
**Priority:** High
**Benefit:** 40-60% token reduction, better tournament context

### Problem with Current BAML-Only Approach

Current implementation passes full `Hypothesis` objects to BAML functions:

```python
result = await b.CompareHypotheses(
    hypothesis1=full_hyp1_object,  # 500-1000 tokens
    hypothesis2=full_hyp2_object,  # 500-1000 tokens
    comparison_criteria=criteria
)
```

**Issues:**
1. **Token Waste:** Most fields unused in comparison (e.g., required_resources, assumptions)
2. **No Dynamic Context:** Tournament history not available to LLM
3. **Manual Elo Updates:** Python code updates ratings after LLM decision

### Tool-Enhanced Approach

#### Tool Definitions

**1. `get_hypothesis_details`**
```python
tool get_hypothesis_details(
    hypothesis_id: string,
    fields: string[]? = None  # Optional field selection
) -> Hypothesis {
    description: "Retrieve hypothesis data, optionally selecting specific fields"
}
```

**2. `get_tournament_context`**
```python
tool get_tournament_context(
    hypothesis1_id: string,
    hypothesis2_id: string
) -> TournamentContext {
    description: "Get past match history and Elo trajectory for both hypotheses"
}
```

**3. `update_elo_ratings`**
```python
tool update_elo_ratings(
    winner_id: string,
    loser_id: string,
    k_factor: float = 32.0
) -> EloUpdate {
    description: "Update Elo ratings atomically and return new ratings"
}
```

**4. `get_cluster_context`**
```python
tool get_cluster_context(hypothesis_id: string) -> ClusterInfo {
    description: "Get proximity data and cluster membership for hypothesis"
}
```

#### Updated BAML Function

```baml
function CompareHypothesesWithTools(
    hypothesis1_id: string,  # Just IDs, not full objects
    hypothesis2_id: string,
    comparison_criteria: string[]
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert hypothesis evaluator with access to research data tools.

        {{ _.role("user") }}
        Compare hypotheses {{ hypothesis1_id }} and {{ hypothesis2_id }}.

        Criteria: {{ comparison_criteria }}

        PROCESS:
        1. Use get_hypothesis_details to retrieve both hypotheses (fields: summary, novelty_claim, confidence_score)
        2. Use get_tournament_context to see if they've been compared before
        3. Use get_cluster_context to understand their conceptual similarity
        4. Make your comparison decision
        5. Use update_elo_ratings to update the winner's rating

        Provide:
        - Winner ID (hypothesis1_id or hypothesis2_id)
        - Confidence (0.0-1.0)
        - Reasoning (explain decision)
    "#
}
```

### Benefits

1. **40-60% Token Reduction:** LLM only loads fields it needs
2. **Tournament History:** LLM considers past match outcomes
3. **Cluster Awareness:** LLM knows if hypotheses are conceptually similar
4. **Atomic Updates:** Elo ratings updated immediately, no race conditions

### Migration Strategy

1. **Phase 1:** Add tool definitions and handlers
2. **Phase 2:** Create `CompareHypothesesWithTools` alongside existing function
3. **Phase 3:** A/B test both approaches on 100 tournaments
4. **Phase 4:** Migrate to tool-enhanced version if metrics improve
5. **Phase 5:** Keep BAML-only as fallback

### Success Metrics

- Token usage per comparison: <500 tokens (currently ~1500)
- Tournament quality: Elo convergence in <50 matches (currently ~75)
- Context awareness: >80% of comparisons reference tournament history
```

---

### 1.4 Phase 14: Meta-Review Agent (`specs/012-meta-review-agent.md`)

**Status:** ⚠️ Needs enhancement section added

**Updates Needed:**

Add new section (after Implementation Details):

```markdown
## Tool Calling Enhancement (Post-Implementation)

**Status:** Enhancement to existing implementation
**Priority:** High
**Benefit:** 70-90% token reduction for large-scale analysis

### Problem with Current BAML-Only Approach

Meta-Review processes the MOST data of any agent:

```python
# Current approach - MASSIVE token usage
all_hypotheses = await context_memory.get_all_hypotheses(research_id)  # 87 objects
all_reviews = await context_memory.get_all_reviews(research_id)  # 245 objects

result = await b.SynthesizeFindings(
    hypotheses=all_hypotheses,  # 40,000-60,000 tokens!
    reviews=all_reviews,  # 80,000-120,000 tokens!
    research_goal=goal
)
```

**Issues:**
1. **Extreme Token Waste:** Passing 87 hypothesis objects when analyzing only top 10
2. **No Aggregation:** LLM manually calculates statistics (slow, error-prone)
3. **No Historical Comparison:** Can't query previous iteration metrics
4. **Memory Limits:** May exceed model context window (200K tokens)

### Tool-Enhanced Approach

#### Tool Definitions

**1. `query_hypotheses_by_criteria`**
```python
tool query_hypotheses_by_criteria(
    research_id: string,
    category: string? = None,  # "literature_based", "first_principles", etc.
    min_elo: float? = None,
    max_elo: float? = None,
    generation_method: string? = None,
    limit: int = 100
) -> Hypothesis[] {
    description: "Query hypothesis database with filters"
}
```

**2. `aggregate_review_statistics`**
```python
tool aggregate_review_statistics(
    research_id: string,
    review_type: string? = None,
    score_fields: string[]  # e.g., ["scientific_validity", "novelty"]
) -> map<string, float> {
    description: "Calculate aggregate statistics (mean, median, std) across reviews"
}
```

**3. `get_iteration_metrics`**
```python
tool get_iteration_metrics(
    research_id: string,
    iteration_number: int
) -> IterationMetrics {
    description: "Retrieve metrics from a specific research iteration"
}
```

**4. `get_agent_performance_trends`**
```python
tool get_agent_performance_trends(
    research_id: string,
    agent_type: string,  # "generation", "reflection", "ranking", "evolution"
    last_n_iterations: int = 5
) -> PerformanceTrend {
    description: "Get agent performance trends over recent iterations"
}
```

**5. `get_elo_distribution`**
```python
tool get_elo_distribution(
    research_id: string,
    bins: int = 10
) -> EloDistribution {
    description: "Get histogram of Elo ratings across all hypotheses"
}
```

#### Updated BAML Function

```baml
function SynthesizeFindingsWithTools(
    research_goal: string,
    research_id: string,
    iteration_number: int,
    top_n: int = 10
) -> ResearchOverview {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert research synthesizer with access to data analysis tools.

        {{ _.role("user") }}
        Synthesize research findings for iteration {{ iteration_number }}.
        Research Goal: {{ research_goal }}

        PROCESS:
        1. Use query_hypotheses_by_criteria to fetch top {{ top_n }} hypotheses by Elo
        2. Use aggregate_review_statistics to get overall review patterns
        3. Use get_iteration_metrics to compare with previous iterations
        4. Use get_agent_performance_trends to assess agent quality
        5. Use get_elo_distribution to understand hypothesis quality distribution

        Generate a comprehensive research overview with:
        - Executive summary (2-3 sentences)
        - Research areas (group related top hypotheses)
        - Cross-cutting themes across hypotheses
        - Innovation highlights (most novel findings)
        - Risk assessment (potential issues identified)
        - Agent-specific feedback (what's working, what needs improvement)
        - Recommended next steps
    "#
}
```

### Benefits

1. **70-90% Token Reduction:** Query only needed data instead of bulk loading
2. **Accurate Statistics:** Database aggregations vs manual LLM calculations
3. **Historical Context:** Compare current iteration against past performance
4. **Scalability:** Works with 10 hypotheses or 10,000 hypotheses
5. **Agent Feedback:** Data-driven assessment of agent performance

### Example Tool Usage

```python
# Instead of this (current):
all_hypotheses = await context_memory.get_all_hypotheses(research_id)  # 50K tokens
top_10 = sorted(all_hypotheses, key=lambda h: h.elo_rating, reverse=True)[:10]

# LLM does this (tool-enhanced):
# LLM calls: query_hypotheses_by_criteria(research_id, min_elo=1400, limit=10)
# Returns: 10 hypotheses (2K tokens)
# Token savings: 96%
```

### Migration Strategy

1. **Phase 1:** Add database aggregation functions in ContextMemory
2. **Phase 2:** Create tool definitions and handlers
3. **Phase 3:** Create `SynthesizeFindingsWithTools` alongside existing
4. **Phase 4:** Test on iteration with 50+ hypotheses
5. **Phase 5:** Migrate if token usage <20K (currently ~120K)
```

---

### 1.5 Phase 12: Evolution Agent (`specs/010-evolution-agent.md`)

**Status:** ⚠️ Needs enhancement section added

**Updates Needed:**

Add new section (after Implementation Details):

```markdown
## Tool Calling Enhancement (Post-Implementation)

**Status:** Enhancement to existing implementation
**Priority:** Medium-High
**Benefit:** Data-driven evolution decisions

### Problem with Current BAML-Only Approach

```python
# Current: Manually select evolution candidates
top_hypotheses = await context_memory.get_top_hypotheses(research_id, limit=20)
review_feedback = await context_memory.get_reviews_for_hypothesis(hyp_id)

result = await b.EvolveHypothesis(
    hypothesis=full_hypothesis_object,
    feedback=feedback_string,  # Manually formatted
    evolution_strategy="refine"
)
```

**Issues:**
1. **No Elo Context:** Can't query "top 10 hypotheses with Elo > 1400"
2. **Manual Feedback Selection:** Python code picks which reviews to use
3. **No Lineage Tracking:** Risk of evolving hypothesis toward its ancestor
4. **No Complementary Pairing:** Can't find best hypotheses to combine

### Tool-Enhanced Approach

#### Tool Definitions

**1. `fetch_top_hypotheses_by_elo`**
```python
tool fetch_top_hypotheses_by_elo(
    research_id: string,
    min_elo: float,
    limit: int = 20
) -> Hypothesis[] {
    description: "Get top-performing hypotheses for evolution candidates"
}
```

**2. `get_review_feedback`**
```python
tool get_review_feedback(
    hypothesis_id: string,
    score_threshold: float = 0.7  # Only get reviews with score > threshold
) -> ReviewFeedback[] {
    description: "Get specific improvement suggestions from reviews"
}
```

**3. `check_evolution_lineage`**
```python
tool check_evolution_lineage(
    hypothesis_id: string,
    potential_parent_id: string
) -> bool {
    description: "Check if potential_parent is already an ancestor (prevent circular evolution)"
}
```

**4. `find_complementary_hypotheses`**
```python
tool find_complementary_hypotheses(
    hypothesis_id: string,
    similarity_threshold: float = 0.7,  # Proximity score
    limit: int = 5
) -> Hypothesis[] {
    description: "Find hypotheses with complementary approaches (for crossover)"
}
```

#### Updated BAML Functions

```baml
function EvolveHypothesisWithTools(
    hypothesis_id: string,
    research_id: string,
    evolution_strategy: string
) -> Hypothesis {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert hypothesis evolution specialist with data access.

        {{ _.role("user") }}
        Evolve hypothesis {{ hypothesis_id }} using strategy: {{ evolution_strategy }}

        PROCESS:
        1. Use get_hypothesis_details to fetch the hypothesis
        2. Use get_review_feedback to get improvement suggestions (score > 0.7)
        3. If strategy is "combine":
           - Use find_complementary_hypotheses to find pairing candidates
           - Use check_evolution_lineage to avoid circular evolution
        4. Apply evolution strategy with review guidance
        5. Return evolved hypothesis

        Evolution Strategies:
        - refine: Address specific critiques from reviews
        - combine: Merge with complementary hypothesis
        - paradigm_shift: Radical reconceptualization
        - simplify: Reduce complexity while keeping core insight
    "#
}
```

### Benefits

1. **Data-Driven Selection:** Always evolve from highest-Elo candidates
2. **Evidence-Based Evolution:** Use actual review feedback, not guesses
3. **Lineage Safety:** Prevent circular evolution loops
4. **Smart Crossover:** Find truly complementary hypotheses for combination

### Example Tool Usage

```python
# Before (manual):
all_hypotheses = await context_memory.get_all_hypotheses(research_id)
top_20 = sorted(all_hypotheses, key=lambda h: h.elo_rating, reverse=True)[:20]
candidate = random.choice(top_20)  # Random selection

# After (tool-enhanced):
# LLM calls: fetch_top_hypotheses_by_elo(research_id, min_elo=1400, limit=10)
# LLM intelligently selects based on review feedback and evolution potential
```

### Migration Strategy

1. **Phase 1:** Add lineage tracking to Hypothesis model
2. **Phase 2:** Implement proximity-based complementary search
3. **Phase 3:** Create tool definitions and handlers
4. **Phase 4:** Create `EvolveHypothesisWithTools` function
5. **Phase 5:** A/B test: 50 evolutions with tools vs 50 without
6. **Phase 6:** Measure: Evolved hypothesis Elo improvement
```

---

## 2. Implementation Plan Updates

**File:** `IMPLEMENTATION_PLAN.md`

### Changes Required

#### 2.1 Add New Phase: 7.5 - Tool Calling Infrastructure

Insert between Phase 7 (BAML Infrastructure) and Phase 8 (Supervisor Agent):

```markdown
### Phase 7.5: Tool Calling Infrastructure (NEW)

**Priority:** Very High
**Dependencies:** Phase 7 (BAML Infrastructure), Argo Gateway access
**Estimated Time:** 1-2 weeks

#### Objective
Implement Argo native tool/function calling infrastructure to enable LLM-driven system actions and data retrieval.

#### Tasks
- [ ] Create tool registry system (`src/llm/tool_registry.py`)
- [ ] Implement tool executor with error handling
- [ ] Define core tools schema (OpenAI function calling format)
- [ ] Integrate tools with ArgoLLMProvider
- [ ] Add tool call logging and monitoring
- [ ] Write unit tests for tool execution
- [ ] Write integration tests for tool + BAML hybrid calls
- [ ] Document tool creation guidelines

#### Deliverables
1. Tool registry and executor classes
2. Tool handler base class and utilities
3. Integration with Argo Gateway tool calling API
4. Comprehensive test coverage
5. Tool development documentation

#### Acceptance Criteria
- [ ] Tools can be registered dynamically
- [ ] BAML functions can invoke tools via Argo
- [ ] Tool calls are logged with full context
- [ ] Error handling provides clear LLM-readable messages
- [ ] 100% passing tests for tool infrastructure
```

#### 2.2 Update Phase 19: Scientific Literature Search

Current:
```markdown
### Phase 19: Scientific Literature Search Integration
**Priority:** High
**Dependencies:** Phase 9 (Generation Agent), Phase 7 (BAML Infrastructure)
```

Update to:
```markdown
### Phase 19: Scientific Literature Search Integration
**Priority:** Very High
**Dependencies:** Phase 9 (Generation Agent), Phase 7.5 (Tool Calling Infrastructure)
**Tool Calling:** YES - Primary use case

#### Tool Integration Tasks
- [ ] Define literature search tools (search_semantic_scholar, get_paper_details, verify_citation)
- [ ] Implement tool handlers for Semantic Scholar API
- [ ] Create `GenerateHypothesisFromLiteratureWithTools` BAML function
- [ ] Add citation validation via tool calling
- [ ] Test iterative query refinement behavior
```

#### 2.3 Update Phase 21: Conversational AI Architecture

Current:
```markdown
### Phase 21: Conversational AI Architecture
**Priority:** High
**Dependencies:** Phase 17 (Natural Language Interface)
```

Update to:
```markdown
### Phase 21: Conversational AI Architecture
**Priority:** Very High (KILLER FEATURE)
**Dependencies:** Phase 17 (NLI), Phase 7.5 (Tool Calling Infrastructure)
**Tool Calling:** YES - System action tools

#### Tool Integration Tasks
- [ ] Define system action tools (start_research, generate_hypotheses, review_hypothesis, etc.)
- [ ] Implement tool handlers that delegate to existing agents
- [ ] Create `HandleUserMessageWithTools` BAML function
- [ ] Add multi-turn conversation with tool chaining
- [ ] Test natural language workflows end-to-end
```

#### 2.4 Update Phase 11: Ranking Agent (Enhancement)

Add subsection under existing Phase 11:

```markdown
#### Enhancement: Tool Calling Integration (Post-Initial Implementation)
**Priority:** High
**Estimated Time:** 3-5 days

Tasks:
- [ ] Define ranking tools (get_hypothesis_details, update_elo_ratings, get_tournament_context)
- [ ] Implement tool handlers for hypothesis data retrieval
- [ ] Create `CompareHypothesesWithTools` BAML function
- [ ] A/B test tool-enhanced vs BAML-only approach
- [ ] Measure token usage reduction (target: 40-60%)
- [ ] Migrate if metrics improve, keep BAML-only as fallback
```

#### 2.5 Update Phase 14: Meta-Review Agent (Enhancement)

Add subsection under existing Phase 14:

```markdown
#### Enhancement: Tool Calling Integration (Post-Initial Implementation)
**Priority:** High
**Estimated Time:** 3-5 days

Tasks:
- [ ] Define meta-review tools (query_hypotheses_by_criteria, aggregate_review_statistics, etc.)
- [ ] Implement database aggregation functions in ContextMemory
- [ ] Create `SynthesizeFindingsWithTools` BAML function
- [ ] Test on large datasets (50+ hypotheses)
- [ ] Measure token usage reduction (target: 70-90%)
- [ ] Ensure quality maintained with reduced context
```

#### 2.6 Update Phase 12: Evolution Agent (Enhancement)

Add subsection under existing Phase 12:

```markdown
#### Enhancement: Tool Calling Integration (Post-Initial Implementation)
**Priority:** Medium-High
**Estimated Time:** 2-3 days

Tasks:
- [ ] Add lineage tracking to Hypothesis model
- [ ] Define evolution tools (fetch_top_hypotheses_by_elo, find_complementary_hypotheses, etc.)
- [ ] Create `EvolveHypothesisWithTools` BAML function
- [ ] Test evolution quality with data-driven selection
- [ ] Measure evolved hypothesis Elo improvement
```

---

## 3. Test Expectations Updates

**File:** `tests/integration/test_expectations.json`

### Changes Required

#### 3.1 Add Phase 7.5 Test Expectations

Insert after `phase_7`:

```json
"phase_7_5": {
  "name": "Tool Calling Infrastructure",
  "must_pass": [
    "test_tool_registry_registration",
    "test_tool_executor_basic",
    "test_tool_error_handling",
    "test_baml_with_tools_integration",
    "test_tool_call_logging"
  ],
  "may_fail": [],
  "real_llm_tests": [
    "test_literature_search_with_real_tools",
    "test_conversation_with_real_system_actions"
  ],
  "must_use_baml": []
}
```

#### 3.2 Update Phase 19 Test Expectations

Add to existing `phase_19`:

```json
"phase_19": {
  "name": "Scientific Literature Search Integration",
  "must_pass": [
    "test_semantic_scholar_search",
    "test_search_with_filters",
    "test_generation_with_literature_search",
    "test_hypothesis_has_citations",
    "test_tool_search_semantic_scholar",  // NEW
    "test_tool_verify_citation",  // NEW
    "test_citation_validation"  // NEW
  ],
  "may_fail": ["test_paperqa_deep_verification"],
  "real_llm_tests": [
    "test_literature_search_real_api",
    "test_hypothesis_generation_with_real_literature",
    "test_iterative_query_refinement_real"  // NEW
  ],
  "must_use_baml": [
    "GenerateHypothesisFromLiteratureWithTools"  // UPDATED
  ]
}
```

#### 3.3 Update Phase 21 Test Expectations

Add to existing `phase_21`:

```json
"phase_21": {
  "name": "Conversational AI Architecture",
  "must_pass": [
    "test_chat_session_initialization",
    "test_send_message_and_route",
    "test_conversation_persistence",
    "test_intent_classification",
    "test_tool_start_research",  // NEW
    "test_tool_generate_hypotheses",  // NEW
    "test_tool_review_hypothesis",  // NEW
    "test_multi_tool_workflow"  // NEW
  ],
  "may_fail": ["test_multi_turn_clarification"],
  "real_llm_tests": [
    "test_full_conversation_flow",
    "test_intent_accuracy",
    "test_natural_language_workflow_real"  // NEW
  ],
  "must_use_baml": [
    "HandleUserMessageWithTools"  // UPDATED
  ]
}
```

#### 3.4 Update Phase 11 Test Expectations

Add to existing `phase_11`:

```json
"phase_11": {
  "name": "Ranking Agent - Tournament System",
  "must_pass": [
    // ... existing tests ...
    "test_compare_with_tools",  // NEW
    "test_tool_get_hypothesis_details",  // NEW
    "test_tool_update_elo_ratings"  // NEW
  ],
  "may_fail": [],
  "real_llm_tests": [
    // ... existing tests ...
    "test_tournament_with_tools_real"  // NEW
  ],
  "must_use_baml": [
    "CompareHypothesesWithTools"  // ADD to existing list
  ]
}
```

#### 3.5 Update Phase 14 Test Expectations

Add to existing `phase_14`:

```json
"phase_14": {
  "name": "Meta-Review Agent - Pattern Synthesis",
  "must_pass": [
    // ... existing tests ...
    "test_synthesize_with_tools",  // NEW
    "test_tool_query_hypotheses",  // NEW
    "test_tool_aggregate_statistics"  // NEW
  ],
  "may_fail": [],
  "real_llm_tests": [
    // ... existing tests ...
    "test_large_dataset_synthesis_real"  // NEW
  ],
  "must_use_baml": [
    "SynthesizeFindingsWithTools"  // ADD to existing list
  ]
}
```

---

## 4. Additional Documentation Updates

### 4.1 Create New Document: Tool Development Guide

**File:** `docs/tool-development-guide.md`

Content:
```markdown
# Tool Development Guide

## Overview
Guide for creating new tools for Argo native function calling.

## Tool Definition Template
## Tool Handler Implementation
## BAML Integration Patterns
## Testing Tools
## Common Patterns and Anti-Patterns
## Troubleshooting
```

### 4.2 Update Argo Gateway Documentation

**File:** `docs/argo-tool-calling-integration-plan.md`

Already exists! ✅ Just needs to reference the spec updates.

### 4.3 Update CLAUDE.md (Project Instructions)

**File:** `CLAUDE.md`

Add new section after BAML Prompt Requirements:

```markdown
## Tool Calling Best Practices

### When to Use Tool Calling vs BAML

**Use Tool Calling For:**
- External API interactions (Semantic Scholar, paper downloads)
- Database queries with complex filters
- System actions (start research, create hypothesis)
- Validation and verification (citation checking)
- Statistical aggregations

**Use BAML For:**
- Content generation (hypotheses, reviews)
- Complex reasoning and analysis
- Structured output generation
- Creative tasks

**Use BOTH (Hybrid Approach):**
- Tool calling for data retrieval
- BAML for reasoning about that data
- Example: Literature search (tools fetch papers, BAML analyzes them)

### Tool Definition Standards

1. Every tool MUST have clear `description` field
2. Parameters MUST use type hints (string, int, float, bool, arrays)
3. Optional parameters MUST have default values
4. Return types MUST be structured (use dataclasses/Pydantic)
5. Tools MUST handle errors gracefully and return LLM-readable error messages

### Implementation Checklist

For each new tool:
- [ ] Define tool schema in OpenAI function calling format
- [ ] Implement tool handler with error handling
- [ ] Register tool in tool registry
- [ ] Write unit tests for tool handler
- [ ] Write integration test with BAML function
- [ ] Document tool in tool development guide
- [ ] Add real LLM test if tool accesses external APIs
```

---

## 5. Migration Timeline

### Week 1-2: Infrastructure (Phase 7.5)
- Implement tool registry and executor
- Add Argo tool calling integration
- Create base tool handler classes
- Write infrastructure tests

### Week 3-4: Literature Search (Phase 19)
- Define literature search tools
- Implement Semantic Scholar tool handlers
- Create tool-enhanced BAML functions
- Test citation validation

### Week 5-6: Conversational AI (Phase 21)
- Define system action tools
- Implement tool handlers (delegate to agents)
- Create conversation + tools BAML function
- Test natural language workflows

### Week 7: Ranking Enhancement (Phase 11)
- Define ranking tools
- Create tool-enhanced comparison function
- A/B test vs BAML-only
- Measure token savings

### Week 8: Meta-Review Enhancement (Phase 14)
- Implement database aggregation functions
- Define meta-review tools
- Test on large datasets
- Measure scalability improvements

### Week 9: Evolution Enhancement (Phase 12)
- Add lineage tracking
- Define evolution tools
- Test data-driven evolution
- Measure Elo improvement

### Week 10: Testing & Polish
- Real LLM tests for all tool integrations
- Performance benchmarking
- Documentation completion
- User experience testing

---

## 6. Success Metrics

### Phase 7.5: Infrastructure
- ✅ All tools execute without errors
- ✅ Tool calls logged with full context
- ✅ Error messages are LLM-readable

### Phase 19: Literature Search
- ✅ 100% hypotheses have valid citations
- ✅ Zero hallucinated citations
- ✅ 30-40% token reduction vs BAML-only

### Phase 21: Conversational AI
- ✅ Users can start research conversationally (no commands)
- ✅ 90%+ natural language workflows complete successfully
- ✅ Tool chaining works (start → generate → review → rank)

### Phase 11: Ranking Enhancement
- ✅ 40-60% token reduction per comparison
- ✅ Tournament quality maintained or improved
- ✅ LLM references tournament history in decisions

### Phase 14: Meta-Review Enhancement
- ✅ 70-90% token reduction for synthesis
- ✅ Accurate statistics (database vs LLM calculations)
- ✅ Scales to 100+ hypotheses without context overflow

### Phase 12: Evolution Enhancement
- ✅ Evolved hypotheses show higher Elo improvement
- ✅ No circular evolution loops detected
- ✅ Crossover pairs are truly complementary (proximity score > 0.7)

---

## 7. Open Questions

1. **Tool Call Caching:** Should we cache tool results within a conversation turn?
2. **Tool Permissions:** Do we need permission levels for different tools?
3. **Tool Versioning:** How to handle breaking changes in tool schemas?
4. **Tool Composition:** Should tools be able to call other tools?
5. **Tool Monitoring:** What metrics should we track per tool?
6. **Fallback Strategy:** When tool calling fails, fall back to BAML-only or error?
7. **Rate Limiting:** How to handle rate limits for external API tools?

---

## 8. References

- Argo API Documentation: `specs-source/references/Argo API Documentation_10-21-2025.md`
- Argo Tool Calling Templates: `specs-source/references/Argo_Gateway_API_Tool_Calling_Templates.json`
- Argo Proxy Examples: `specs-source/references/argoproxy-function_call_*.py`
- Tool Calling Analysis: `docs/argo-tool-calling-integration-plan.md`
- OpenAI Function Calling Docs: https://platform.openai.com/docs/guides/function-calling
