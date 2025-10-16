# CLI Interface Specification

**Type**: Interface
**Interactions**: Scientist (User), Supervisor Agent, Context Memory, All Agents

## Prerequisites
- Read: 001-system-overview.md - High-level system behavior
- Read: 002-core-principles.md - Expert-in-the-loop design
- Read: 017-natural-language-interface.md - Conceptual interface layer
- Read: 019-output-formats.md - Output formatting requirements

## Purpose

This specification defines the command-line interface (CLI) for the AI Co-Scientist system, enabling expert developers and researchers to interact with the system through terminal commands. The CLI provides both interactive and non-interactive modes, supporting automation, scripting, and integration with development workflows.

## Core Principles

### Expert-First Design
The CLI is optimized for:
- **Expert developers** familiar with command-line tools
- **Automation** through shell scripts and CI/CD pipelines
- **Debugging** with transparent command execution
- **Integration** with existing research workflows

### LLM-Friendly Output
All commands support:
- **Structured output** (JSON, YAML) for AI assistant consumption
- **Machine-readable** formats for programmatic parsing
- **Proper exit codes** for shell scripting
- **Streaming** for long-running operations

### Modern CLI Patterns
Following established conventions from:
- **GitHub CLI** (`gh`) - JSON output, template formatting
- **kubectl** - Resource-oriented commands, multiple output formats
- **Terraform** - State management, plan/apply workflow

## Technical Implementation

### Framework
- **Typer** (Python 3.11+) - Type hint-based CLI framework
- **Built on Click** - Battle-tested foundation
- **Rich** - Terminal formatting and progress indicators
- **Pydantic** - Data validation for inputs/outputs

### Installation
```bash
# PyPI package
pip install co-scientist

# Homebrew (macOS/Linux)
brew install co-scientist

# Binary releases
# Download from GitHub Releases
```

## Command Structure

### Top-Level Commands

```
co-scientist
├── login                  # Authenticate (OAuth or local)
├── logout                 # Clear authentication
├── config                 # Manage configuration
│   ├── get <key>          # Get configuration value
│   ├── set <key> <value>  # Set configuration value
│   └── list               # List all configuration
├── research               # Research project management
│   ├── start <goal>       # Start new research
│   ├── status <id>        # Get project status
│   ├── list               # List all projects
│   ├── pause <id>         # Pause research
│   ├── resume <id>        # Resume research
│   └── export <id>        # Export results
├── hypotheses             # Hypothesis operations
│   ├── list               # List hypotheses
│   ├── show <id>          # Show hypothesis details
│   ├── generate           # Generate new hypotheses
│   ├── evolve <id>        # Evolve hypothesis
│   └── add                # Add custom hypothesis
├── review                 # Review operations
│   ├── create <hyp-id>    # Review hypothesis
│   ├── show <id>          # Show review details
│   └── list               # List reviews
├── rank                   # Ranking operations
│   └── tournament <research-id>  # Run tournament
└── results                # Results and exports
    ├── summary <research-id>     # Show summary
    └── export <research-id>      # Export results
```

## Behavioral Contracts

### Research Management

#### co-scientist research start

Start a new research project.

**Signature**:
```bash
co-scientist research start <goal> [OPTIONS]
```

**Options**:
```
<goal>                    Research objective (required)
--domain TEXT             Scientific domain (biology, chemistry, etc.)
--count INTEGER           Number of hypotheses to generate [default: 20]
--method TEXT             Generation method [default: literature_based]
--timeout INTEGER         Maximum time in minutes
--format TEXT             Output format (text, json, yaml) [default: text]
--config FILE             Research configuration file
```

**Interactive Mode** (TTY detected):
```bash
$ co-scientist research start
? Enter research goal: Find treatments for liver fibrosis
? Domain (optional): biology
? Hypothesis count: 30
? Generation method: literature_based

✓ Research started
  ID: res_abc123
  Status: initializing
  Estimated time: 2.5 hours
```

