# Parallel Testing Framework

## Overview

The AI Co-Scientist project implements a parallel testing framework using `pytest-xdist` to speed up test execution during development. This document explains how to use the framework and when parallel testing provides benefits.

## Quick Start

### Basic Usage

Run tests in parallel with auto-detected CPU count:
```bash
pytest -n auto
```

Run tests with specific number of workers:
```bash
pytest -n 4
```

### Running Specific Test Suites

Run BAML tests in parallel:
```bash
pytest tests/unit/test_baml*.py -n auto
```

Run integration tests in parallel:
```bash
pytest tests/integration/ -n 2
```

## Configuration

Parallel testing is configured in `pyproject.toml`:

```toml
[tool.pytest.ini_options]
markers = [
    "parallel: Tests that can be run in parallel safely"
]
```

### Dependencies

The framework requires:
- `pytest-xdist>=3.6.0` - Parallel test execution
- `execnet>=2.0` - Communication between workers (auto-installed)

Install with:
```bash
pip install pytest-xdist
# or
pip install -e ".[dev]"
```

## When to Use Parallel Testing

### Benefits
Parallel testing provides the most benefit when:
1. **Large test suites**: 50+ tests
2. **Independent tests**: No shared state between tests
3. **I/O-bound tests**: Tests that wait for files, network, etc.
4. **Development iterations**: Running tests frequently during development

### When NOT to Use
Parallel testing may be slower for:
1. **Small test suites**: <20 tests (overhead exceeds benefit)
2. **Fast tests**: Tests that complete in <0.1s each
3. **Shared resources**: Tests that modify global state
4. **Sequential dependencies**: Tests that must run in order

## Performance Measurement

Use the included performance measurement script to compare sequential vs parallel execution:

```bash
python scripts/measure_test_performance.py
```

### Options

```bash
# Measure specific test pattern
python scripts/measure_test_performance.py \
  --test-pattern "tests/unit/test_task*.py"

# Try different worker counts
python scripts/measure_test_performance.py \
  --workers "0,2,4,8"

# Run multiple times for average
python scripts/measure_test_performance.py \
  --runs 3

# Save metrics to custom file
python scripts/measure_test_performance.py \
  --output metrics.json
```

### Sample Output

```
================================================================================
PERFORMANCE SUMMARY
================================================================================
Test Pattern: tests/unit/test_task*.py
Timestamp: 2025-09-30 11:16:08

Configuration        Duration     Tests/sec    Speedup
--------------------------------------------------------------------------------
sequential              15.34s        6.51       1.00x
parallel-2w              8.42s       11.87       1.82x
parallel-4w              5.23s       19.12       2.93x

Best Configuration: parallel-4w
Maximum Speedup: 2.93x
================================================================================
```

## Test Isolation

### Writing Parallel-Safe Tests

To ensure tests run correctly in parallel:

1. **Use temporary directories**:
```python
def test_file_creation(tmp_path):
    # Each test gets its own tmp_path
    test_file = tmp_path / "test.txt"
    test_file.write_text("data")
```

2. **Avoid global state**:
```python
# BAD - modifies global state
def test_config():
    global CONFIG
    CONFIG = {"key": "value"}

# GOOD - uses local state
def test_config():
    config = {"key": "value"}
```

3. **Use fixtures for setup/teardown**:
```python
@pytest.fixture
def clean_database():
    db = Database()
    yield db
    db.cleanup()
```

4. **Mark non-parallel tests**:
```python
@pytest.mark.no_parallel
def test_requires_exclusive_access():
    # This test needs to run alone
    pass
```

## Advanced Usage

### Distribution Strategies

Control how tests are distributed across workers:

```bash
# Distribute by test module (default)
pytest -n auto --dist loadscope

# Distribute by test file
pytest -n auto --dist loadfile

# Distribute by test class
pytest -n auto --dist loadgroup
```

### Selective Parallel Execution

Run only parallel-safe tests:
```bash
pytest -m parallel -n auto
```

Exclude slow tests from parallel run:
```bash
pytest -m "not slow" -n auto
```

## Troubleshooting

### Tests Fail in Parallel but Pass Sequentially

This indicates test isolation issues:

1. Check for shared files/directories
2. Look for global state modifications
3. Verify database/cache cleanup
4. Use `tmp_path` fixtures for file operations

### Slower in Parallel

Possible causes:
1. Too few tests (overhead dominates)
2. Tests are CPU-bound (no I/O wait time)
3. Too many workers (context switching overhead)

Try reducing worker count:
```bash
pytest -n 2  # Use fewer workers
```

### Worker Crashes

If workers crash during execution:
1. Check for memory issues
2. Reduce worker count
3. Run problematic tests sequentially

## Integration with CI/CD

### GitHub Actions

```yaml
- name: Run tests in parallel
  run: |
    pip install pytest-xdist
    pytest -n auto --maxfail=1
```

### Local Development

Add to your shell alias:
```bash
# In ~/.bashrc or ~/.zshrc
alias ptest='pytest -n auto'
alias pftest='pytest -n auto --maxfail=1'
```

## Performance Tips

1. **Start with `pytest -n auto`**: Auto-detects optimal worker count
2. **Use `--maxfail=1`**: Stop on first failure for faster feedback
3. **Profile test suite**: Use measurement script to find bottlenecks
4. **Group slow tests**: Run slow tests separately or first
5. **Cache fixtures**: Use `scope="session"` for expensive fixtures

## Metrics and Monitoring

The framework generates performance metrics in `.pytest_performance_metrics.json`:

```json
{
  "test_pattern": "tests/unit/*.py",
  "timestamp": "2025-09-30 11:16:08",
  "runs": [
    {
      "configuration": "parallel-4w",
      "workers": 4,
      "total_tests": 117,
      "passed": 111,
      "failed": 6,
      "duration_seconds": 12.34,
      "tests_per_second": 9.48,
      "speedup_factor": 2.89
    }
  ],
  "best_configuration": "parallel-4w",
  "max_speedup": 2.89
}
```

## References

- [pytest-xdist documentation](https://pytest-xdist.readthedocs.io/)
- [pytest fixtures guide](https://docs.pytest.org/en/stable/fixture.html)
- [Writing parallel-safe tests](https://pytest-xdist.readthedocs.io/en/latest/how-to.html)

## Support

For issues or questions:
1. Check this documentation
2. Run performance measurement script
3. Verify test isolation
4. Report issues with reproduction steps