#!/usr/bin/env python3
"""Standalone validation for context optimization Option B changes.

This script tests the new component spec detection and guaranteed inclusion
WITHOUT running the full implementation loop.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from src.utils.context_relevance import SpecificationRelevanceScorer

# Test cases based on historical problematic iterations
TEST_CASES = [
    {
        "name": "Phase 13 Evolution BAML Functions",
        "task": "Phase 13: Implement EvolveHypothesis BAML function",
        "analysis": {
            "phase": 13,
            "task_type": "baml_integration",
            "components": ["Evolution"],
            "domain": "baml",
            "complexity": "medium"
        },
        "expected_component_spec": "010-evolution-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 13 Evolution Agent Implementation",
        "task": "Phase 13: Create EvolutionAgent class",
        "analysis": {
            "phase": 13,
            "task_type": "agent_implementation",
            "components": ["EvolutionAgent"],
            "domain": "agent",
            "complexity": "medium"
        },
        "expected_component_spec": "010-evolution-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 13 Integration Tests",
        "task": "Phase 13: Phase 13 Integration Tests - 10 tasks (Create tests/integration/test_phase13_evolution_agent.py, ...)",
        "analysis": {
            "phase": 13,
            "task_type": "testing",
            "components": ["EvolutionAgent"],
            "domain": "agent",
            "complexity": "high"
        },
        "expected_component_spec": "010-evolution-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 13 Real LLM Tests",
        "task": "Phase 13: Real LLM Tests - 6 tasks (Create tests/integration/test_phase13_evolution_real.py, ...)",
        "analysis": {
            "phase": 14,  # Bug in log showed phase 14
            "task_type": "testing",
            "components": ["EvolutionAgent", "BAML"],
            "domain": "testing",
            "complexity": "high"
        },
        "expected_component_spec": "010-evolution-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 14 Proximity Agent",
        "task": "Phase 14: Create ProximityAgent class",
        "analysis": {
            "phase": 14,
            "task_type": "agent_implementation",
            "components": ["ProximityAgent"],
            "domain": "agent",
            "complexity": "medium"
        },
        "expected_component_spec": "011-proximity-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 15 MetaReview Agent",
        "task": "Phase 15: Create MetaReviewAgent class",
        "analysis": {
            "phase": 15,
            "task_type": "agent_implementation",
            "components": ["MetaReviewAgent"],
            "domain": "agent",
            "complexity": "high"
        },
        "expected_component_spec": "012-meta-review-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Phase 11 Reflection Agent",
        "task": "Phase 11: Create ReflectionAgent class",
        "analysis": {
            "phase": 11,
            "task_type": "agent_implementation",
            "components": ["ReflectionAgent"],
            "domain": "agent",
            "complexity": "medium"
        },
        "expected_component_spec": "008-reflection-agent.md",
        "should_guarantee": True
    },
    {
        "name": "Generic BAML Task",
        "task": "Implement BAML client configuration",
        "analysis": {
            "phase": 7,
            "task_type": "baml_integration",
            "components": ["BAML"],
            "domain": "baml",
            "complexity": "low"
        },
        "expected_component_spec": "030-baml-enhancements.md",
        "should_guarantee": True
    },
]


def validate_component_detection():
    """Test that component detection works correctly."""
    print("=" * 80)
    print("VALIDATING COMPONENT SPEC DETECTION")
    print("=" * 80)
    print()

    scorer = SpecificationRelevanceScorer()
    passed = 0
    failed = 0

    for test_case in TEST_CASES:
        print(f"📝 Test: {test_case['name']}")
        print(f"   Task: {test_case['task'][:80]}...")

        # Detect component spec
        detected = scorer._detect_component_spec(
            test_case['task'],
            test_case['analysis']
        )

        # Validate
        expected = test_case['expected_component_spec']
        if detected == expected:
            print(f"   ✅ PASS: Detected {detected}")
            passed += 1
        else:
            print(f"   ❌ FAIL: Expected {expected}, got {detected}")
            failed += 1

        print()

    print("=" * 80)
    print(f"Component Detection Results: {passed} passed, {failed} failed")
    print("=" * 80)
    print()

    return failed == 0


def validate_guaranteed_inclusion():
    """Test that component specs are actually included in selection."""
    print("=" * 80)
    print("VALIDATING GUARANTEED SPEC INCLUSION")
    print("=" * 80)
    print()

    scorer = SpecificationRelevanceScorer()
    passed = 0
    failed = 0

    for test_case in TEST_CASES:
        print(f"📝 Test: {test_case['name']}")

        # Run full selection
        recommendation = scorer.select_optimal_specs_with_analysis(
            test_case['task'],
            test_case['analysis'],
            max_specs=6
        )

        # Validate component spec is included
        expected = test_case['expected_component_spec']
        if expected in recommendation.specs:
            print(f"   ✅ PASS: {expected} included in selection")
            print(f"   📋 Selected: {', '.join(recommendation.specs)}")
            passed += 1
        else:
            print(f"   ❌ FAIL: {expected} NOT included!")
            print(f"   📋 Selected: {', '.join(recommendation.specs)}")
            failed += 1

        print(f"   🎯 Confidence: {recommendation.confidence_score:.2f}")
        print(f"   💡 Reasoning: {recommendation.reasoning}")
        print()

    print("=" * 80)
    print(f"Guaranteed Inclusion Results: {passed} passed, {failed} failed")
    print("=" * 80)
    print()

    return failed == 0


def validate_no_baml_overweighting():
    """Test that BAML specs don't dominate when agent specs are more relevant."""
    print("=" * 80)
    print("VALIDATING BAML WEIGHTING REDUCTION")
    print("=" * 80)
    print()

    scorer = SpecificationRelevanceScorer()

    # Test case where BAML used to win incorrectly
    test = {
        "task": "Phase 13: Real LLM Tests for EvolutionAgent",
        "analysis": {
            "phase": 13,
            "task_type": "testing",
            "components": ["EvolutionAgent", "BAML"],
            "domain": "testing",
            "complexity": "high"
        }
    }

    recommendation = scorer.select_optimal_specs_with_analysis(
        test["task"],
        test["analysis"],
        max_specs=6
    )

    # Check that Evolution agent spec is included
    has_evolution = "010-evolution-agent.md" in recommendation.specs

    # Count BAML/LLM infrastructure specs
    baml_specs = [s for s in recommendation.specs if 'baml' in s.lower() or 'llm' in s.lower()]
    baml_count = len(baml_specs)

    print(f"📝 Test: BAML vs Agent Spec Priority")
    print(f"   Selected: {', '.join(recommendation.specs)}")
    print(f"   Evolution spec included: {'✅ YES' if has_evolution else '❌ NO'}")
    print(f"   BAML/LLM spec count: {baml_count}")

    # Success if evolution is included and BAML specs are limited
    success = has_evolution and baml_count <= 2

    if success:
        print(f"   ✅ PASS: Agent spec prioritized correctly")
    else:
        print(f"   ❌ FAIL: BAML specs dominated selection")

    print()
    print("=" * 80)
    print()

    return success


def main():
    """Run all validation tests."""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "  CONTEXT OPTIMIZATION OPTION B - STANDALONE VALIDATION".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")
    print("\n")

    results = []

    # Test 1: Component Detection
    results.append(("Component Detection", validate_component_detection()))

    # Test 2: Guaranteed Inclusion
    results.append(("Guaranteed Inclusion", validate_guaranteed_inclusion()))

    # Test 3: BAML Weight Reduction
    results.append(("BAML Weight Reduction", validate_no_baml_overweighting()))

    # Final Summary
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "  FINAL RESULTS".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")
    print()

    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status}: {test_name}")
        if not passed:
            all_passed = False

    print()
    print("=" * 80)

    if all_passed:
        print("🎉 ALL TESTS PASSED - Option B implementation is CORRECT")
        print("=" * 80)
        return 0
    else:
        print("⚠️  SOME TESTS FAILED - Review implementation before using")
        print("=" * 80)
        return 1


if __name__ == "__main__":
    sys.exit(main())
