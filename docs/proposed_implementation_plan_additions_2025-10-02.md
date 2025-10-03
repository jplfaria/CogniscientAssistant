# Proposed IMPLEMENTATION_PLAN.md Additions
**Date:** October 2, 2025
**Purpose:** Add missing real LLM tests to IMPLEMENTATION_PLAN.md based on Phase 2 comprehensive review

---

## Instructions for User

These sections should be added to IMPLEMENTATION_PLAN.md at the appropriate phase locations. Each section represents missing real LLM tests that need to be implemented.

---

## Phase 7: BAML Infrastructure Setup

### Real LLM Tests (ADD TO EXISTING SECTION)

**Current state:** 2 tests exist
**Proposed state:** 7 tests total (add 5 new tests)

```markdown
### Real LLM Tests
- [x] Create tests/integration/test_phase7_baml_real.py
- [x] Implement test_baml_with_real_models with @pytest.mark.real_llm
- [x] Implement test_o3_reasoning_in_baml with @pytest.mark.real_llm
- [ ] Implement test_baml_role_formatting_all_models with @pytest.mark.real_llm
  - Purpose: Validate system+user role structure works with Claude, Gemini, O3
  - Critical: Claude/Gemini require user messages (spec 023-llm-abstraction.md:262-277)
  - Test: Call GenerateHypothesis with each model, verify no role-related API errors
- [ ] Implement test_baml_structured_output_parsing with @pytest.mark.real_llm
  - Purpose: Validate BAML types correctly map to Python types
  - Critical: Core BAML value proposition is structured output
  - Test: Verify Hypothesis fields are correctly typed (enum, datetime, nested ExperimentalProtocol)
- [ ] Implement test_baml_function_chaining with @pytest.mark.real_llm
  - Purpose: Validate output of one BAML function can be input to another
  - Important: Agent workflows depend on chaining (generate → review → compare)
  - Test: Generate hypothesis → Create review → Compare two hypotheses in sequence
- [ ] Implement test_baml_error_recovery_with_real_llm with @pytest.mark.real_llm
  - Purpose: Validate retry mechanism, exponential backoff, fallback selection
  - Important: Production reliability (spec 030-baml-enhancements.md:23-45)
  - Test: Simulate timeout/rate limit, verify retry and fallback work
- [ ] Implement test_model_specific_parameters with @pytest.mark.real_llm
  - Purpose: Validate O3 uses max_completion_tokens, Claude uses max_tokens
  - Nice-to-have: Model-specific parameter handling (spec 024-argo-gateway-integration.md:141-149)
  - Test: Call BAML function with o3, Claude, Gemini and verify parameter handling
- [ ] Verify behavioral expectations with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** 4-6 hours to implement 5 missing tests
**Priority:** HIGH - Phase 7 enhancements not fully validated

---

## Phase 9: Supervisor Agent

### Real LLM Tests (MODIFY EXISTING SECTION)

**Current state:** 2 tests exist, both currently failing due to QueueConfig schema
**Proposed changes:** Fix QueueConfig usage, optionally add 2 nice-to-have tests

```markdown
### Real LLM Tests
- [x] Create tests/integration/test_phase9_supervisor_real.py
- [x] Implement test_task_decomposition_quality with @pytest.mark.real_llm
  - IMMEDIATE FIX NEEDED: Update QueueConfig(capacity=100) → QueueConfig(max_queue_size=100)
- [x] Implement test_o3_reasoning_visibility with @pytest.mark.real_llm
  - IMMEDIATE FIX NEEDED: Update QueueConfig(capacity=100) → QueueConfig(max_queue_size=100)
- [ ] [OPTIONAL] Implement test_agent_weight_adaptation_real with @pytest.mark.real_llm
  - Purpose: Verify Supervisor adapts agent weights based on performance
  - Nice-to-have: Adaptive strategy (spec 005-supervisor-agent.md:197-210)
  - Test: Run multiple cycles, verify weights change based on success patterns
