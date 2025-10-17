"""
Research Commands

CLI commands for research project management.
"""

import json
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table

from src.cli.main import app, GlobalConfig
from src.managers.research import ResearchManager
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.task_queue import TaskQueue
from src.llm.argo_provider import ArgoLLMProvider

# Create console for output
console = Console()

# Create research subcommand
research_app = typer.Typer(help="Research project management commands")
app.add_typer(research_app, name="research")


def get_research_manager() -> ResearchManager:
    """Create and return a ResearchManager instance."""
    # Initialize components
    context_memory = ContextMemory()
    task_queue = TaskQueue()
    llm_provider = ArgoLLMProvider()
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider,
    )

    return ResearchManager(
        context_memory=context_memory,
        supervisor=supervisor,
        task_queue=task_queue,
        llm_provider=llm_provider,
    )


@research_app.command(name="start")
def start_research(
    goal: str = typer.Argument(..., help="Research objective"),
    domain: Optional[str] = typer.Option(
        None, "--domain", help="Scientific domain (biology, chemistry, etc.)"
    ),
    count: int = typer.Option(
        20, "--count", help="Number of hypotheses to generate"
    ),
    method: str = typer.Option(
        "literature_based", "--method", help="Generation method"
    ),
    timeout: Optional[int] = typer.Option(
        None, "--timeout", help="Maximum time in minutes"
    ),
) -> None:
    """Start a new research project."""
    import asyncio

    # Validate goal length
    if len(goal) < 10:
        console.print(
            "[red]Error:[/red] Research goal too short (minimum 10 characters)"
        )
        console.print(
            "[yellow]Suggestion:[/yellow] Provide a more detailed research objective"
        )
        console.print(
            '[dim]Example: "Find novel therapeutic targets for liver fibrosis"[/dim]'
        )
        raise typer.Exit(code=64)  # Input data error

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Start research
        result = asyncio.run(
            manager.start_research(
                goal=goal,
                domain=domain,
                hypothesis_count=count,
                method=method,
                timeout_minutes=timeout,
            )
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            console.print(json.dumps(result))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"research_id: {result['research_id']}")
            console.print(f"status: {result['status']}")
            console.print(f"goal: {result['goal']}")
            if result.get("domain"):
                console.print(f"domain: {result['domain']}")
            console.print(f"estimated_time_hours: {result['estimated_time_hours']}")
        else:
            # Text format
            console.print("\n[green]✓[/green] Research started")
            console.print(f"  [bold]ID:[/bold] {result['research_id']}")
            console.print(f"  [bold]Status:[/bold] {result['status']}")
            if result.get("domain"):
                console.print(f"  [bold]Domain:[/bold] {result['domain']}")
            console.print(
                f"  [bold]Estimated time:[/bold] {result['estimated_time_hours']} hours\n"
            )

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)  # Input data error
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to start research")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)  # Internal error


@research_app.command(name="status")
def research_status(
    research_id: str = typer.Argument(..., help="Research project ID"),
    watch: bool = typer.Option(
        False, "--watch", help="Continuously update status (Ctrl+C to stop)"
    ),
    interval: int = typer.Option(5, "--interval", help="Update interval in seconds"),
) -> None:
    """Get current status of a research project."""
    import asyncio
    import time

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        if watch:
            # Watch mode
            try:
                while True:
                    result = asyncio.run(manager.get_status(research_id))

                    if not result:
                        console.print(
                            f"[red]Error:[/red] Research not found: {research_id}"
                        )
                        raise typer.Exit(code=1)

                    # Clear screen and display status
                    console.clear()
                    _display_status(result)

                    # Wait for interval
                    time.sleep(interval)
            except KeyboardInterrupt:
                console.print("\n[yellow]Watch stopped[/yellow]")
                raise typer.Exit(code=0)
        else:
            # Single status check
            result = asyncio.run(manager.get_status(research_id))

            if not result:
                console.print(f"[red]Error:[/red] Research not found: {research_id}")
                console.print(
                    "[yellow]Suggestion:[/yellow] Use 'co-scientist research list' to see available projects"
                )
                raise typer.Exit(code=1)

            _display_status(result)

    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to get research status")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


