# BAML Hot-Reloading Development Workflow

**Phase**: 7.5 (Development Workflow Optimization)
**Feature**: Automatic BAML client regeneration on source changes

## Overview

The BAML hot-reloading workflow enables developers to modify BAML functions and immediately use the updated client code without manually running `baml generate` after each change. This significantly speeds up the development cycle when working with LLM prompts and BAML functions.

## Quick Start

### 1. Start the Watcher

Open a terminal and start the BAML watcher:

```bash
python scripts/development/watch-baml.py
```

You should see:

```
Validating environment...
✅ Found baml CLI: baml 0.x.x
======================================================================
BAML Client Auto-Regeneration Watcher
======================================================================
Watching: baml_src/
Debounce: 500ms
Verbose: False
======================================================================

Watching for changes... (Press Ctrl+C to stop)
```

### 2. Edit BAML Files

In another terminal or your editor, modify any `.baml` file in `baml_src/`:

```bash
# Example: Edit a function
vim baml_src/functions.baml
```

### 3. Automatic Regeneration

The watcher detects the change and automatically runs `baml generate`:

```
======================================================================
[14:23:45] Regenerating BAML client...
Changed files: functions.baml
======================================================================

✅ [14:23:46] Client regenerated successfully!

Watching for changes... (Press Ctrl+C to stop)
```

### 4. Use Updated Client

Your Python code can now import the updated BAML client:

```python
from baml_client import b

# Use the newly updated function
result = await b.YourUpdatedFunction(...)
```

## Features

### Automatic Detection

The watcher monitors all `.baml` files in `baml_src/` for:
- **Modifications**: Changes to existing files
- **Creation**: New `.baml` files added
- **Deletion**: Removed `.baml` files

### Debouncing

Changes are debounced with a 500ms delay to prevent excessive regenerations when you're making multiple rapid edits:

```bash
# Custom debounce delay (1 second)
python scripts/development/watch-baml.py --debounce 1000
```

### Verbose Logging

Enable detailed logging to see exactly what's happening:

```bash
python scripts/development/watch-baml.py --verbose
```

Output includes:
- Individual file change notifications
- Debounce timing information
- Detailed regeneration status
- Warning messages from BAML

## Use Cases

### 1. Prompt Engineering

When iterating on LLM prompts, you can:

1. Start the watcher
2. Edit prompts in BAML files
3. Run your test script immediately
4. See results without manual regeneration steps

**Example workflow:**

```bash
# Terminal 1: Start watcher
python scripts/development/watch-baml.py --verbose

# Terminal 2: Iterate on prompts
while true; do
  vim baml_src/functions.baml  # Edit prompt
  python test_my_prompt.py     # Test immediately
done
```

### 2. Function Development

When creating new BAML functions:

1. Add the function to a `.baml` file
2. Watcher regenerates client automatically
3. Function is immediately available in Python
4. Write and run tests without interruption

### 3. Type Schema Changes

When modifying BAML types:

1. Edit `models.baml`
2. Client regenerates with new types
3. Python type hints update automatically
4. IDE autocomplete reflects changes

## Configuration

### Command-Line Options

```bash
python scripts/development/watch-baml.py [OPTIONS]

Options:
  -v, --verbose         Enable verbose logging
  --debounce MS         Debounce delay in milliseconds (default: 500)
  -h, --help           Show help message
```

### Environment Validation

The watcher performs environment validation on startup:

✅ **Checks:**
- `baml_src/` directory exists
- `.baml` files are present
- `baml` CLI is installed and working
- `baml_client/` directory (created if missing)

❌ **Fails if:**
- Not run from project root
- `baml` CLI not found
- `baml_src/` doesn't exist

## Integration with Development Tools

### VSCode

Add a task to `.vscode/tasks.json`:

```json
{
  "label": "Watch BAML",
  "type": "shell",
  "command": "python scripts/development/watch-baml.py --verbose",
  "isBackground": true,
  "problemMatcher": [],
  "presentation": {
    "reveal": "always",
    "panel": "dedicated"
  }
}
```

Run with: `Terminal > Run Task > Watch BAML`

### PyCharm

Create a run configuration:

1. **Run > Edit Configurations**
2. **Add New Configuration > Python**
3. **Script path**: `scripts/development/watch-baml.py`
4. **Parameters**: `--verbose` (optional)
5. **Working directory**: Project root

### Tmux/Screen

Create a persistent session:

```bash
# Start new tmux session
tmux new -s baml-watch

# Start watcher
python scripts/development/watch-baml.py

# Detach: Ctrl+B, D
# Reattach: tmux attach -t baml-watch
```

## Testing with Auto-Regeneration

### Manual Testing

1. Start watcher:
   ```bash
   python scripts/development/watch-baml.py --verbose
   ```

2. In another terminal, run tests in watch mode:
   ```bash
   pytest tests/unit/test_baml_wrapper.py -v --looponfail
   ```

3. Edit BAML files and save - tests re-run automatically

### BAML Test Suite

Run BAML-specific tests while watcher is active:

```bash
# Terminal 1
python scripts/development/watch-baml.py

# Terminal 2
./scripts/testing/run-baml-tests.sh
```

## Performance Benefits

### Without Hot-Reloading

```
Edit BAML file (10s)
  ↓
Run baml generate (5s)
  ↓
Run tests (20s)
  ↓
Review results (30s)
  ↓
TOTAL: 65 seconds per iteration
```