- [ ] [OPTIONAL] Implement test_termination_detection_reasoning with @pytest.mark.real_llm
  - Purpose: Verify Supervisor recognizes when research goals are achieved
  - Nice-to-have: Termination detection (spec 005-supervisor-agent.md:211-219)
  - Test: Provide converged research state, verify Supervisor detects completion
- [ ] Verify behavioral expectations with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** 15 minutes to fix QueueConfig, 2-3 hours for optional tests
**Priority:** CRITICAL (fix QueueConfig), LOW (optional tests)

---

## Phase 10: Generation Agent

### Real LLM Tests (MODIFY EXISTING SECTION)

**Current state:** 3 tests exist, all failing due to schema validation
**Proposed changes:** Tests will pass after prompt enhancements, optionally add 3 nice-to-have tests

```markdown
### Real LLM Tests
- [x] Create tests/integration/test_phase10_generation_real.py
- [x] Implement test_hypothesis_creativity with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements (ensure complete fields)
- [x] Implement test_hypothesis_scientific_validity with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements
- [x] Implement test_generation_adaptation_to_constraints with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements
- [ ] [OPTIONAL] Implement test_debate_synthesis_quality with @pytest.mark.real_llm
  - Purpose: Verify debate method synthesizes opposing viewpoints coherently
  - Must-have: Multi-turn debates (spec 008-generation-agent.md:37-42)
  - Test: Generate via debate method, verify synthesis of multiple perspectives
- [ ] [OPTIONAL] Implement test_literature_gap_identification with @pytest.mark.real_llm
  - Purpose: Verify agent identifies knowledge gaps from literature context
  - Must-have: Gap identification (spec 008-generation-agent.md:33)
  - Test: Provide literature summaries, verify hypothesis targets identified gaps
- [ ] [OPTIONAL] Implement test_iterative_assumptions_decomposition with @pytest.mark.real_llm
  - Purpose: Decomposes complex hypotheses into testable sub-assumptions
  - Nice-to-have: Assumptions strategy (spec 008-generation-agent.md:44-49)
  - Test: Generate via assumptions method, verify logical assumption hierarchy
- [ ] Verify behavioral expectations with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** 3 hours for prompt enhancements (fixes existing tests), 3-4 hours for optional tests
**Priority:** HIGH (prompt enhancements), MEDIUM (optional tests)

---

## Phase 11: Reflection Agent

### Real LLM Tests (MODIFY EXISTING SECTION)

**Current state:** 3 tests exist, all failing due to schema validation
**Proposed changes:** Tests will pass after prompt enhancements, optionally add 3 nice-to-have tests

```markdown
### Real LLM Tests
- [x] Create tests/integration/test_phase11_reflection_real.py
- [x] Implement test_critique_quality with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements
- [x] Implement test_review_thoroughness with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements
- [x] Implement test_review_scientific_reasoning with @pytest.mark.real_llm
  - SCHEMA FIX NEEDED: Tests will pass after BAML prompt enhancements
- [ ] [OPTIONAL] Implement test_tournament_review_adaptation with @pytest.mark.real_llm
  - Purpose: Tournament review adapts based on patterns from prior reviews
  - Must-have: Meta-cognitive learning (spec 011-reflection-agent.md:56-59)
  - Test: Provide review history, verify tournament review identifies patterns
- [ ] [OPTIONAL] Implement test_observation_explanatory_power_depth with @pytest.mark.real_llm
  - Purpose: Observation review assesses explanatory power for long-tail phenomena
  - Nice-to-have: Observation review depth (spec 011-reflection-agent.md:46-48)
  - Test: Provide unexplained observations, verify assessment of hypothesis explanatory power
- [ ] [OPTIONAL] Implement test_deep_verification_criticality_assessment with @pytest.mark.real_llm
  - Purpose: Distinguishes fundamental vs peripheral assumption errors
  - Nice-to-have: Criticality assessment (spec 011-reflection-agent.md:40)
  - Test: Provide hypothesis with multiple flaws, verify criticality ranking
- [ ] Verify behavioral expectations with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** Benefits from prompt enhancements (no additional effort), 3-4 hours for optional tests
**Priority:** MEDIUM (optional tests add depth)

---

## Phase 12: Ranking Agent