def _display_status(result: dict) -> None:
    """Display research status based on output format."""
    if GlobalConfig.output_format == "json":
        console.print(json.dumps(result))
    elif GlobalConfig.output_format == "yaml":
        for key, value in result.items():
            if isinstance(value, dict):
                console.print(f"{key}:")
                for k, v in value.items():
                    console.print(f"  {k}: {v}")
            else:
                console.print(f"{key}: {value}")
    else:
        # Text format
        console.print(f"\n[bold]Research:[/bold] {result['goal']}")
        console.print(f"[bold]Status:[/bold] {result['status']}")
        progress_pct = int(result['progress'] * 100)
        console.print(f"[bold]Progress:[/bold] {progress_pct}% complete\n")

        console.print("[bold]Hypotheses:[/bold]")
        console.print(f"  Generated: {result['hypotheses_generated']}")
        console.print(f"  Reviewed: {result['hypotheses_reviewed']}")
        console.print(f"  In tournament: {result['hypotheses_in_tournament']}\n")

        if result.get("top_hypothesis"):
            console.print("[bold]Top Hypothesis:[/bold]")
            console.print(f"  ID: {result['top_hypothesis']['id']}")
            console.print(f"  Summary: {result['top_hypothesis']['summary']}")
            console.print(f"  ELO: {result['top_hypothesis']['elo_score']}")
            console.print(f"  Status: {result['top_hypothesis']['status']}\n")

        console.print(f"[dim]Last Update: {result.get('last_update', 'Unknown')}[/dim]")
        if result.get("estimated_completion_minutes"):
            console.print(
                f"[dim]Estimated Completion: {result['estimated_completion_minutes']} minutes[/dim]\n"
            )


@research_app.command(name="list")
def list_research(
    status: Optional[str] = typer.Option(
        None, "--status", help="Filter by status (active, completed, etc.)"
    ),
    limit: int = typer.Option(50, "--limit", help="Maximum results"),
) -> None:
    """List all research projects."""
    import asyncio

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Get research list
        results = asyncio.run(manager.list_research(status=status, limit=limit))

        # Output based on format
        if GlobalConfig.output_format == "json":
            console.print(json.dumps(results))
        elif GlobalConfig.output_format == "yaml":
            for result in results:
                console.print(f"- research_id: {result['research_id']}")
                console.print(f"  goal: {result['goal']}")
                console.print(f"  status: {result['status']}")
                if result.get("domain"):
                    console.print(f"  domain: {result['domain']}")
                console.print(f"  hypothesis_count: {result['hypothesis_count']}")
                console.print(f"  created_at: {result['created_at']}")
        else:
            # Text format - table
            table = Table(title="Research Projects")
            table.add_column("ID", style="cyan")
            table.add_column("Goal", style="white")
            table.add_column("Status", style="green")
            table.add_column("Domain", style="yellow")
            table.add_column("Hypotheses", justify="right")

            for result in results:
                table.add_row(
                    result["research_id"],
                    result["goal"][:50] + "..."
                    if len(result["goal"]) > 50
                    else result["goal"],
                    result["status"],
                    result.get("domain", "N/A"),
                    str(result["hypothesis_count"]),
                )

            console.print(table)

            if len(results) == limit:
                console.print(
                    f"\n[dim]Showing {limit} results (use --limit to see more)[/dim]"
                )

    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to list research projects")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@research_app.command(name="pause")
def pause_research(
    research_id: str = typer.Argument(..., help="Research project ID to pause")
) -> None:
    """Pause a research project."""
    import asyncio

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Pause research
        success = asyncio.run(manager.pause_research(research_id))

        if not success:
            console.print(f"[red]Error:[/red] Research not found: {research_id}")
            raise typer.Exit(code=1)

        if GlobalConfig.output_format == "json":
            console.print(json.dumps({"research_id": research_id, "status": "paused"}))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"research_id: {research_id}")
            console.print("status: paused")
        else:
            console.print(f"\n[green]✓[/green] Research paused: {research_id}\n")

    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to pause research")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@research_app.command(name="resume")
def resume_research(
    research_id: str = typer.Argument(..., help="Research project ID to resume")
) -> None:
    """Resume a paused research project."""
    import asyncio

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Resume research
        success = asyncio.run(manager.resume_research(research_id))

        if not success:
            console.print(f"[red]Error:[/red] Cannot resume research: {research_id}")
            console.print(
                "[yellow]Suggestion:[/yellow] Research may not be paused or does not exist"
            )
            raise typer.Exit(code=1)

        if GlobalConfig.output_format == "json":
            console.print(json.dumps({"research_id": research_id, "status": "active"}))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"research_id: {research_id}")
            console.print("status: active")
        else:
            console.print(f"\n[green]✓[/green] Research resumed: {research_id}\n")

    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to resume research")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@research_app.command(name="stop")
def stop_research(
    research_id: str = typer.Argument(..., help="Research project ID to stop")
) -> None:
    """Stop a research project."""
    import asyncio

    try:
        manager = get_research_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Stop research
        success = asyncio.run(manager.stop_research(research_id))

        if not success:
            console.print(f"[red]Error:[/red] Research not found: {research_id}")
            raise typer.Exit(code=1)

        if GlobalConfig.output_format == "json":
            console.print(json.dumps({"research_id": research_id, "status": "stopped"}))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"research_id: {research_id}")
            console.print("status: stopped")
        else:
            console.print(f"\n[green]✓[/green] Research stopped: {research_id}\n")

    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to stop research")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)
