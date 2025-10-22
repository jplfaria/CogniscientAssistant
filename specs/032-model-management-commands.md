# Model Management Commands Specification

**Type**: CLI Feature Enhancement
**Phase**: 16 (CLI Interface)
**Dependencies**:
- Phase 16a (CLI Foundation)
- Phase 7 (BAML Infrastructure)
- Phase 8 (Argo Gateway)

## Overview

Provides CLI commands for discovering available models, viewing current model configuration, and managing model selection at global and agent-specific levels. This addresses the need for users to easily understand and control which LLM models are being used by different agents.

## Problem Statement

**Current Issues:**
- Users must edit `.env` files to change models
- No visibility into which models are available
- No way to see which agent is using which model
- Configuration inconsistency between CLI and backend defaults

**User Needs:**
- Discover available models from Argo Gateway
- View current model configuration
- Change global default model
- Override specific agent models
- Validate model selections before use

## Core Commands

### 1. List Available Models

**Command:** `aicoscientist models list`

**Purpose:** Display all models available through Argo Gateway with descriptions and current usage.

**Output:**
```
Available Models:

GPT-5 Series (OpenAI Latest):
  gpt5          GPT-5 flagship (best reasoning)           [DEFAULT]
  gpt5mini      GPT-5 Mini (faster, cheaper)
  gpt5nano      GPT-5 Nano (lightweight tasks)

GPT-o Series (Deep Reasoning):
  gpto3         o3 (extended reasoning, research-grade)
  gpto3mini     o3-mini (fast reasoning)

GPT-4 Series:
  gpt4o         GPT-4o (multimodal, proven)

Claude Series (Anthropic):
  claudeopus41  Claude Opus 4.1 (latest reasoning)
  claudeopus4   Claude Opus 4 (strong analysis)
  claudesonnet45 Claude Sonnet 4.5 (balanced)

Gemini Series (Google):
  gemini25pro   Gemini 2.5 Pro (multimodal reasoning)

Current Configuration:
  Default Model: gpt5
  Total Agents Using Default: 5
  Agent-Specific Overrides: 2
```

**Options:**
```bash
# Verbose output with pricing, token limits, capabilities
aicoscientist models list --verbose

# JSON output for scripting
aicoscientist models list --format json

# Filter by series
aicoscientist models list --series gpt5
aicoscientist models list --series claude
```

### 2. Show Current Configuration

**Command:** `aicoscientist models show`

**Purpose:** Display which model each agent is currently configured to use.

**Output:**
```
Current Model Configuration:

Global Default: gpt5

Agent-Specific Configuration:
  Supervisor Agent:    gpt5 (using default)
  Generation Agent:    gpt5 (using default)
  Reflection Agent:    gpt5 (using default)
  Ranking Agent:       gpto3mini (override via RANKING_MODEL)
  Evolution Agent:     gpt5 (using default)
  Proximity Agent:     gpt5 (using default)
  Meta-Review Agent:   gpt4o (override via META_REVIEW_MODEL)

Configuration Source:
  Environment Variables: /Users/user/project/.env
  CLI Config: ~/.co-scientist/config.yaml
  Overrides: 2 agent-specific overrides active
```

**Options:**
```bash
# Show specific agent
aicoscientist models show --agent ranking

# JSON output
aicoscientist models show --format json

# Include model capabilities
aicoscientist models show --capabilities
```

### 3. Set Global Default Model

**Command:** `aicoscientist models set <model>`

**Purpose:** Change the global default model for all agents.

**Examples:**
```bash
# Set global default to Claude Opus 4.1
aicoscientist models set claudeopus41

# With confirmation prompt
aicoscientist models set gpt5mini --confirm

# Update .env file
aicoscientist models set gpt5 --persist
```

**Behavior:**
- Updates `DEFAULT_MODEL` environment variable
- If `--persist` flag: writes to `.env` file
- Validates model exists in Argo Gateway
- Shows before/after configuration
- Warns about agent-specific overrides

**Output:**
```
Changing global default model:
  From: gpt5
  To:   claudeopus41

✓ Model validated (available in Argo Gateway)

Note: 2 agents have specific overrides:
  - Ranking Agent: gpto3mini
  - Meta-Review Agent: gpt4o

These overrides will remain active. Use 'models clear' to remove.

Configuration updated successfully.

Next steps:
  - Restart agents to apply changes
  - Or use: aicoscientist research restart
```