### With Hot-Reloading

```
Edit BAML file (10s)
  ↓
[Auto-regeneration: 5s in background]
  ↓
Run tests (20s)
  ↓
Review results (30s)
  ↓
TOTAL: 60 seconds per iteration (regeneration overlaps)
```

**Speedup**: Overlapping regeneration with editing reduces perceived latency by ~10-20%

### Compound Effect

Over 10 iterations:
- **Without**: 650 seconds (10.8 minutes)
- **With**: 600 seconds (10 minutes)
- **Saved**: 50 seconds + mental context switching reduction

## Troubleshooting

### Watcher Not Starting

**Problem**: Error on startup

**Solutions:**

1. **Check you're in project root:**
   ```bash
   pwd  # Should show .../CogniscientAssistant
   ls baml_src/  # Should list .baml files
   ```

2. **Verify baml CLI:**
   ```bash
   baml --version
   # If not found: pip install baml-py
   ```

3. **Check watchdog installed:**
   ```bash
   python -c "import watchdog; print('OK')"
   # If fails: pip install watchdog
   ```

### Regeneration Fails

**Problem**: Watcher detects changes but regeneration fails

**Solutions:**

1. **Check BAML syntax:**
   ```bash
   baml check
   ```

2. **Manual regeneration:**
   ```bash
   baml generate --from ./baml_src
   ```

3. **Review error output in watcher terminal**

### Client Not Updating

**Problem**: Changes don't appear in Python code

**Solutions:**

1. **Restart Python interpreter:**
   - Python caches imports
   - Restart your test script or REPL

2. **Verify regeneration completed:**
   - Check watcher terminal for success message
   - Check `baml_client/` timestamp:
     ```bash
     ls -la baml_client/
     ```

3. **Force regeneration:**
   ```bash
   baml generate --from ./baml_src --no-version-check
   ```

### High CPU Usage

**Problem**: Watcher using too much CPU

**Solutions:**

1. **Increase debounce:**
   ```bash
   python scripts/development/watch-baml.py --debounce 2000
   ```

2. **Check for file editor creating temp files:**
   - Some editors create many temporary files
   - Watcher only processes `.baml` files, so this is rare

3. **Exclude directories in editor:**
   - Don't watch `baml_client/` (watcher only watches `baml_src/`)

## Best Practices

### 1. One Watcher Per Project

Run only one watcher instance per project to avoid conflicts:

```bash
# Check for existing watcher
ps aux | grep watch-baml

# Kill if found
pkill -f watch-baml.py

# Start fresh watcher
python scripts/development/watch-baml.py
```

### 2. Use Verbose Mode During Debugging

When debugging BAML issues, verbose mode helps:

```bash
python scripts/development/watch-baml.py --verbose
```

### 3. Commit Generated Client

While the watcher regenerates during development, **always commit** the generated `baml_client/` to version control:

```bash
git add baml_client/
git commit -m "Update BAML client after prompt changes"
```

This ensures:
- CI/CD has the correct client
- Other developers get working code
- No build step required on fresh checkout

### 4. Stop Watcher for Large Refactors

When making many simultaneous changes, stop the watcher:

```bash
# Stop watcher (Ctrl+C in watcher terminal)

# Make all your changes
vim baml_src/*.baml

# Regenerate once
baml generate --from ./baml_src

# Restart watcher when done
python scripts/development/watch-baml.py
```

### 5. Combine with Test Watcher

For maximum productivity:

```bash
# Terminal 1: BAML watcher
python scripts/development/watch-baml.py

# Terminal 2: Test watcher
pytest-watch tests/unit/test_baml_wrapper.py
```

Changes to BAML trigger client regeneration → test watcher detects client change → tests re-run

## Advanced Usage

### Custom Debounce Strategies

For different workflows:

```bash
# Fast iteration (100ms debounce)
python scripts/development/watch-baml.py --debounce 100

# Slower machine (1000ms debounce)
python scripts/development/watch-baml.py --debounce 1000

# Network drives (2000ms debounce)
python scripts/development/watch-baml.py --debounce 2000
```

### Integration Testing

Test the watcher itself:

```bash
pytest tests/unit/test_baml_watcher.py -v
```

### Continuous Integration

The watcher is for **local development only**. CI/CD should use explicit regeneration:

```yaml
# .github/workflows/test.yml
- name: Generate BAML client
  run: baml generate --from ./baml_src

- name: Run tests
  run: pytest
```

## Related Documentation

- **[BAML Testing Strategy](BAML_TESTING_STRATEGY.md)**: Testing BAML functions
- **[Development Loop](../scripts/development/README.md)**: Overall development workflow
- **[Parallel Testing](../scripts/measure_test_performance.py)**: Test performance optimization

## Support

If you encounter issues:

1. Check troubleshooting section above
2. Review watcher logs (use `--verbose`)
3. Try manual regeneration: `baml generate --from ./baml_src`
4. Check BAML docs: https://docs.boundaryml.com

## Summary

The BAML hot-reloading workflow:

✅ **Eliminates** manual `baml generate` commands
✅ **Speeds up** prompt engineering iterations
✅ **Reduces** context switching and mental overhead
✅ **Improves** developer experience
✅ **Maintains** code quality with automatic testing

**Start using it today:**

```bash
python scripts/development/watch-baml.py
```

Happy coding! 🚀