**Non-Interactive Mode** (scripting):
```bash
$ co-scientist research start \
    "Find treatments for liver fibrosis" \
    --domain biology \
    --count 30 \
    --format json

{"research_id": "res_abc123", "status": "initializing", "goal": "Find treatments for liver fibrosis", "domain": "biology", "hypothesis_count": 0, "estimated_time_hours": 2.5}
```

**Exit Codes**:
- `0` - Research started successfully
- `64` - Invalid research goal (too short, unsafe, etc.)
- `70` - Internal error (LLM failure, system unavailable)

**Behavior**:
1. Validates research goal using Safety Framework (spec 020)
2. Creates research ID and initializes Context Memory state
3. Submits initial generation tasks to Supervisor Agent
4. Returns immediately with research ID (non-blocking)
5. Logs all parameters for audit trail

#### co-scientist research status

Get current status of a research project.

**Signature**:
```bash
co-scientist research status <research-id> [OPTIONS]
```

**Options**:
```
<research-id>             Research project ID (required)
--format TEXT             Output format (text, json, yaml) [default: text]
--watch                   Continuously update status (Ctrl+C to stop)
--interval INTEGER        Update interval in seconds [default: 5]
```

**Text Output**:
```bash
$ co-scientist research status res_abc123
Research: Find treatments for liver fibrosis
Status: active
Progress: 67% complete

Hypotheses:
  Generated: 47
  Reviewed: 35
  In tournament: 20

Top Hypothesis:
  ID: hyp_def456
  Summary: Target KDM4A demethylase to reverse stellate cell activation
  ELO: 1432
  Status: reviewed

Last Update: 2 minutes ago
Estimated Completion: 45 minutes
```

**JSON Output**:
```bash
$ co-scientist research status res_abc123 --format json
{
  "research_id": "res_abc123",
  "goal": "Find treatments for liver fibrosis",
  "status": "active",
  "progress": 0.67,
  "hypotheses_generated": 47,
  "hypotheses_reviewed": 35,
  "hypotheses_in_tournament": 20,
  "top_hypothesis": {
    "id": "hyp_def456",
    "summary": "Target KDM4A demethylase to reverse stellate cell activation",
    "elo_score": 1432,
    "status": "reviewed"
  },
  "last_update": "2025-10-15T14:23:00Z",
  "estimated_completion_minutes": 45
}
```

**Watch Mode**:
```bash
$ co-scientist research status res_abc123 --watch
Research: Find treatments for liver fibrosis
Status: active | Progress: 67% | Hypotheses: 47 | Reviews: 35
[Updates every 5 seconds, press Ctrl+C to stop]
```

**Exit Codes**:
- `0` - Status retrieved successfully
- `1` - Research ID not found
- `70` - Internal error

### Hypothesis Operations

#### co-scientist hypotheses list

List hypotheses for a research project.

**Signature**:
```bash
co-scientist hypotheses list [OPTIONS]
```

**Options**:
```
--research-id TEXT        Filter by research project
--status TEXT             Filter by status (pending, reviewed, evolved)
--min-elo FLOAT           Minimum ELO score
--limit INTEGER           Maximum results [default: 50]
--format TEXT             Output format (text, json, yaml, table) [default: table]
--fields TEXT             Comma-separated fields for JSON output
--sort-by TEXT            Sort field (elo, created, status) [default: elo]
--template TEXT           Go template for custom formatting
```

**Table Output** (default):
```bash
$ co-scientist hypotheses list --research-id res_abc123
ID          SUMMARY                                         ELO    STATUS
hyp_abc     Target KDM4A demethylase                       1432   reviewed
hyp_def     Inhibit DNMT3B methylation                     1398   reviewed
hyp_ghi     Block TGF-β signaling pathway                  1365   pending
hyp_jkl     Activate SIRT1 deacetylase                     1342   reviewed
hyp_mno     Combine vitamin D + metformin                  1318   evolved

Showing 5 of 47 hypotheses (use --limit to see more)
```