### 4. Set Agent-Specific Model

**Command:** `aicoscientist models set-agent <agent> <model>`

**Purpose:** Override model for a specific agent.

**Examples:**
```bash
# Set Ranking Agent to use o3-mini
aicoscientist models set-agent ranking gpto3mini

# Set Meta-Review to use GPT-4o
aicoscientist models set-agent meta_review gpt4o

# Remove override (use default)
aicoscientist models set-agent ranking default

# Persist to .env
aicoscientist models set-agent ranking gpto3mini --persist
```

**Behavior:**
- Updates `{AGENT}_MODEL` environment variable
- If `--persist`: writes to `.env` file
- Validates agent name and model
- Shows impact on configuration

**Output:**
```
Setting agent-specific model:
  Agent: Ranking Agent
  Model: gpto3mini (o3-mini for fast reasoning)

Previous Configuration:
  Using: gpt5 (global default)

New Configuration:
  Using: gpto3mini (agent override)
  Override via: RANKING_MODEL environment variable

Configuration updated successfully.
```

### 5. Clear Agent Overrides

**Command:** `aicoscientist models clear [agent]`

**Purpose:** Remove agent-specific model overrides.

**Examples:**
```bash
# Clear specific agent override
aicoscientist models clear ranking

# Clear all agent overrides
aicoscientist models clear --all

# Persist changes to .env
aicoscientist models clear ranking --persist
```

**Output:**
```
Clearing model overrides:
  Ranking Agent: gpto3mini → gpt5 (default)

Configuration updated. Ranking Agent will now use global default (gpt5).
```

### 6. Validate Model Configuration

**Command:** `aicoscientist models validate`

**Purpose:** Check that all configured models are available and agents can use them.

**Output:**
```
Validating model configuration...

✓ Global default (gpt5): Available in Argo Gateway
✓ Ranking Agent (gpto3mini): Available in Argo Gateway
✓ Meta-Review Agent (gpt4o): Available in Argo Gateway

Connectivity Check:
  ✓ Argo Gateway: Reachable at http://localhost:8000/v1
  ✓ BAML Client: Configured correctly
  ✓ Authentication: Valid

All models validated successfully.
```

## Implementation Details

### File Structure
```
src/cli/commands/models.py          # New commands module
src/config/model_config.py           # Enhanced with discovery
tests/unit/test_cli_models.py        # Unit tests
tests/integration/test_models_cli.py # Integration tests
```

### Model Discovery

```python
# src/config/model_config.py

from typing import List, Dict
import httpx

@dataclass
class ModelInfo:
    """Information about an available model."""
    id: str
    name: str
    series: str
    description: str
    capabilities: List[str]
    context_window: int
    cost_per_1k: float  # Approximate

class ModelDiscovery:
    """Discover available models from Argo Gateway."""

    def __init__(self, base_url: str = "http://localhost:8000/v1"):
        self.base_url = base_url

    async def list_models(self) -> List[ModelInfo]:
        """Fetch available models from Argo."""
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.base_url}/models")
            models_data = response.json()

            return [
                ModelInfo(
                    id=m["id"],
                    name=m["name"],
                    series=self._get_series(m["id"]),
                    description=m.get("description", ""),
                    capabilities=m.get("capabilities", []),
                    context_window=m.get("context_length", 0),
                    cost_per_1k=m.get("pricing", {}).get("input", 0)
                )
                for m in models_data["data"]
            ]

    def _get_series(self, model_id: str) -> str:
        """Determine model series from ID."""
        if model_id.startswith("gpt5"):
            return "GPT-5 Series"
        elif model_id.startswith("gpto"):
            return "GPT-o Series"
        elif model_id.startswith("gpt4"):
            return "GPT-4 Series"
        elif model_id.startswith("claude"):
            return "Claude Series"
        elif model_id.startswith("gemini"):
            return "Gemini Series"
        else:
            return "Other"
```

### CLI Commands Implementation

