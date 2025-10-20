#!/bin/bash
# Phase 18: Final Validation Summary
# This script runs a comprehensive validation of the system

set -e

echo "======================================"
echo "Phase 18: Final Validation Summary"
echo "======================================"
echo ""
echo "Start time: $(date)"
echo ""

# Test counts
echo "Test Overview:"
UNIT_TESTS=$(.venv/bin/pytest tests/unit/ --collect-only -q 2>/dev/null | tail -1 | grep -oE '[0-9]+ tests?' | grep -oE '[0-9]+' || echo "0")
INTEGRATION_TESTS=$(.venv/bin/pytest tests/integration/ --collect-only -q 2>/dev/null | tail -1 | grep -oE '[0-9]+ tests?' | grep -oE '[0-9]+' || echo "0")

echo "  Unit tests: $UNIT_TESTS"
echo "  Integration tests: $INTEGRATION_TESTS"
echo "  Total tests: $((UNIT_TESTS + INTEGRATION_TESTS))"
echo ""

# Run deployment readiness tests (fast)
echo "Running deployment readiness tests..."
if .venv/bin/pytest tests/integration/test_phase18_final_validation.py::TestDeploymentReadiness -v --tb=short > /tmp/deployment_readiness.log 2>&1; then
    echo "✓ Deployment readiness tests PASSED"
else
    echo "✗ Deployment readiness tests FAILED"
    tail -20 /tmp/deployment_readiness.log
fi
echo ""

# Check coverage (sample)
echo "Checking test coverage (sample)..."
if .venv/bin/pytest tests/unit/test_task_queue.py tests/unit/test_context_memory.py --cov=src/core --cov-report=term-missing --no-header -q > /tmp/coverage_sample.log 2>&1; then
    echo "✓ Sample coverage check PASSED"
    grep "TOTAL" /tmp/coverage_sample.log || echo "(Coverage report not found)"
else
    echo "⚠ Sample coverage check had issues"
fi
echo ""

# Check must-pass tests
echo "Checking must-pass test requirements..."
if [ -f "tests/integration/test_expectations.json" ]; then
    MUST_PASS_COUNT=$(python3 -c "import json; f=open('tests/integration/test_expectations.json'); d=json.load(f); print(len(d.get('must_pass', [])))")
    echo "  Must-pass test categories: $MUST_PASS_COUNT"
else
    echo "  test_expectations.json not found"
fi
echo ""

# System integrity checks
echo "System integrity checks:"

# Check critical files
CRITICAL_FILES=(
    "src/core/task_queue.py"
    "src/core/context_memory.py"
    "src/agents/supervisor.py"
    "src/core/safety/framework.py"
    "IMPLEMENTATION_PLAN.md"
    "README.md"
)

for file in "${CRITICAL_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file exists"
    else
        echo "  ✗ $file MISSING"
    fi
done
echo ""

# Check Phase 18 test file
if [ -f "tests/integration/test_phase18_final_validation.py" ]; then
    TEST_COUNT=$(grep -c "^    async def test_" tests/integration/test_phase18_final_validation.py || echo "0")
    echo "Phase 18 test file exists with $TEST_COUNT test methods"
else
    echo "✗ Phase 18 test file MISSING"
fi
echo ""

echo "======================================"
echo "Summary complete: $(date)"
echo "======================================"
echo ""
echo "Next steps:"
echo "  1. Run full test suite: pytest tests/ -v"
echo "  2. Generate coverage report: pytest --cov=src --cov-report=html"
echo "  3. Review test failures and update IMPLEMENTATION_PLAN.md"
