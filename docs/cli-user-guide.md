# AI Co-Scientist CLI User Guide

**Version**: 1.0.0
**Last Updated**: October 2025

## Table of Contents

1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Authentication](#authentication)
4. [Quick Start](#quick-start)
5. [Command Reference](#command-reference)
6. [Configuration](#configuration)
7. [Output Formats](#output-formats)
8. [Workflow Examples](#workflow-examples)
9. [Troubleshooting](#troubleshooting)

## Introduction

The AI Co-Scientist CLI is a command-line interface for conducting AI-powered scientific research. It enables researchers to:

- Start and manage research projects
- Generate novel scientific hypotheses
- Review and rank hypotheses
- Evolve promising ideas
- Export results in multiple formats

### Who Should Use the CLI?

The CLI is optimized for:

- **Expert developers** familiar with command-line tools
- **Researchers** who want to automate research workflows
- **System integrators** building custom pipelines
- **CI/CD environments** requiring programmatic access

### Design Principles

- **Expert-first**: Designed for terminal power users
- **LLM-friendly**: Structured output (JSON, YAML) for AI assistants
- **Automation-ready**: Proper exit codes and scriptable commands
- **Modern conventions**: Follows patterns from `gh`, `kubectl`, `terraform`

## Installation

### PyPI Package (Recommended)

```bash
pip install co-scientist
```

### Homebrew (macOS/Linux)

```bash
brew install co-scientist
```

### From Source

```bash
git clone https://github.com/co-scientist/co-scientist.git
cd co-scientist
pip install -e .
```

### Verify Installation

```bash
co-scientist --version
# Output: co-scientist version 1.0.0
```

### Shell Completion

Enable tab completion for your shell:

```bash
# Bash
co-scientist --install-completion bash

# Zsh
co-scientist --install-completion zsh

# Fish
co-scientist --install-completion fish
```

Restart your shell or run `source ~/.bashrc` (or equivalent).

## Authentication

The CLI supports two authentication modes:

### Local Mode (Single-User)

For local development and single-user deployments:

```bash
co-scientist login --local
# Username: scientist@university.edu
# Password: ********
# ✓ Logged in locally
```

**Security Features**:
- Passwords hashed with bcrypt
- Tokens stored in `~/.co-scientist/.token` (mode 0600)
- Optional system keychain integration

### OAuth 2.1 Mode (Multi-User)

For cloud deployments and team environments:

```bash
co-scientist login --oauth
# Opening browser for authentication...
# [Browser opens to https://auth.co-scientist.ai]
# ✓ Authenticated successfully
# Token expires: 2025-10-16 14:00:00
```

**OAuth Flow**:
1. Generates PKCE code verifier and challenge
2. Opens browser for authorization
3. Exchanges code for access token
4. Stores tokens securely with automatic refresh

### Logout

```bash
co-scientist logout
# ✓ Logged out successfully
```

## Quick Start

### Start Your First Research Project

```bash
# Start research with natural language goal
co-scientist research start "Find novel therapeutic targets for liver fibrosis"

# Output:
# ✓ Research started
#   ID: res_abc123
#   Status: initializing
#   Estimated time: 2.5 hours
```

### Check Status

```bash
co-scientist research status res_abc123

# Output:
# Research: Find novel therapeutic targets for liver fibrosis
# Status: active
# Progress: 67% complete
#
# Hypotheses:
#   Generated: 47
#   Reviewed: 35
#
# Top Hypothesis:
#   Summary: Target KDM4A demethylase to reverse stellate cell activation
#   ELO: 1432
```

### List Hypotheses

```bash
co-scientist hypotheses list --research-id res_abc123

# Output (table format):
# ID          SUMMARY                                         ELO    STATUS
# hyp_abc     Target KDM4A demethylase                       1432   reviewed
# hyp_def     Inhibit DNMT3B methylation                     1398   reviewed
# hyp_ghi     Block TGF-β signaling pathway                  1365   pending
```

### Export Results

```bash
co-scientist results export res_abc123 --format markdown --output results.md
# ✓ Results exported to results.md
```

## Command Reference

### Research Management

#### `co-scientist research start`

Start a new research project.

**Syntax**:
```bash
co-scientist research start <goal> [OPTIONS]
```

**Options**:
- `<goal>` - Research objective (required)
- `--domain TEXT` - Scientific domain (biology, chemistry, physics, etc.)
- `--count INTEGER` - Number of hypotheses to generate [default: 20]
- `--method TEXT` - Generation method [default: literature_based]
- `--timeout INTEGER` - Maximum time in minutes
- `--format TEXT` - Output format (text, json, yaml) [default: text]
- `--config FILE` - Research configuration file

**Examples**:

```bash
# Basic usage
co-scientist research start "Find treatments for AML"

# With domain and count
co-scientist research start "Find treatments for AML" \
  --domain oncology \
  --count 50

# JSON output for scripting
co-scientist research start "Find treatments for AML" \
  --format json
```

**Exit Codes**:
- `0` - Success
- `64` - Invalid research goal (too short, unsafe)
- `70` - Internal error (system unavailable)

---

#### `co-scientist research status`

Get current status of a research project.

**Syntax**:
```bash
co-scientist research status <research-id> [OPTIONS]
```

**Options**:
- `<research-id>` - Research project ID (required)
- `--format TEXT` - Output format (text, json, yaml) [default: text]
- `--watch` - Continuously update status (Ctrl+C to stop)
- `--interval INTEGER` - Update interval in seconds [default: 5]

**Examples**:

```bash
# Get status once
co-scientist research status res_abc123

# Watch mode (continuous updates)
co-scientist research status res_abc123 --watch

# JSON output
co-scientist research status res_abc123 --format json
```

---

#### `co-scientist research list`

List all research projects.

**Syntax**:
```bash
co-scientist research list [OPTIONS]
```

**Options**:
- `--status TEXT` - Filter by status (active, completed, paused)
- `--limit INTEGER` - Maximum results [default: 20]
- `--format TEXT` - Output format (text, json, yaml, table) [default: table]

**Examples**:

```bash
# List all active projects
co-scientist research list --status active

# List with JSON output
co-scientist research list --format json
```

---

#### `co-scientist research pause`

Pause an active research project.

**Syntax**:
```bash
co-scientist research pause <research-id>
```

---

#### `co-scientist research resume`

Resume a paused research project.

**Syntax**:
```bash
co-scientist research resume <research-id>
```

---

### Hypothesis Operations

#### `co-scientist hypotheses list`

List hypotheses for a research project.

**Syntax**:
```bash
co-scientist hypotheses list [OPTIONS]
```

**Options**:
- `--research-id TEXT` - Filter by research project (required)
- `--status TEXT` - Filter by status (pending, reviewed, evolved)
- `--min-elo FLOAT` - Minimum ELO score
- `--limit INTEGER` - Maximum results [default: 50]
- `--format TEXT` - Output format (text, json, yaml, table) [default: table]
- `--fields TEXT` - Comma-separated fields for JSON output
- `--sort-by TEXT` - Sort field (elo, created, status) [default: elo]

**Examples**:

```bash
# List all hypotheses
co-scientist hypotheses list --research-id res_abc123

# High-ELO hypotheses only
co-scientist hypotheses list --research-id res_abc123 --min-elo 1400

# JSON with specific fields
co-scientist hypotheses list \
  --research-id res_abc123 \
  --format json \
  --fields id,summary,elo_score
```

---

#### `co-scientist hypotheses show`

Show detailed information about a hypothesis.

**Syntax**:
```bash
co-scientist hypotheses show <hypothesis-id> [OPTIONS]
```

**Options**:
- `<hypothesis-id>` - Hypothesis ID (required)
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Examples**:

```bash
# Show hypothesis details
co-scientist hypotheses show hyp_abc123

# JSON output
co-scientist hypotheses show hyp_abc123 --format json
```

---

#### `co-scientist hypotheses generate`

Generate new hypotheses for a research project.

**Syntax**:
```bash
co-scientist hypotheses generate [OPTIONS]
```

**Options**:
- `--research-id TEXT` - Research project ID (required)
- `--count INTEGER` - Number to generate [default: 10, max: 50]
- `--method TEXT` - Generation method [default: literature_based]
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Generation Methods**:
- `literature_based` - Extract from scientific literature
- `debate` - Generate through simulated expert debate
- `assumptions` - Challenge existing assumptions
- `expansion` - Expand on existing high-scoring hypotheses

**Examples**:

```bash
# Generate 20 hypotheses using debate method
co-scientist hypotheses generate \
  --research-id res_abc123 \
  --count 20 \
  --method debate
```

---

#### `co-scientist hypotheses evolve`

Evolve an existing hypothesis.

**Syntax**:
```bash
co-scientist hypotheses evolve <hypothesis-id> [OPTIONS]
```

**Options**:
- `<hypothesis-id>` - Hypothesis to evolve (required)
- `--strategy TEXT` - Evolution strategy [default: refine]
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Evolution Strategies**:
- `refine` - Improve specificity and testability
- `combine` - Merge with complementary hypothesis
- `simplify` - Reduce complexity while preserving insight
- `paradigm_shift` - Challenge fundamental assumptions

**Examples**:

```bash
# Refine hypothesis
co-scientist hypotheses evolve hyp_abc123 --strategy refine

# Paradigm shift
co-scientist hypotheses evolve hyp_abc123 --strategy paradigm_shift
```

---

#### `co-scientist hypotheses add`

Add a custom hypothesis manually.

**Syntax**:
```bash
co-scientist hypotheses add [OPTIONS]
```

**Options**:
- `--research-id TEXT` - Research project ID (required)
- `--summary TEXT` - Hypothesis summary (required)
- `--rationale TEXT` - Scientific rationale
- `--protocol TEXT` - Experimental protocol
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Examples**:

```bash
# Interactive mode
co-scientist hypotheses add --research-id res_abc123
# ? Summary: Target protein X for disease Y
# ? Rationale: Based on recent findings...
# ? Protocol: Screen small molecules...

# Non-interactive
co-scientist hypotheses add \
  --research-id res_abc123 \
  --summary "Target protein X" \
  --rationale "Based on findings..." \
  --protocol "Screen molecules..."
```

---

### Review Operations

#### `co-scientist review create`

Create a review for a hypothesis.

**Syntax**:
```bash
co-scientist review create <hypothesis-id> [OPTIONS]
```

**Options**:
- `<hypothesis-id>` - Hypothesis to review (required)
- `--type TEXT` - Review type [default: initial]
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Review Types**:
- `initial` - Quick initial assessment
- `deep_verification` - Thorough literature-based review
- `simulation` - Simulated experimental outcomes

**Examples**:

```bash
# Quick review
co-scientist review create hyp_abc123

# Deep verification
co-scientist review create hyp_abc123 --type deep_verification
```

---

#### `co-scientist review show`

Show review details.

**Syntax**:
```bash
co-scientist review show <review-id> [OPTIONS]
```

---

#### `co-scientist review list`

List reviews for a hypothesis or research project.

**Syntax**:
```bash
co-scientist review list [OPTIONS]
```

**Options**:
- `--hypothesis-id TEXT` - Filter by hypothesis
- `--research-id TEXT` - Filter by research project
- `--type TEXT` - Filter by review type
- `--format TEXT` - Output format (text, json, yaml, table) [default: table]

---

### Ranking Operations

#### `co-scientist rank tournament`

Run a tournament to rank hypotheses.

**Syntax**:
```bash
co-scientist rank tournament <research-id> [OPTIONS]
```

**Options**:
- `<research-id>` - Research project ID (required)
- `--method TEXT` - Ranking method [default: tournament]
- `--format TEXT` - Output format (text, json, yaml) [default: text]

**Examples**:

```bash
# Run tournament
co-scientist rank tournament res_abc123

# Watch progress
co-scientist rank tournament res_abc123 --watch
```

---

### Results Operations

#### `co-scientist results summary`

Show research results summary.

**Syntax**:
```bash
co-scientist results summary <research-id> [OPTIONS]
```

**Options**:
- `<research-id>` - Research project ID (required)
- `--top-n INTEGER` - Include top N hypotheses [default: 10]
- `--format TEXT` - Output format (text, json, yaml) [default: text]

---

#### `co-scientist results export`

Export research results.

**Syntax**:
```bash
co-scientist results export <research-id> [OPTIONS]
```

**Options**:
- `<research-id>` - Research project ID (required)
- `--format TEXT` - Export format [default: markdown]
- `--output FILE` - Output file path (default: stdout)
- `--top-n INTEGER` - Include top N hypotheses [default: 10]
- `--template TEXT` - Custom template file
- `--include-protocols` - Include experimental protocols

**Export Formats**:
- `markdown` - Markdown document
- `json` - Structured JSON
- `yaml` - YAML format
- `pdf` - PDF report (requires LaTeX)
- `docx` - Word document
- `html` - HTML report
- `nih-aims` - NIH Specific Aims page

**Examples**:

```bash
# Export to markdown
co-scientist results export res_abc123 \
  --format markdown \
  --output results.md

# Export to PDF with protocols
co-scientist results export res_abc123 \
  --format pdf \
  --include-protocols \
  --output results.pdf

# NIH Specific Aims
co-scientist results export res_abc123 \
  --format nih-aims \
  --output aims.pdf
```

---

### Configuration Operations

#### `co-scientist config get`

Get a configuration value.

**Syntax**:
```bash
co-scientist config get <key>
```

**Examples**:

```bash
co-scientist config get output.default_format
# text
```

---

#### `co-scientist config set`

Set a configuration value.

**Syntax**:
```bash
co-scientist config set <key> <value>
```

**Examples**:

```bash
co-scientist config set output.default_format json
# ✓ Configuration updated
```

---

#### `co-scientist config list`

List all configuration.

**Syntax**:
```bash
co-scientist config list
```

---

## Configuration

### Configuration File

The CLI uses a YAML configuration file located at `~/.co-scientist/config.yaml`.

**Default Configuration**:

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

### Environment Variables

Configuration can be overridden with environment variables:

```bash
export CO_SCIENTIST_API_URL=https://api.example.com
export CO_SCIENTIST_API_TIMEOUT=300
export CO_SCIENTIST_DEFAULT_FORMAT=json
```

## Output Formats

### Text Format (Human-Readable)

Default for interactive terminal usage:
- Colored output with proper formatting
- Tables with alignment
- Progress indicators
- Summary statistics

**Example**:
```bash
co-scientist research status res_abc123
```

### JSON Format (Machine-Readable)

Structured data for programmatic consumption:
- All fields included
- jq-compatible
- AI assistant friendly

**Example**:
```bash
co-scientist research status res_abc123 --format json
```

### YAML Format

Human-readable structured format:
- Easy to edit manually
- Configuration-friendly

**Example**:
```bash
co-scientist research status res_abc123 --format yaml
```

### Field Selection (JSON)

Select specific fields for JSON output:

```bash
co-scientist hypotheses list \
  --research-id res_abc123 \
  --format json \
  --fields id,summary,elo_score
```

## Workflow Examples

### Example 1: Automated Research Pipeline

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

### Example 2: Hypothesis Analysis

```bash
#!/bin/bash
# analyze_hypotheses.sh

RESEARCH_ID="$1"

# Get high-ELO hypotheses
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

### Example 3: Daily Research Report

```bash
#!/bin/bash
# daily_report.sh

# Get all active projects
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

### Example 4: Using jq for Data Processing

```bash
# Get IDs of high-ELO hypotheses
co-scientist hypotheses list \
  --research-id res_abc123 \
  --format json | \
  jq '.[] | select(.elo_score > 1400) | .id'

# Count hypotheses by status
co-scientist hypotheses list \
  --research-id res_abc123 \
  --format json | \
  jq 'group_by(.status) | map({status: .[0].status, count: length})'

# Extract top 5 summaries
co-scientist hypotheses list \
  --research-id res_abc123 \
  --format json \
  --limit 5 | \
  jq -r '.[].summary'
```

## Troubleshooting

### Common Issues

#### Authentication Errors

**Problem**: `Error: Not authenticated`

**Solution**:
```bash
# Login first
co-scientist login --local
# or
co-scientist login --oauth
```

---

#### Research Not Found

**Problem**: `Error: Research not found: res_xyz`

**Solution**:
```bash
# List all research projects
co-scientist research list

# Use correct ID from list
```

---

#### Connection Timeout

**Problem**: `Error: Connection timeout after 30 seconds`

**Solution**:
```bash
# Increase timeout in config
co-scientist config set api.timeout 300

# Or check network connection
```

---

#### Invalid Research Goal

**Problem**: `Error: Research goal too short (minimum 10 characters)`

**Solution**:
```bash
# Provide more detailed goal
co-scientist research start "Find novel therapeutic targets for liver fibrosis with focus on epigenetic mechanisms"
```

---

### Exit Codes

- `0` - Success
- `1` - General error (resource not found)
- `2` - Misuse of command (invalid arguments)
- `64` - Input data error (validation failed)
- `65` - Input file missing
- `70` - Internal error (system failure)
- `130` - Interrupted by user (Ctrl+C)

### Debug Mode

Enable debug logging:

```bash
# Set log level in config
co-scientist config set logging.level DEBUG

# Or use environment variable
export CO_SCIENTIST_LOG_LEVEL=DEBUG
co-scientist research start "Test goal"
```

Check logs:
```bash
tail -f ~/.co-scientist/cli.log
```

### Getting Help

```bash
# General help
co-scientist --help

# Command-specific help
co-scientist research --help
co-scientist hypotheses list --help

# Show version
co-scientist --version
```

### Support

- **Documentation**: https://docs.co-scientist.ai
- **Issue Tracker**: https://github.com/co-scientist/co-scientist/issues
- **Discussions**: https://github.com/co-scientist/co-scientist/discussions
- **Email**: support@co-scientist.ai

## Best Practices

### 1. Use JSON for Scripting

Always use `--format json` when scripting to ensure consistent parsing:

```bash
RESULT=$(co-scientist research start "goal" --format json)
RESEARCH_ID=$(echo "$RESULT" | jq -r '.research_id')
```

### 2. Handle Exit Codes

Check exit codes in scripts:

```bash
if co-scientist research start "goal" --format json > result.json; then
    echo "Success"
else
    echo "Failed with exit code: $?"
    exit 1
fi
```

### 3. Use Configuration Files

Store common settings in config file instead of passing flags:

```bash
# Set once
co-scientist config set output.default_format json
co-scientist config set research.default_hypothesis_count 50

# Use without flags
co-scientist research start "goal"
```

### 4. Enable Shell Completion

Tab completion saves time:

```bash
co-scientist --install-completion bash
source ~/.bashrc
```

### 5. Version Control Results

Track results in version control:

```bash
# Export to markdown
co-scientist results export res_abc123 --format markdown --output results.md

# Commit
git add results.md
git commit -m "Add research results"
```

### 6. Use Watch Mode for Long Operations

Monitor progress in real-time:

```bash
co-scientist research status res_abc123 --watch
```

### 7. Combine with Other Tools

Integrate with existing workflows:

```bash
# Generate hypotheses and email results
co-scientist results export res_abc123 --format html | \
  mail -s "Research Results" researcher@university.edu

# Export to Google Docs
co-scientist results export res_abc123 --format docx --output results.docx
gdrive upload results.docx
```

## Next Steps

- Read the [MCP Integration Guide](./mcp-integration-guide.md) for AI assistant integration
- See [API Reference](./api-reference.md) for programmatic access
- Check [Examples Repository](https://github.com/co-scientist/examples) for more workflows

---

**Need Help?** Run `co-scientist --help` or visit https://docs.co-scientist.ai
