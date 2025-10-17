"""
Results Commands

CLI commands for results operations.
"""

import json
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table

from src.cli.main import app, GlobalConfig
from src.managers.research import ResearchManager
from src.managers.hypotheses import HypothesisManager
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.task_queue import TaskQueue
from src.llm.argo_provider import ArgoLLMProvider

# Create console for output
console = Console()

# Create results subcommand
results_app = typer.Typer(help="Results and export commands")
app.add_typer(results_app, name="results")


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
        task_queue=task_queue,
        supervisor=supervisor,
    )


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


@results_app.command(name="top")
def results_top(
    research_id: str = typer.Argument(..., help="Research project ID"),
    top_n: int = typer.Option(10, "--top-n", help="Number of top hypotheses to show"),
) -> None:
    """Show top N hypotheses for a research project."""
    import asyncio

    try:
        hyp_manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(hyp_manager.context_memory.initialize())

        # Get top hypotheses (sorted by ELO)
        hypotheses = asyncio.run(
            hyp_manager.list_hypotheses(
                research_id=research_id, limit=top_n, sort_by="elo"
            )
        )

        if not hypotheses:
            console.print(f"[yellow]No hypotheses found for research: {research_id}[/yellow]")
            return  # Exit successfully, don't raise

        # Output based on format
        if GlobalConfig.output_format == "json":
            # Use print() instead of console.print() to avoid formatting issues
            print(json.dumps(hypotheses))
        elif GlobalConfig.output_format == "yaml":
            for i, hyp in enumerate(hypotheses, 1):
                console.print(f"- rank: {i}")
                console.print(f"  id: {hyp['id']}")
                console.print(f"  summary: {hyp['summary']}")
                console.print(f"  elo_score: {hyp['elo_score']}")
                console.print(f"  status: {hyp['status']}")
        else:
            # Text format
            console.print(f"\n[bold]Top {len(hypotheses)} Hypotheses[/bold] for {research_id}\n")

            table = Table(title=f"Top {len(hypotheses)} Hypotheses")
            table.add_column("Rank", style="cyan", justify="right")
            table.add_column("ID", style="white")
            table.add_column("Summary", style="yellow")
            table.add_column("ELO", justify="right", style="green")
            table.add_column("Status", style="magenta")

            for i, hyp in enumerate(hypotheses, 1):
                table.add_row(
                    str(i),
                    hyp["id"][:8] + "...",
                    hyp["summary"][:60] + "..."
                    if len(hyp["summary"]) > 60
                    else hyp["summary"],
                    f"{hyp['elo_score']:.0f}",
                    hyp["status"],
                )

            console.print(table)
            console.print()

    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to get top hypotheses")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@results_app.command(name="summary")
