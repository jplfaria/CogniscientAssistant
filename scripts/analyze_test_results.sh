#!/bin/bash
# Analyze test results for Phase 18 validation

TEST_OUTPUT="$1"

if [ -z "$TEST_OUTPUT" ] || [ ! -f "$TEST_OUTPUT" ]; then
    echo "Usage: $0 <test_output_file>"
    exit 1
fi

echo "======================================"
echo "Phase 18: Test Results Analysis"
echo "======================================"
echo

# Extract summary
echo "Test Summary:"
grep -E "passed|failed|error" "$TEST_OUTPUT" | tail -5
echo

# Count failures by category
echo "Failures by Test File:"
grep "FAILED" "$TEST_OUTPUT" | sed 's/FAILED //' | cut -d':' -f1 | sort | uniq -c | sort -rn
echo

# Show failed tests
echo "Failed Tests:"
grep "FAILED" "$TEST_OUTPUT" | head -20
echo

# Check for must_pass tests
echo "Checking must_pass tests from test_expectations.json..."
if [ -f "tests/integration/test_expectations.json" ]; then
    # This would need proper JSON parsing, but for now just show the file exists
    echo "test_expectations.json found"
fi