**JSON Output**:
```bash
$ co-scientist hypotheses list --research-id res_abc123 --format json --limit 2
[
  {
    "id": "hyp_abc",
    "research_id": "res_abc123",
    "summary": "Target KDM4A demethylase",
    "elo_score": 1432,
    "status": "reviewed",
    "created_at": "2025-10-15T12:00:00Z"
  },
  {
    "id": "hyp_def",
    "research_id": "res_abc123",
    "summary": "Inhibit DNMT3B methylation",
    "elo_score": 1398,
    "status": "reviewed",
    "created_at": "2025-10-15T12:05:00Z"
  }
]
```

**Field-Specific JSON** (GitHub CLI pattern):
```bash
$ co-scientist hypotheses list --format json --fields id,summary,elo_score
[
  {"id": "hyp_abc", "summary": "Target KDM4A demethylase", "elo_score": 1432},
  {"id": "hyp_def", "summary": "Inhibit DNMT3B methylation", "elo_score": 1398}
]
```

**Template Formatting** (GitHub CLI pattern):
```bash
$ co-scientist hypotheses list --template "{{.id}}: {{.summary}} ({{.elo_score}})"
hyp_abc: Target KDM4A demethylase (1432)
hyp_def: Inhibit DNMT3B methylation (1398)
```

**jq Integration**:
```bash
# Get IDs of high-ELO hypotheses
$ co-scientist hypotheses list --format json | jq '.[] | select(.elo_score > 1400) | .id'
"hyp_abc"

# Count hypotheses by status
$ co-scientist hypotheses list --format json | jq 'group_by(.status) | map({status: .[0].status, count: length})'
[
  {"status": "pending", "count": 12},
  {"status": "reviewed", "count": 35}
]
```

**Exit Codes**:
- `0` - Hypotheses listed successfully
- `1` - Research ID not found
- `70` - Internal error

#### co-scientist hypotheses evolve

Evolve an existing hypothesis using specified strategy.

**Signature**:
```bash
co-scientist hypotheses evolve <hypothesis-id> [OPTIONS]
```

**Options**:
```
<hypothesis-id>           Hypothesis to evolve (required)
--strategy TEXT           Evolution strategy [default: refine]
--format TEXT             Output format (text, json, yaml) [default: text]
```

**Strategies**:
- `refine` - Improve specificity and testability
- `combine` - Merge with complementary hypothesis
- `simplify` - Reduce complexity while preserving insight
- `paradigm_shift` - Challenge fundamental assumptions

**Behavior**:
1. Retrieves hypothesis from Context Memory
2. Submits evolution task to Supervisor Agent
3. Waits for completion (blocking operation)
4. Returns evolved hypothesis with new ID
5. Original hypothesis remains in system

**Exit Codes**:
- `0` - Evolution successful
- `1` - Hypothesis ID not found
- `64` - Invalid strategy
- `70` - Internal error

### Review Operations

#### co-scientist review create

Create a review for a hypothesis.

**Signature**:
```bash
co-scientist review create <hypothesis-id> [OPTIONS]
```

**Options**:
```
<hypothesis-id>           Hypothesis to review (required)
--type TEXT               Review type [default: initial]
--format TEXT             Output format (text, json, yaml) [default: text]
```

**Review Types**:
- `initial` - Quick initial assessment
- `deep_verification` - Thorough literature-based review
- `simulation` - Simulated experimental outcomes

**Behavior**:
1. Submits review task to Reflection Agent
2. Waits for completion (blocking operation)
3. Stores review in Context Memory
4. Updates hypothesis ELO score if tournament active
5. Returns review ID and summary

### Results Operations

#### co-scientist results export

Export research results in specified format.

**Signature**:
```bash
co-scientist results export <research-id> [OPTIONS]
```

**Options**:
```
<research-id>             Research project ID (required)
--format TEXT             Export format [default: markdown]
--output FILE             Output file path (default: stdout)
--top-n INTEGER           Include top N hypotheses [default: 10]
--template TEXT           Custom template file
--include-protocols       Include experimental protocols
```