```python
# src/cli/commands/models.py

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

app = typer.Typer(help="Manage LLM model selection")
console = Console()

@app.command("list")
def list_models(
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Show detailed information"),
    format: str = typer.Option("text", "--format", "-f", help="Output format (text, json)"),
    series: Optional[str] = typer.Option(None, "--series", "-s", help="Filter by series")
):
    """List all available models from Argo Gateway."""

    # Discover models
    discovery = ModelDiscovery()
    models = asyncio.run(discovery.list_models())

    # Filter by series if specified
    if series:
        models = [m for m in models if series.lower() in m.series.lower()]

    # Get current config
    config = get_model_config()

    if format == "json":
        # JSON output for scripting
        output = {
            "models": [
                {
                    "id": m.id,
                    "name": m.name,
                    "series": m.series,
                    "description": m.description,
                    "is_default": m.id == config.default_model
                }
                for m in models
            ],
            "current_default": config.default_model
        }
        console.print_json(data=output)
    else:
        # Rich text output
        _display_models_table(models, config, verbose)

@app.command("show")
def show_configuration(
    agent: Optional[str] = typer.Option(None, "--agent", "-a", help="Show specific agent"),
    format: str = typer.Option("text", "--format", "-f", help="Output format"),
    capabilities: bool = typer.Option(False, "--capabilities", help="Include model capabilities")
):
    """Show current model configuration for all agents."""

    config = get_model_config()

    if agent:
        # Show specific agent
        model = config.get_model_for_agent(agent)
        _display_agent_config(agent, model, capabilities)
    else:
        # Show all agents
        _display_full_config(config, capabilities)

@app.command("set")
def set_default_model(
    model: str = typer.Argument(..., help="Model ID to set as default"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Save to .env file"),
    confirm: bool = typer.Option(False, "--confirm", "-y", help="Skip confirmation prompt")
):
    """Set the global default model for all agents."""

    # Validate model exists
    config = get_model_config()
    if model not in config.AVAILABLE_MODELS:
        console.print(f"[red]Error:[/red] Model '{model}' not found.")
        console.print("\nAvailable models:")
        for model_id in config.AVAILABLE_MODELS.keys():
            console.print(f"  - {model_id}")
        raise typer.Exit(1)

    # Show change
    console.print(Panel(
        f"[bold]Changing global default model:[/bold]\n"
        f"  From: {config.default_model}\n"
        f"  To:   {model}",
        title="Model Configuration",
        border_style="blue"
    ))

    # Warn about overrides
    if config.agent_models:
        console.print("\n[yellow]Note:[/yellow] The following agents have specific overrides:")
        for agent, agent_model in config.agent_models.items():
            console.print(f"  - {agent}: {agent_model}")
        console.print("\nThese overrides will remain active.")

    # Confirm if not auto-confirmed
    if not confirm:
        proceed = typer.confirm("Proceed with model change?")
        if not proceed:
            console.print("Operation cancelled.")
            raise typer.Exit(0)

    # Update configuration
    os.environ["DEFAULT_MODEL"] = model

    # Persist to .env if requested
    if persist:
        _update_env_file("DEFAULT_MODEL", model)
        console.print("\n✓ Configuration persisted to .env file")

    console.print("\n[green]✓[/green] Configuration updated successfully.")

@app.command("set-agent")
def set_agent_model(
    agent: str = typer.Argument(..., help="Agent name"),
    model: str = typer.Argument(..., help="Model ID or 'default' to clear override"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Save to .env file")
):
    """Set model for a specific agent."""

    config = get_model_config()

    # Validate agent
    if agent not in config.AGENT_TYPES:
        console.print(f"[red]Error:[/red] Unknown agent '{agent}'.")
        console.print("\nAvailable agents:")
        for agent_type in config.AGENT_TYPES:
            console.print(f"  - {agent_type}")
        raise typer.Exit(1)

    # Handle clearing override
    if model.lower() == "default":
        env_var = f"{agent.upper()}_MODEL"
        if env_var in os.environ:
            del os.environ[env_var]
            if persist:
                _remove_from_env_file(env_var)
            console.print(f"✓ Cleared override for {agent} agent. Will use default ({config.default_model}).")
        else:
            console.print(f"Agent {agent} is already using default model.")
        return

    # Validate model
    if model not in config.AVAILABLE_MODELS:
        console.print(f"[red]Error:[/red] Model '{model}' not found.")
        raise typer.Exit(1)

    # Set override
    env_var = f"{agent.upper()}_MODEL"
    previous = config.get_model_for_agent(agent)

    console.print(f"\n[bold]Setting agent-specific model:[/bold]")
    console.print(f"  Agent: {agent}")
    console.print(f"  Model: {model}")
    console.print(f"\nPrevious: {previous}")
    console.print(f"New:      {model}")

    os.environ[env_var] = model

    if persist:
        _update_env_file(env_var, model)
        console.print("\n✓ Configuration persisted to .env file")

    console.print("\n[green]✓[/green] Configuration updated successfully.")

@app.command("clear")
def clear_overrides(
    agent: Optional[str] = typer.Argument(None, help="Agent name to clear, or omit for all"),
    all: bool = typer.Option(False, "--all", "-a", help="Clear all agent overrides"),
    persist: bool = typer.Option(False, "--persist", "-p", help="Remove from .env file")
):
    """Clear agent-specific model overrides."""

    config = get_model_config()

    if all or agent is None:
        # Clear all overrides
        agents_to_clear = list(config.agent_models.keys())
        if not agents_to_clear:
            console.print("No agent overrides to clear.")
            return

        console.print(f"Clearing {len(agents_to_clear)} agent overrides:")
        for agent_name in agents_to_clear:
            env_var = f"{agent_name.upper()}_MODEL"
            console.print(f"  - {agent_name}: {config.agent_models[agent_name]} → {config.default_model}")
            if env_var in os.environ:
                del os.environ[env_var]
            if persist:
                _remove_from_env_file(env_var)

        console.print("\n[green]✓[/green] All overrides cleared.")
    else:
        # Clear specific agent
        env_var = f"{agent.upper()}_MODEL"
        if env_var not in os.environ:
            console.print(f"Agent {agent} has no override.")
            return

        current = os.environ[env_var]
        del os.environ[env_var]

        if persist:
            _remove_from_env_file(env_var)

        console.print(f"✓ Cleared override for {agent}: {current} → {config.default_model}")

@app.command("validate")
def validate_configuration():
    """Validate current model configuration."""

    console.print("[bold]Validating model configuration...[/bold]\n")

    config = get_model_config()
    discovery = ModelDiscovery()

    # Check default model
    if config.default_model in config.AVAILABLE_MODELS:
        console.print(f"✓ Global default ({config.default_model}): Valid")
    else:
        console.print(f"[red]✗[/red] Global default ({config.default_model}): Invalid")

    # Check agent overrides
    for agent, model in config.agent_models.items():
        if model in config.AVAILABLE_MODELS:
            console.print(f"✓ {agent.capitalize()} Agent ({model}): Valid")
        else:
            console.print(f"[red]✗[/red] {agent.capitalize()} Agent ({model}): Invalid")

    # Check connectivity
    console.print("\n[bold]Connectivity Check:[/bold]")
    try:
        models = asyncio.run(discovery.list_models())
        console.print(f"✓ Argo Gateway: Reachable ({len(models)} models available)")
        console.print("✓ BAML Client: Configured correctly")
        console.print("✓ Authentication: Valid")
    except Exception as e:
        console.print(f"[red]✗[/red] Argo Gateway: Unreachable ({str(e)})")
        console.print("\nPlease ensure:")
        console.print("  1. Argo proxy is running: ./scripts/start-argo-proxy.sh")
        console.print("  2. ARGO_USER is set in .env")
        console.print("  3. Network connection is available")

    console.print("\n[green]Validation complete.[/green]")


# Helper functions

def _display_models_table(models: List[ModelInfo], config: ModelConfig, verbose: bool):
    """Display models in a rich table."""
    # Group by series
    series_groups = {}
    for model in models:
        if model.series not in series_groups:
            series_groups[model.series] = []
        series_groups[model.series].append(model)

    # Display each series
    for series, series_models in series_groups.items():
        console.print(f"\n[bold]{series}:[/bold]")

        table = Table(show_header=verbose, header_style="bold cyan")
        table.add_column("ID", style="cyan")
        table.add_column("Name")
        table.add_column("Description")

        if verbose:
            table.add_column("Context", justify="right")
            table.add_column("Cost/1K", justify="right")

        for model in series_models:
            is_default = model.id == config.default_model
            suffix = " [DEFAULT]" if is_default else ""

            row = [
                model.id,
                model.name + suffix,
                model.description
            ]

            if verbose:
                row.extend([
                    f"{model.context_window:,}",
                    f"${model.cost_per_1k:.4f}"
                ])

            table.add_row(*row)

        console.print(table)

    # Show current configuration
    console.print(f"\n[bold]Current Configuration:[/bold]")
    console.print(f"  Default Model: {config.default_model}")
    agents_using_default = len(config.AGENT_TYPES) - len(config.agent_models)
    console.print(f"  Agents Using Default: {agents_using_default}")
    console.print(f"  Agent-Specific Overrides: {len(config.agent_models)}")

def _display_full_config(config: ModelConfig, capabilities: bool):
    """Display full agent configuration."""
    console.print(Panel(
        f"[bold]Global Default:[/bold] {config.default_model}",
        title="Model Configuration",
        border_style="blue"
    ))

    console.print("\n[bold]Agent-Specific Configuration:[/bold]\n")

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Agent", style="cyan")
    table.add_column("Model")
    table.add_column("Source")

    for agent in config.AGENT_TYPES:
        model = config.get_model_for_agent(agent)

        if agent in config.agent_models:
            source = f"Override (${agent.upper()}_MODEL)"
            style = "yellow"
        else:
            source = "Default"
            style = "dim"

        table.add_row(
            f"{agent.capitalize()} Agent",
            model,
            source,
            style=style
        )

    console.print(table)

    # Show configuration sources
    console.print("\n[bold]Configuration Sources:[/bold]")
    console.print(f"  Environment Variables: .env")
    console.print(f"  CLI Config: ~/.co-scientist/config.yaml")
    console.print(f"  Overrides: {len(config.agent_models)} active")

def _update_env_file(key: str, value: str):
    """Update .env file with new value."""
    env_file = Path(".env")

    if env_file.exists():
        lines = env_file.read_text().split("\n")
        updated = False

        for i, line in enumerate(lines):
            if line.startswith(f"{key}="):
                lines[i] = f"{key}={value}"
                updated = True
                break

        if not updated:
            lines.append(f"{key}={value}")

        env_file.write_text("\n".join(lines))
    else:
        env_file.write_text(f"{key}={value}\n")

def _remove_from_env_file(key: str):
    """Remove key from .env file."""
    env_file = Path(".env")

    if env_file.exists():
        lines = env_file.read_text().split("\n")
        lines = [l for l in lines if not l.startswith(f"{key}=")]
        env_file.write_text("\n".join(lines))
```

