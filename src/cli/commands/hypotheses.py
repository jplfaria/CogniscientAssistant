"""
Hypotheses Commands

CLI commands for hypothesis operations.
"""

import json
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table

from src.cli.main import app, GlobalConfig
from src.managers.hypotheses import HypothesisManager
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.task_queue import TaskQueue
from src.llm.argo_provider import ArgoLLMProvider

# Create console for output
console = Console()

# Create hypotheses subcommand
hypotheses_app = typer.Typer(help="Hypothesis operations commands")
app.add_typer(hypotheses_app, name="hypotheses")


def get_hypothesis_manager() -> HypothesisManager:
    """Create and return a HypothesisManager instance."""
    # Initialize components
    context_memory = ContextMemory()
    task_queue = TaskQueue()
    llm_provider = ArgoLLMProvider()
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider,
    )

    return HypothesisManager(context_memory=context_memory, supervisor=supervisor)


@hypotheses_app.command(name="list")
def list_hypotheses(
    research_id: Optional[str] = typer.Option(
        None, "--research-id", help="Filter by research project"
    ),
    status: Optional[str] = typer.Option(
        None, "--status", help="Filter by status (pending, reviewed, evolved)"
    ),
    min_elo: Optional[float] = typer.Option(
        None, "--min-elo", help="Minimum ELO score"
    ),
    limit: int = typer.Option(50, "--limit", help="Maximum results"),
    sort_by: str = typer.Option(
        "elo", "--sort-by", help="Sort field (elo, created, status)"
    ),
    fields: Optional[str] = typer.Option(
        None, "--fields", help="Comma-separated fields for JSON output"
    ),
) -> None:
    """List hypotheses for a research project."""
    import asyncio

    try:
        manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Get hypotheses
        results = asyncio.run(
            manager.list_hypotheses(
                research_id=research_id,
                status=status,
                min_elo=min_elo,
                limit=limit,
                sort_by=sort_by,
            )
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            # Apply field filtering if specified
            if fields:
                field_list = [f.strip() for f in fields.split(",")]
                filtered_results = [
                    {k: v for k, v in r.items() if k in field_list} for r in results
                ]
                console.print(json.dumps(filtered_results))
            else:
                console.print(json.dumps(results))
        elif GlobalConfig.output_format == "yaml":
            for result in results:
                console.print(f"- id: {result['id']}")
                console.print(f"  summary: {result['summary']}")
                console.print(f"  elo_score: {result['elo_score']}")
                console.print(f"  status: {result['status']}")
        else:
            # Text format - table
            table = Table(title="Hypotheses")
            table.add_column("ID", style="cyan")
            table.add_column("Summary", style="white")
            table.add_column("ELO", justify="right", style="yellow")
            table.add_column("Status", style="green")

            for result in results:
                table.add_row(
                    result["id"],
                    result["summary"][:60] + "..."
                    if len(result["summary"]) > 60
                    else result["summary"],
                    str(result["elo_score"]),
                    result["status"],
                )

            console.print(table)

            if len(results) == limit:
                console.print(
                    f"\n[dim]Showing {limit} results (use --limit to see more)[/dim]"
                )

    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to list hypotheses")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@hypotheses_app.command(name="show")
def show_hypothesis(
    hypothesis_id: str = typer.Argument(..., help="Hypothesis ID to show")
) -> None:
    """Show hypothesis details."""
    import asyncio

    try:
        manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Get hypothesis
        result = asyncio.run(manager.get_hypothesis(hypothesis_id))

        if not result:
            console.print(f"[red]Error:[/red] Hypothesis not found: {hypothesis_id}")
            raise typer.Exit(code=1)

        # Output based on format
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
            console.print(f"\n[bold]Hypothesis:[/bold] {result['id']}")
            console.print(f"[bold]Research ID:[/bold] {result.get('research_id', 'N/A')}")
            console.print(f"\n[bold]Summary:[/bold]")
            console.print(f"  {result['summary']}\n")

            if result.get("description"):
                console.print(f"[bold]Description:[/bold]")
                console.print(f"  {result['description']}\n")

            if result.get("protocol"):
                console.print(f"[bold]Experimental Protocol:[/bold]")
                console.print(f"  {result['protocol']}\n")

            console.print(f"[bold]ELO Score:[/bold] {result['elo_score']}")
            console.print(f"[bold]Reviewed:[/bold] {result['reviewed']}")
            console.print(f"[bold]Evolved:[/bold] {result['evolved']}")

            if result.get("review_data"):
                console.print(f"\n[bold]Review Information:[/bold]")
                console.print(
                    f"  Reviewed at: {result['review_data'].get('reviewed_at', 'N/A')}"
                )
                console.print(
                    f"  Review type: {result['review_data'].get('review_type', 'N/A')}"
                )
                if result['review_data'].get("scores"):
                    console.print(f"  Scores: {result['review_data']['scores']}")

            console.print(f"\n[dim]Created: {result['created_at']}[/dim]\n")

    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to show hypothesis")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@hypotheses_app.command(name="generate")
def generate_hypotheses(
    research_id: str = typer.Option(..., "--research-id", help="Research project ID"),
    count: int = typer.Option(10, "--count", help="Number of hypotheses to generate"),
    method: str = typer.Option(
        "literature_based", "--method", help="Generation method"
    ),
) -> None:
    """Generate new hypotheses for a research project."""
    import asyncio

    try:
        manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Generate hypotheses
        results = asyncio.run(
            manager.generate_hypotheses(
                research_id=research_id, count=count, method=method
            )
        )

        # Get first result (manager returns list with one item)
        result = results[0]

        # Output based on format
        if GlobalConfig.output_format == "json":
            console.print(json.dumps(result))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"task_id: {result['task_id']}")
            console.print(f"status: {result['status']}")
            console.print(f"research_id: {result['research_id']}")
            console.print(f"target_count: {result.get('count', count)}")
            console.print(f"method: {result['method']}")
        else:
            console.print("\n[green]✓[/green] Hypothesis generation submitted")
            console.print(f"  [bold]Task ID:[/bold] {result['task_id']}")
            console.print(f"  [bold]Status:[/bold] {result['status']}")
            console.print(f"  [bold]Target count:[/bold] {result.get('count', count)}")
            console.print(f"  [bold]Method:[/bold] {result['method']}\n")

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to generate hypotheses")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@hypotheses_app.command(name="evolve")
def evolve_hypothesis(
    hypothesis_id: str = typer.Argument(..., help="Hypothesis ID to evolve"),
    strategy: str = typer.Option(
        "refine",
        "--strategy",
        help="Evolution strategy (refine, combine, simplify, paradigm_shift)",
    ),
) -> None:
    """Evolve a hypothesis using specified strategy."""
    import asyncio

    try:
        manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Evolve hypothesis
        result = asyncio.run(manager.evolve_hypothesis(hypothesis_id, strategy))

        if not result:
            console.print(f"[red]Error:[/red] Hypothesis not found: {hypothesis_id}")
            raise typer.Exit(code=1)

        # Output based on format
        if GlobalConfig.output_format == "json":
            console.print(json.dumps(result))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"task_id: {result['task_id']}")
            console.print(f"status: {result['status']}")
            console.print(f"strategy: {result['strategy']}")
            console.print(
                f"original_hypothesis_id: {result['original_hypothesis_id']}"
            )
        else:
            console.print("\n[green]✓[/green] Hypothesis evolution submitted")
            console.print(f"  [bold]Task ID:[/bold] {result['task_id']}")
            console.print(f"  [bold]Status:[/bold] {result['status']}")
            console.print(f"  [bold]Strategy:[/bold] {result['strategy']}")
            console.print(
                f"  [bold]Original ID:[/bold] {result['original_hypothesis_id']}\n"
            )

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except typer.Exit:
        raise
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to evolve hypothesis")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@hypotheses_app.command(name="submit")
def submit_hypothesis(
    research_id: str = typer.Option(..., "--research-id", help="Research project ID"),
    summary: str = typer.Option(..., "--summary", help="One-sentence hypothesis summary"),
    category: str = typer.Option(
        ...,
        "--category",
        help="Hypothesis category (mechanistic, therapeutic, diagnostic, etc.)",
    ),
    description: str = typer.Option(
        ..., "--description", help="Detailed hypothesis description"
    ),
    novelty_claim: str = typer.Option(
        ..., "--novelty", help="What makes this hypothesis novel"
    ),
    assumptions: str = typer.Option(
        ...,
        "--assumptions",
        help="Comma-separated list of key assumptions",
    ),
    confidence: float = typer.Option(
        0.5,
        "--confidence",
        min=0.0,
        max=1.0,
        help="Confidence score (0.0-1.0)",
    ),
) -> None:
    """Submit a custom hypothesis created by the user."""
    import asyncio

    try:
        manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Parse assumptions
        assumptions_list = [a.strip() for a in assumptions.split(",")]

        # Submit custom hypothesis
        result = asyncio.run(
            manager.submit_custom_hypothesis(
                research_id=research_id,
                summary=summary,
                category=category,
                full_description=description,
                novelty_claim=novelty_claim,
                assumptions=assumptions_list,
                confidence_score=confidence,
            )
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            console.print(json.dumps(result))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"id: {result['id']}")
            console.print(f"research_id: {result['research_id']}")
            console.print(f"summary: {result['summary']}")
            console.print(f"category: {result['category']}")
            console.print(f"elo_score: {result['elo_score']}")
            console.print(f"status: {result['status']}")
        else:
            console.print("\n[green]✓[/green] Custom hypothesis submitted")
            console.print(f"  [bold]Hypothesis ID:[/bold] {result['id']}")
            console.print(f"  [bold]Research ID:[/bold] {result['research_id']}")
            console.print(f"  [bold]Summary:[/bold] {result['summary']}")
            console.print(f"  [bold]Category:[/bold] {result['category']}")
            console.print(f"  [bold]ELO Score:[/bold] {result['elo_score']}")
            console.print(f"  [bold]Status:[/bold] {result['status']}\n")

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to submit hypothesis")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)