**Export Formats**:
- `markdown` - Markdown document
- `json` - Structured JSON
- `yaml` - YAML format
- `pdf` - PDF report (requires LaTeX)
- `docx` - Word document
- `html` - HTML report
- `nih-aims` - NIH Specific Aims page (see spec 019)

**Behavior**:
1. Retrieves research results from Context Memory
2. Applies formatting per spec 019 (Output Formats)
3. Generates document with top hypotheses, reviews, protocols
4. Writes to file or stdout
5. Returns exit code based on success

**Example**:
```bash
# Export to markdown file
$ co-scientist results export res_abc123 --format markdown --output results.md

# Export to JSON (stdout, pipe to jq)
$ co-scientist results export res_abc123 --format json | jq '.top_hypotheses[0]'

# Generate NIH Specific Aims page
$ co-scientist results export res_abc123 --format nih-aims --output aims.pdf
```

## Output Formats

### Format Specifications

All commands support three primary output modes:

#### Text Format (Human-Readable)
- **Default** for interactive terminal usage
- Uses **Rich** library for colored, formatted output
- Tables with proper alignment
- Progress indicators for long operations
- Summary statistics and highlights

#### JSON Format (Machine-Readable)
- **Structured** data for programmatic consumption
- **jq-compatible** for command-line processing
- **AI assistant friendly** for Claude/GPT parsing
- Includes all fields (not just display fields)
- Supports field filtering with `--fields` flag

#### YAML Format (Configuration-Friendly)
- Human-readable structured format
- Useful for configuration files
- Easy to edit manually
- Compatible with YAML parsers

### Streaming Output

For long-running operations, commands support streaming:

```bash
$ co-scientist research start "goal" --stream
{"type": "started", "research_id": "res_abc123"}
{"type": "status", "message": "Generating hypotheses...", "progress": 0.1}
{"type": "hypothesis", "id": "hyp_abc", "summary": "..."}
{"type": "hypothesis", "id": "hyp_def", "summary": "..."}
{"type": "status", "message": "Running tournament...", "progress": 0.8}
{"type": "complete", "research_id": "res_abc123", "hypothesis_count": 47}
```

This enables:
- Real-time progress monitoring
- Incremental processing
- Early result consumption
- Better UX for slow operations

## Authentication

### Authentication Modes

#### Local Mode (Default)
For single-user, local-only usage:

```bash
$ co-scientist login --local
Username: scientist@university.edu
Password: ********
✓ Logged in locally

# Credentials stored in ~/.co-scientist/.token (mode 0600)
# Uses system keyring when available
```

**Security**:
- Password hashed with bcrypt
- Token stored in user's home directory
- File permissions: read/write for owner only
- Optional: Use system keychain (macOS/Linux/Windows)

#### OAuth 2.1 Mode
For multi-user, cloud-based usage:

```bash
$ co-scientist login --oauth
Opening browser for authentication...
[Browser opens to https://auth.co-scientist.ai]
✓ Authenticated successfully
Token expires: 2025-10-16 14:00:00
```

**OAuth Flow**:
1. Generates PKCE code verifier and challenge
2. Opens browser to authorization URL
3. User authenticates and authorizes
4. Receives authorization code
5. Exchanges code for access token (with PKCE verifier)
6. Stores access token and refresh token securely
7. Automatically refreshes when token expires

**Configuration**:
```yaml
# ~/.co-scientist/config.yaml
auth:
  mode: oauth  # or 'local'
  oauth:
    client_id: co-scientist-cli
    auth_url: https://auth.co-scientist.ai/authorize
    token_url: https://auth.co-scientist.ai/token
    scopes:
      - research:read
      - research:write
      - hypotheses:generate
```

### Logout

```bash
$ co-scientist logout
✓ Logged out successfully
# Clears stored tokens
```

## Configuration Management

### Configuration File

Located at `~/.co-scientist/config.yaml`:

```yaml
# API Configuration
api:
  base_url: https://api.co-scientist.ai
  timeout: 120  # seconds

# Authentication
auth:
  mode: local  # or 'oauth'
  client_id: co-scientist-cli

# LLM Provider
llm:
  provider: argo
  default_model: o3
  base_url: http://localhost:8000/v1  # for local development

# Output Preferences
output:
  default_format: text  # text, json, yaml
  color: auto  # auto, always, never
  pager: auto  # Use pager for long output (less, more)
  table_style: simple  # simple, grid, fancy_grid

# Research Defaults
research:
  default_hypothesis_count: 20
  default_generation_method: literature_based
  default_evolution_strategy: refine

# Logging
logging:
  level: INFO  # DEBUG, INFO, WARNING, ERROR
  file: ~/.co-scientist/cli.log
```

### Configuration Commands

```bash
# Get single value
$ co-scientist config get output.default_format
text

# Set single value
$ co-scientist config set output.default_format json
✓ Configuration updated

# List all configuration
$ co-scientist config list
api.base_url=https://api.co-scientist.ai
api.timeout=120
auth.mode=local
output.default_format=json
...
```

## Shell Completion

### Installation

```bash
# Bash
$ co-scientist --install-completion bash
Completion installed to ~/.bashrc
Please restart your shell or run: source ~/.bashrc

# Zsh
$ co-scientist --install-completion zsh
Completion installed to ~/.zshrc
Please restart your shell or run: source ~/.zshrc

# Fish
$ co-scientist --install-completion fish
Completion installed to ~/.config/fish/completions/
```

### Completion Features

- **Command completion**: Tab-completes all commands and subcommands
- **Option completion**: Tab-completes flags and options
- **Dynamic value completion**: Tab-completes research IDs, hypothesis IDs from Context Memory
- **File path completion**: Tab-completes file paths for `--output`, `--config`
- **Help text**: Shows option descriptions during completion

**Example**:
```bash
$ co-scientist research <TAB>
start   status   list   pause   resume   export

$ co-scientist hypotheses show <TAB>
hyp_abc   hyp_def   hyp_ghi   # (dynamically loaded from Context Memory)

$ co-scientist research start --<TAB>
--domain   --count   --method   --timeout   --format   --config
```

## Error Handling

### Exit Codes

Following standard Unix conventions:

```
0   - Success
1   - General error (resource not found, invalid operation)
2   - Misuse of command (invalid arguments, wrong number of parameters)
64  - Input data error (validation failed, unsafe research goal)
65  - Input file missing (config file, template file not found)
70  - Internal error (system failure, LLM unavailable, database error)
130 - Interrupted by user (Ctrl+C)
```

### Error Messages

**Format**:
```bash
Error: <clear description of what went wrong>
Cause: <root cause if available>
Suggestion: <actionable suggestion for resolution>

Exit code: <code>
```

**Examples**:

```bash
$ co-scientist research start "short"
Error: Research goal too short (minimum 10 characters)
Suggestion: Provide a more detailed research objective
Example: "Find novel therapeutic targets for liver fibrosis"

Exit code: 64
```

```bash
$ co-scientist hypotheses show hyp_invalid
Error: Hypothesis not found: hyp_invalid
Suggestion: Use 'co-scientist hypotheses list' to see available hypotheses

Exit code: 1
```

```bash
$ co-scientist research start "valid goal"
Error: Failed to connect to LLM provider
Cause: Network timeout after 30 seconds
Suggestion: Check your internet connection or configure a local LLM provider
See: https://docs.co-scientist.ai/setup/local-llm

Exit code: 70
```

### Error Handling for Scripting

Scripts can check exit codes:

```bash
#!/bin/bash

if co-scientist research start "Find AML treatments" --format json > /tmp/research.json; then
    research_id=$(jq -r '.research_id' < /tmp/research.json)
    echo "Research started: $research_id"
else
    exit_code=$?
    echo "Failed to start research (exit code: $exit_code)"
    exit $exit_code
fi
```

## Integration with System Components