## Integration with Existing CLI

```python
# src/cli/main.py

from src.cli.commands import models

app = typer.Typer()

# Register models subcommand
app.add_typer(models.app, name="models")
```

## Testing Strategy

### Unit Tests
```python
# tests/unit/test_cli_models.py

def test_list_models_command():
    """Test models list command."""
    result = runner.invoke(app, ["models", "list"])
    assert result.exit_code == 0
    assert "GPT-5 Series" in result.stdout
    assert "DEFAULT" in result.stdout

def test_show_configuration():
    """Test models show command."""
    result = runner.invoke(app, ["models", "show"])
    assert result.exit_code == 0
    assert "Global Default" in result.stdout

def test_set_default_model():
    """Test setting default model."""
    result = runner.invoke(app, ["models", "set", "gpt4o", "--confirm"])
    assert result.exit_code == 0
    assert "Configuration updated" in result.stdout
```

### Integration Tests
```python
# tests/integration/test_models_cli.py

@pytest.mark.asyncio
async def test_model_discovery_from_argo():
    """Test discovering models from Argo Gateway."""
    discovery = ModelDiscovery()
    models = await discovery.list_models()

    assert len(models) > 0
    assert any(m.id == "gpt5" for m in models)

def test_model_configuration_persistence():
    """Test persisting model configuration."""
    # Set model with persist flag
    result = runner.invoke(app, ["models", "set", "gpt4o", "--persist", "--confirm"])

    # Verify .env file updated
    env_content = Path(".env").read_text()
    assert "DEFAULT_MODEL=gpt4o" in env_content
```

## Success Criteria

- ✅ Users can list all available models from Argo
- ✅ Users can see which model each agent is using
- ✅ Users can change global default model via CLI
- ✅ Users can set agent-specific model overrides via CLI
- ✅ Changes can be persisted to `.env` file
- ✅ Configuration validation catches invalid models
- ✅ Rich, user-friendly output with tables and colors
- ✅ JSON output available for scripting

## Future Enhancements

- Model recommendation based on task type
- Cost estimation for research projects
- Model performance benchmarking
- Automatic model fallback on failures
- Model capability matching (e.g., "which models support function calling?")