def results_summary(
    research_id: str = typer.Argument(..., help="Research project ID"),
) -> None:
    """Show summary of research results."""
    import asyncio

    try:
        research_manager = get_research_manager()
        hyp_manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(research_manager.context_memory.initialize())

        # Get research metrics
        metrics = asyncio.run(research_manager.get_research_metrics(research_id))

        # Get top 5 hypotheses for summary
        top_hypotheses = asyncio.run(
            hyp_manager.list_hypotheses(research_id=research_id, limit=5, sort_by="elo")
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            summary = {
                **metrics,
                "top_5_hypotheses": top_hypotheses,
            }
            # Use print() instead of console.print() to avoid formatting issues
            print(json.dumps(summary))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"research_id: {metrics['research_id']}")
            console.print(f"goal: {metrics['goal']}")
            console.print(f"status: {metrics['status']}")
            console.print(f"progress: {metrics['progress']:.2f}")
            console.print(f"hypotheses_generated: {metrics['hypotheses_generated']}")
            console.print(f"hypotheses_reviewed: {metrics['hypotheses_reviewed']}")
            console.print("elo_statistics:")
            console.print(f"  average: {metrics['elo_statistics']['average']:.2f}")
            console.print(f"  maximum: {metrics['elo_statistics']['maximum']:.2f}")
            console.print(f"  minimum: {metrics['elo_statistics']['minimum']:.2f}")
            console.print("top_5_hypotheses:")
            for hyp in top_hypotheses:
                console.print(f"  - id: {hyp['id']}")
                console.print(f"    summary: {hyp['summary']}")
                console.print(f"    elo_score: {hyp['elo_score']}")
        else:
            # Text format
            console.print(f"\n[bold]Research Summary:[/bold] {research_id}")
            console.print(f"\n[bold]Goal:[/bold] {metrics['goal']}")
            console.print(f"[bold]Status:[/bold] {metrics['status']}")
            progress_pct = int(metrics['progress'] * 100)
            console.print(f"[bold]Progress:[/bold] {progress_pct}%\n")

            console.print("[bold]Hypotheses:[/bold]")
            console.print(f"  Generated: {metrics['hypotheses_generated']}")
            console.print(f"  Reviewed: {metrics['hypotheses_reviewed']}\n")

            console.print("[bold]ELO Statistics:[/bold]")
            console.print(f"  Average: {metrics['elo_statistics']['average']:.2f}")
            console.print(f"  Maximum: {metrics['elo_statistics']['maximum']:.2f}")
            console.print(f"  Minimum: {metrics['elo_statistics']['minimum']:.2f}\n")

            if metrics.get("hypotheses_by_status"):
                console.print("[bold]Hypotheses by Status:[/bold]")
                for status, count in metrics["hypotheses_by_status"].items():
                    console.print(f"  {status.capitalize()}: {count}")
                console.print()

            if top_hypotheses:
                console.print("[bold]Top 5 Hypotheses:[/bold]")
                for i, hyp in enumerate(top_hypotheses, 1):
                    console.print(
                        f"  {i}. [cyan]{hyp['id'][:8]}...[/cyan] - {hyp['summary'][:60]}... "
                        f"[green](ELO: {hyp['elo_score']:.0f})[/green]"
                    )
                console.print()

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to get research summary")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@results_app.command(name="export")
def results_export(
    research_id: str = typer.Argument(..., help="Research project ID"),
    output: Optional[str] = typer.Option(
        None, "--output", help="Output file path (default: stdout)"
    ),
    top_n: int = typer.Option(10, "--top-n", help="Number of top hypotheses to include"),
    include_protocols: bool = typer.Option(
        False, "--include-protocols", help="Include experimental protocols"
    ),
    export_format: str = typer.Option(
        "markdown", "--export-format", help="Export format (markdown, json, yaml)"
    ),
) -> None:
    """Export research results to a file or stdout."""
    import asyncio

    try:
        research_manager = get_research_manager()
        hyp_manager = get_hypothesis_manager()

        # Initialize context memory
        asyncio.run(research_manager.context_memory.initialize())

        # Get research metrics
        metrics = asyncio.run(research_manager.get_research_metrics(research_id))

        # Get top N hypotheses
        top_hypotheses = asyncio.run(
            hyp_manager.list_hypotheses(research_id=research_id, limit=top_n, sort_by="elo")
        )

        # Build export content
        if export_format == "json":
            content = json.dumps(
                {
                    **metrics,
                    "top_hypotheses": top_hypotheses,
                    "include_protocols": include_protocols,
                },
                indent=2,
            )
        elif export_format == "yaml":
            content = f"research_id: {metrics['research_id']}\n"
            content += f"goal: {metrics['goal']}\n"
            content += f"status: {metrics['status']}\n"
            content += f"progress: {metrics['progress']:.2f}\n"
            content += f"hypotheses_generated: {metrics['hypotheses_generated']}\n"
            content += f"hypotheses_reviewed: {metrics['hypotheses_reviewed']}\n"
            content += "elo_statistics:\n"
            content += f"  average: {metrics['elo_statistics']['average']:.2f}\n"
            content += f"  maximum: {metrics['elo_statistics']['maximum']:.2f}\n"
            content += f"  minimum: {metrics['elo_statistics']['minimum']:.2f}\n"
            content += "top_hypotheses:\n"
            for hyp in top_hypotheses:
                content += f"  - id: {hyp['id']}\n"
                content += f"    summary: {hyp['summary']}\n"
                content += f"    elo_score: {hyp['elo_score']}\n"
                if include_protocols and hyp.get("protocol"):
                    content += f"    protocol: {hyp['protocol']}\n"
        else:  # markdown
            content = f"# Research Results: {research_id}\n\n"
            content += f"## Research Goal\n\n{metrics['goal']}\n\n"
            content += f"## Status\n\n"
            content += f"- **Status**: {metrics['status']}\n"
            content += f"- **Progress**: {int(metrics['progress'] * 100)}%\n"
            content += f"- **Hypotheses Generated**: {metrics['hypotheses_generated']}\n"
            content += f"- **Hypotheses Reviewed**: {metrics['hypotheses_reviewed']}\n\n"
            content += f"## ELO Statistics\n\n"
            content += f"- **Average**: {metrics['elo_statistics']['average']:.2f}\n"
            content += f"- **Maximum**: {metrics['elo_statistics']['maximum']:.2f}\n"
            content += f"- **Minimum**: {metrics['elo_statistics']['minimum']:.2f}\n\n"
            content += f"## Top {len(top_hypotheses)} Hypotheses\n\n"
            for i, hyp in enumerate(top_hypotheses, 1):
                content += f"### {i}. {hyp['summary']}\n\n"
                content += f"- **ID**: {hyp['id']}\n"
                content += f"- **ELO Score**: {hyp['elo_score']:.0f}\n"
                content += f"- **Status**: {hyp['status']}\n"
                if hyp.get("description"):
                    content += f"\n**Description**: {hyp['description']}\n"
                if include_protocols and hyp.get("protocol"):
                    content += f"\n**Experimental Protocol**: {hyp['protocol']}\n"
                content += "\n"

        # Write to file or stdout
        if output:
            with open(output, "w") as f:
                f.write(content)
            console.print(f"\n[green]✓[/green] Results exported to: {output}\n")
        else:
            console.print(content)

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to export results")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)