### Supervisor Agent Integration
```python
# CLI calls Supervisor Agent methods directly
from src.agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent(
    task_queue=task_queue,
    context_memory=context_memory,
    llm_provider=llm_provider
)

# CLI command implementation
async def start_research(goal: str, domain: str = None):
    # Create research configuration
    research_id = generate_research_id()

    # Store in Context Memory
    await context_memory.set(f"research:{research_id}:goal", goal)
    await context_memory.set(f"research:{research_id}:domain", domain)

    # Submit initial tasks via Supervisor
    await supervisor.create_task(
        agent_type="generation",
        priority=3,
        parameters={"research_id": research_id, "goal": goal}
    )

    return research_id
```

### Context Memory Integration
- CLI reads/writes directly to Context Memory
- No intermediate API layer
- Consistent state across CLI and other interfaces
- Supports local file-based or remote database storage

### Safety Framework Integration
- All research goals validated by Safety Framework (spec 020)
- Unsafe goals rejected with clear explanation
- Multi-layer safety checks applied
- Audit logging for all operations

## Performance Characteristics

### Response Times

Target response times for CLI operations:

- **Acknowledgment**: <1 second (start_research returns immediately)
- **Status queries**: <2 seconds (read from Context Memory)
- **List operations**: <3 seconds (for <100 items)
- **Synchronous operations**: Variable (evolve, review - depends on LLM)

### Optimization Strategies

- **Lazy loading**: Only fetch data when needed
- **Caching**: Cache Context Memory queries for repeated reads
- **Pagination**: Limit default result counts
- **Async operations**: Non-blocking for long tasks
- **Progress indicators**: Show activity during waits

## Testing Strategy

### Unit Tests
```python
# tests/unit/test_cli_commands.py
from typer.testing import CliRunner
from src.cli.main import app

runner = CliRunner()

def test_research_start_json_output():
    """Test research start with JSON output."""
    result = runner.invoke(app, [
        "research", "start",
        "Find AML treatments",
        "--domain", "oncology",
        "--format", "json"
    ])

    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert "research_id" in data
    assert data["goal"] == "Find AML treatments"
    assert data["domain"] == "oncology"

def test_research_start_invalid_goal():
    """Test research start with too-short goal."""
    result = runner.invoke(app, [
        "research", "start", "short"
    ])

    assert result.exit_code == 64
    assert "too short" in result.stdout.lower()
```

### Integration Tests
```python
@pytest.mark.integration
async def test_cli_full_workflow():
    """Test complete CLI workflow."""
    runner = CliRunner()

    # Start research
    result = runner.invoke(app, [
        "research", "start", "Test goal", "--format", "json"
    ])
    assert result.exit_code == 0
    research_id = json.loads(result.stdout)["research_id"]

    # Wait for hypotheses
    await asyncio.sleep(10)

    # List hypotheses
    result = runner.invoke(app, [
        "hypotheses", "list",
        "--research-id", research_id,
        "--format", "json"
    ])
    assert result.exit_code == 0
    hypotheses = json.loads(result.stdout)
    assert len(hypotheses) > 0
```

## Example Usage Scenarios

### Scenario 1: Automated Research Pipeline

```bash
#!/bin/bash
# automated_research.sh

set -e  # Exit on error

# Start research
echo "Starting research..."
RESEARCH=$(co-scientist research start \
    "Find novel AML therapeutic targets" \
    --domain oncology \
    --count 50 \
    --format json)

RESEARCH_ID=$(echo "$RESEARCH" | jq -r '.research_id')
echo "Research ID: $RESEARCH_ID"

# Wait for completion
echo "Waiting for research to complete..."
while true; do
    STATUS=$(co-scientist research status "$RESEARCH_ID" --format json)
    PROGRESS=$(echo "$STATUS" | jq -r '.progress')

    echo "Progress: $(echo "$PROGRESS * 100" | bc)%"

    if (( $(echo "$PROGRESS >= 1.0" | bc -l) )); then
        break
    fi

    sleep 60  # Check every minute
done

# Export results
echo "Exporting results..."
co-scientist results export "$RESEARCH_ID" \
    --format nih-aims \
    --output "aims_${RESEARCH_ID}.pdf"

echo "Research complete! Results saved to aims_${RESEARCH_ID}.pdf"
```