### Real LLM Tests (MODIFY EXISTING SECTION)

**Current state:** 3 tests exist, all failing due to type coercion
**Proposed changes:** Tests will pass after RankingAgent conversion fix, optionally add 3 nice-to-have tests

```markdown
### Real LLM Tests
- [x] Create tests/integration/test_phase12_ranking_real.py
- [x] Implement test_comparison_reasoning with @pytest.mark.real_llm
  - IMMEDIATE FIX NEEDED: Add _convert_to_baml_hypothesis() in RankingAgent
- [x] Implement test_ranking_consistency with @pytest.mark.real_llm
  - IMMEDIATE FIX NEEDED: Add _convert_to_baml_hypothesis() in RankingAgent
- [x] Implement test_multi_turn_debate_quality with @pytest.mark.real_llm
  - IMMEDIATE FIX NEEDED: Add _convert_to_baml_hypothesis() in RankingAgent
- [ ] [OPTIONAL] Implement test_bias_mitigation_effectiveness with @pytest.mark.real_llm
  - Purpose: Verify ordering bias is mitigated through structured debate format
  - Must-have: Position bias mitigation (spec 009-ranking-agent.md:203-213)
  - Test: Swap hypothesis order in comparisons, verify ranking stability
- [ ] [OPTIONAL] Implement test_proximity_aware_match_priority with @pytest.mark.real_llm
  - Purpose: Ranking prioritizes matches between similar hypotheses
  - Nice-to-have: Proximity integration (spec 009-ranking-agent.md:20)
  - Test: Verify similar hypotheses are matched earlier in tournament
- [ ] [OPTIONAL] Implement test_tournament_convergence_detection with @pytest.mark.real_llm
  - Purpose: Detect when Elo ratings stabilize indicating convergence
  - Nice-to-have: Convergence criteria (spec 009-ranking-agent.md:238-255)
  - Test: Run tournament to convergence, verify detection triggers appropriately
- [ ] Verify behavioral expectations with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** 1 hour for conversion fix, 3-4 hours for optional tests
**Priority:** CRITICAL (conversion fix), MEDIUM (optional tests)

---

## Phase 13: Evolution Agent

### Real LLM Tests (ADD NEW SECTION - CRITICAL)

**Current state:** ZERO tests exist
**Proposed state:** 4 MUST-HAVE tests + 1 nice-to-have

```markdown
### Real LLM Tests
- [ ] Create tests/integration/test_phase13_evolution_real.py
- [ ] Implement test_enhancement_literature_integration with @pytest.mark.real_llm
  - Purpose: Enhancement strategy identifies specific weaknesses and addresses with literature
  - CRITICAL: Weakness identification requires critical analysis (spec 010-evolution-agent.md:94-100)
  - Cannot be mocked: Targeted improvement requires understanding flaw nature
  - Test: Provide flawed hypothesis, verify enhancement addresses actual weakness with literature support
  - Estimated tokens: ~150 per test
- [ ] Implement test_combination_coherence with @pytest.mark.real_llm
  - Purpose: Combination creates coherent merged hypothesis, not simple concatenation
  - CRITICAL: Synthesis requires understanding complementarity (spec 010-evolution-agent.md:102-107)
  - Cannot be mocked: Coherent synthesis cannot be achieved through templates
  - Test: Combine 2-3 hypotheses, verify result is conceptually unified (not just concatenated)
  - Estimated tokens: ~180 per test
- [ ] Implement test_simplification_core_preservation with @pytest.mark.real_llm
  - Purpose: Simplification maintains core insight while reducing complexity by ≥30%
  - CRITICAL: Essence extraction requires understanding causal structure (spec 010-evolution-agent.md:109-113)
  - Cannot be mocked: Identifying what's essential vs peripheral requires reasoning
  - Test: Simplify complex hypothesis, verify complexity reduction + insight preservation
  - Estimated tokens: ~150 per test
