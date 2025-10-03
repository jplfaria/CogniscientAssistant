# Real LLM Test Issues Discovered - Phase A Validation
**Date:** October 2, 2025
**Context:** Running real LLM tests to validate Phase A fixes

## Issues to Address in Later Phases

### 🔴 Issue 1: Phase 9 Real LLM Tests Are Stale

**File:** `tests/integration/test_phase9_supervisor_real.py`

**Problem:**
Tests were written as placeholders before SupervisorAgent implementation. They call methods that don't exist on the actual implementation.

**Evidence:**
```
AttributeError: 'SupervisorAgent' object has no attribute 'create_tasks_for_goal'
```

**Actual SupervisorAgent API:**
- Has: `__init__(task_queue, context_memory, llm_provider, agent_weights, resource_config)`
- Missing: `create_tasks_for_goal()` method

**Tests Affected:**
1. `test_task_decomposition_quality` - Calls non-existent `create_tasks_for_goal()`
2. `test_o3_reasoning_visibility` - Likely has similar issues

**Recommended Action:**
- Complete rewrite of Phase 9 real LLM tests to match actual SupervisorAgent API
- Review SupervisorAgent implementation (src/agents/supervisor.py) to understand actual methods
- Design tests that validate real orchestration behaviors (task queue management, agent selection, etc.)
- Add to Phase B or separate cleanup task

**Priority:** MEDIUM - These tests don't block other work, but Phase 9 has no real LLM validation

---

### 🟡 Issue 2: Phase 12 Behavioral Assertions May Need Tuning

**File:** `tests/integration/test_phase12_ranking_real.py`

**Problem:**
LLM produces high-quality comparison reasoning, but test fails on behavioral assertions expecting specific keyword markers.

**Evidence:**
Test runs successfully and gets excellent LLM response:
- 5+ paragraphs analyzing both hypotheses
- Detailed comparison across all criteria (scientific merit, novelty, feasibility, safety, impact)
- Clear reasoning and conclusion

But test expects specific markers like:
```python
feasibility_markers = ['feasibility', 'feasible', 'practical', 'implementable', ...]
assert feasibility_count >= 2
```

**Root Cause:**
Behavioral tests are inherently fragile - LLMs can express the same concept with different words. Test may be too strict.

**Actual LLM Response Quality:**
✅ Addresses all comparison criteria
✅ Provides specific details about both hypotheses
✅ Makes defensible decision
✅ Shows clear reasoning

**Recommended Action:**
1. Review test assertions to be less keyword-dependent
2. Consider semantic similarity checks instead of keyword matching
3. Focus on structural requirements (length, decision made, winner identified) rather than specific words
4. OR accept that some variation is normal and tune thresholds

**Priority:** LOW - Test infrastructure works, just needs tuning

---

### 🟡 Issue 3: Phases 10-11 Real LLM Tests Have Schema Validation Issues

**Files:**
- `tests/integration/test_phase10_generation_real.py` (3 tests)
- `tests/integration/test_phase11_reflection_real.py` (3 tests)

**Problem:**
Tests fail with schema validation errors (missing required fields), NOT because LLM quality is bad.

**Evidence from Baseline:**
```
AssertionError: Hypothesis missing required fields: supporting_evidence
```

**Root Cause:**
- BAML prompts don't explicitly require all fields
- LLMs sometimes return empty arrays for `supporting_evidence`, `success_metrics`, etc.
- Tests assert these fields are populated

**Recommended Action:**
✅ ADDRESSED IN A2: Enhance BAML prompts with explicit field requirements
✅ ADDRESSED IN A2: Add conversion utilities to handle edge cases

**Status:** Being fixed in Phase A2

---

### ✅ Issue 4: Missing Real LLM Tests for Phases 13-15

**Already Documented in Comprehensive Review**

**Phases Missing Tests:**
- Phase 13 (Evolution Agent): 0 tests exist, 4 MUST-HAVE needed
- Phase 14 (Proximity Agent): 0 tests exist, architecture decision needed
- Phase 15 (Meta-Review Agent): 0 tests exist, 3 MUST-HAVE needed

**Status:** Will be addressed in Phase B (setup for future loop iterations)

---

## Summary

**Issues Discovered:** 4 total
- 🔴 Critical (Phase 9 rewrite): 1
- 🟡 Medium (tuning): 2
- ✅ Already planned: 1

**Next Steps:**
1. ✅ Complete Phase A2 (BAML prompts + conversion utilities) - fixes Issue 3
2. Add Phase 9 test rewrite to cleanup backlog - addresses Issue 1
3. Tune Phase 12 assertions after A2 complete - addresses Issue 2
4. Phase B will address Issue 4

**Key Learning:**
Running real LLM tests revealed that some tests are stale (written before implementation) and some need tuning (too strict on keyword matching). This is valuable validation that wouldn't have been caught by unit tests alone.