### Scenario 2: Hypothesis Analysis Pipeline

```bash
#!/bin/bash
# analyze_hypotheses.sh

RESEARCH_ID="$1"

# Get all high-ELO hypotheses
HIGH_ELO=$(co-scientist hypotheses list \
    --research-id "$RESEARCH_ID" \
    --min-elo 1400 \
    --format json)

# Extract IDs
HYP_IDS=$(echo "$HIGH_ELO" | jq -r '.[].id')

# Evolve each hypothesis
for HYP_ID in $HYP_IDS; do
    echo "Evolving $HYP_ID..."
    co-scientist hypotheses evolve "$HYP_ID" \
        --strategy refine \
        --format json >> evolved_hypotheses.json
done

echo "Evolved hypotheses saved to evolved_hypotheses.json"
```

### Scenario 3: Daily Research Report

```bash
#!/bin/bash
# daily_report.sh

# Get all active research projects
PROJECTS=$(co-scientist research list --status active --format json)

# Generate report
echo "# Daily Research Report - $(date)" > daily_report.md
echo "" >> daily_report.md

# For each project
echo "$PROJECTS" | jq -c '.[]' | while read -r PROJECT; do
    PROJECT_ID=$(echo "$PROJECT" | jq -r '.id')
    PROJECT_GOAL=$(echo "$PROJECT" | jq -r '.goal')

    echo "## $PROJECT_GOAL" >> daily_report.md
    echo "" >> daily_report.md

    # Get status
    STATUS=$(co-scientist research status "$PROJECT_ID" --format json)

    echo "- Progress: $(echo "$STATUS" | jq -r '.progress * 100')%" >> daily_report.md
    echo "- Hypotheses: $(echo "$STATUS" | jq -r '.hypotheses_generated')" >> daily_report.md
    echo "" >> daily_report.md

    # Get top 3 hypotheses
    echo "### Top Hypotheses" >> daily_report.md
    co-scientist hypotheses list \
        --research-id "$PROJECT_ID" \
        --limit 3 \
        --format json | \
        jq -r '.[] | "- **\(.summary)** (ELO: \(.elo_score))"' >> daily_report.md

    echo "" >> daily_report.md
done

echo "Report saved to daily_report.md"
```

## Alignment with Core Principles

### Expert-in-the-Loop (spec 002)
- CLI provides full transparency into system operations
- Expert can intervene at any point
- All decisions traceable through audit logs
- Manual hypothesis submission supported

### Safety Framework (spec 020)
- Research goals validated before processing
- Unsafe hypotheses clearly marked
- Safety overrides available to experts
- All safety decisions logged

### Scientific Success Criteria (spec 002)
- Outputs include quality metrics (ELO, novelty, etc.)
- Filtering by quality thresholds supported
- Experimental protocols included in exports
- Citations and evidence preserved

### Transparency and Explainability (spec 002)
- All operations logged
- Decision reasoning available in verbose mode
- State always queryable
- Audit trail complete

## Future Enhancements

### Planned Features
- **Watch mode improvements**: Real-time updates with terminal UI (like k9s)
- **Plugin system**: Custom commands and extensions
- **Better diff support**: Compare hypotheses, show evolution changes
- **Batch operations**: Process multiple research projects in parallel
- **Tab completion enhancements**: Context-aware suggestions
- **Vim/Emacs integration**: Edit hypotheses in preferred editor

### Compatibility Commitments
- **Semantic versioning**: Breaking changes only in major versions
- **Deprecation policy**: 6-month warning before removal
- **Config migration**: Automatic migration for minor/patch versions
- **Backward compatibility**: Old scripts continue working

This CLI specification provides a comprehensive, modern command-line interface for the AI Co-Scientist system, enabling expert users to automate, script, and integrate the system into their research workflows while maintaining full alignment with the system's core principles and existing components.