- [ ] Implement test_out_of_box_analogical_reasoning with @pytest.mark.real_llm
  - Purpose: Out-of-box strategy applies cross-domain analogies
  - CRITICAL: Analogical transfer is hallmark of creative reasoning (spec 010-evolution-agent.md:115-120)
  - Cannot be mocked: Novel analogies cannot be pre-specified
  - Test: Given hypothesis in one domain, verify evolution draws from different domain
  - Estimated tokens: ~200 per test
- [ ] [OPTIONAL] Implement test_evolution_tournament_performance with @pytest.mark.real_llm
  - Purpose: Evolved hypotheses compete successfully in tournaments
  - Nice-to-have: Validates genuine quality improvement (spec 010-evolution-agent.md:217-219)
  - Test: Evolve low-Elo hypothesis, compare original vs evolved in tournament, verify improvement
  - Estimated tokens: ~250 per test (includes tournament)
- [ ] Verify creative evolution behaviors with actual models
- [ ] Keep token usage minimal (<200 per test)
```

**Effort Estimate:** 6-8 hours to implement 4 critical tests + 1 optional
**Priority:** 🚨 CRITICAL - Most creative agent with ZERO validation

---

## Phase 14: Proximity Agent

### Real LLM Tests (ADD NEW SECTION - OPTIONAL)

**Current state:** ZERO tests exist
**Proposed state:** 0 required tests (consider embedding-based approach), 3 nice-to-have if using LLM

```markdown
### Real LLM Tests (ONLY IF USING LLM FOR SIMILARITY)

**ARCHITECTURE DECISION NEEDED:** Should Proximity Agent use:
- Option A: Embedding-based similarity (sentence-transformers, vector similarity) - RECOMMENDED
- Option B: LLM-based similarity (BAML functions for semantic understanding)

If Option A (embeddings): NO real LLM tests needed - this is computational, not creative.
If Option B (LLM): Implement the following optional tests:

- [ ] [IF USING LLM] Create tests/integration/test_phase14_proximity_real.py
- [ ] [OPTIONAL] Implement test_semantic_similarity_quality with @pytest.mark.real_llm
  - Purpose: Similarity scores reflect actual conceptual relationships
  - Nice-to-have: Semantic understanding (spec 013-proximity-agent.md:13-16)
  - Test: Compare same concept/different wording vs different concepts, verify similarity scores
  - NOTE: Could use embeddings instead for efficiency
  - Estimated tokens: ~100 per test
- [ ] [OPTIONAL] Implement test_cluster_theme_identification with @pytest.mark.real_llm
  - Purpose: Agent identifies coherent themes for each cluster
  - Nice-to-have: Theme naming (spec 013-proximity-agent.md:87, 131)
  - Test: Cluster hypotheses, verify theme names are accurate and meaningful
  - Estimated tokens: ~150 per test
- [ ] [OPTIONAL] Implement test_outlier_detection_reasoning with @pytest.mark.real_llm
  - Purpose: Identifies hypotheses exploring truly unique directions
  - Nice-to-have: Novelty detection (spec 013-proximity-agent.md:27)
  - Test: Mix conventional and unconventional hypotheses, verify outliers are genuinely different
  - Estimated tokens: ~120 per test

**RECOMMENDATION:** Implement Proximity Agent with embedding-based similarity (Option A) for computational efficiency. Semantic understanding can be achieved with pre-trained models like sentence-transformers without LLM calls. Save LLM capacity for creative tasks (Generation, Evolution, Meta-Review).
```

**Effort Estimate:** 0 hours (if using embeddings), 3-4 hours (if using LLM)
**Priority:** LOW - Architecture decision needed first

---

## Phase 15: Meta-Review Agent

### Real LLM Tests (ADD NEW SECTION - CRITICAL)

**Current state:** ZERO tests exist
**Proposed state:** 3 MUST-HAVE tests + 3 nice-to-have

```markdown
### Real LLM Tests
- [ ] Create tests/integration/test_phase15_metareview_real.py
- [ ] Implement test_pattern_synthesis_quality with @pytest.mark.real_llm
  - Purpose: Identifies recurring themes across diverse reviews
  - CRITICAL: Pattern recognition across unstructured text (spec 012-meta-review-agent.md:167-169)
  - Cannot be mocked: Pattern synthesis from actual review text requires understanding
  - Test: Provide 10+ reviews with intentional recurring issues, verify patterns detected
  - Requirement: MUST identify patterns in >20% of reviews
  - Estimated tokens: ~200 per test (includes 10+ reviews)
- [ ] Implement test_agent_specific_feedback_quality with @pytest.mark.real_llm
  - Purpose: Feedback is tailored to each agent's specific capabilities
  - CRITICAL: Actionable recommendations for self-improvement (spec 012-meta-review-agent.md:172-175)
  - Cannot be mocked: Agent-specific recommendations require understanding agent behaviors
  - Test: Generate feedback for Generation vs Reflection agents, verify recommendations are appropriate to each
  - Estimated tokens: ~180 per test
- [ ] Implement test_research_overview_coherence with @pytest.mark.real_llm
  - Purpose: Synthesizes top hypotheses into coherent research directions
  - CRITICAL: High-level scientific synthesis (spec 012-meta-review-agent.md:31-35)
  - Cannot be mocked: Coherent scientific narrative cannot be assembled from templates
  - Test: Provide diverse top hypotheses, verify overview organizes them logically with themes
  - Estimated tokens: ~150 per test
- [ ] [OPTIONAL] Implement test_nih_specific_aims_format with @pytest.mark.real_llm
  - Purpose: Formats research overview according to NIH Specific Aims template
  - Nice-to-have: Grant writing conventions (spec 012-meta-review-agent.md:279-306)
  - Test: Request NIH format, verify structure matches template (Aims, rationale, expected outcomes)
  - Estimated tokens: ~200 per test
- [ ] [OPTIONAL] Implement test_research_contact_identification with @pytest.mark.real_llm
  - Purpose: Identifies domain experts relevant to hypotheses with reasoning
  - Nice-to-have: Expert-hypothesis matching (spec 012-meta-review-agent.md:38-43, 188-192)
  - Test: Provide hypotheses with literature citations, verify suggested experts are relevant
  - Estimated tokens: ~120 per test
- [ ] [OPTIONAL] Implement test_feedback_actionability with @pytest.mark.real_llm
  - Purpose: Feedback leads to actual improvements in subsequent iterations
  - Nice-to-have: Iterative improvement validation (spec 012-meta-review-agent.md:173-174)
  - Test: Iterate Generation Agent twice, verify second iteration incorporates feedback
  - Estimated tokens: ~300 per test (includes two generation cycles)
- [ ] Verify self-improvement behaviors with actual models
- [ ] Keep token usage minimal (<200 per test, except feedback_actionability at ~300)
```

**Effort Estimate:** 4-6 hours to implement 3 critical tests, 3-4 hours for optional tests
**Priority:** 🚨 CRITICAL - Key to system self-improvement with ZERO validation

---

## Summary of Proposed Additions

### IMMEDIATE (Fix before next loop iteration)
- Phase 9: Fix QueueConfig usage (15 min)
- Phase 12: Add RankingAgent conversion (1 hour)
- Phase 7: Update test_expectations.json (15 min)

### SHORT-TERM (Next 1-2 iterations)
- Phase 7: Implement 5 missing tests (4-6 hours)
- All Phases: BAML prompt enhancements (3 hours)
- Utility: Centralized conversion utilities (2 hours)

### MEDIUM-TERM (Add to future iterations)
- Phase 13: Implement 4 MUST-HAVE evolution tests (6-8 hours) 🚨 CRITICAL
- Phase 15: Implement 3 MUST-HAVE meta-review tests (4-6 hours) 🚨 CRITICAL
- Phase 14: Architecture decision + optional tests if needed (0-4 hours)

### TOTAL EFFORT ESTIMATE
- Immediate: 1.5 hours
- Short-term: 9-11 hours
- Medium-term: 10-18 hours
- **Grand Total: 20-30 hours** for complete real LLM test coverage

### EXPECTED OUTCOMES
- **Current:** 6/18 tests passing (33%)
- **After Immediate:** 11/18 tests passing (61%)
- **After Short-term:** 15/18 tests passing (83%)
- **After Medium-term:** 25-30/30+ tests passing (80-90%)
