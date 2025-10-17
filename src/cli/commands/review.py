"""
Review Commands

CLI commands for review operations.
"""

import json
from typing import Optional, List
import typer
from rich.console import Console
from rich.table import Table

from src.cli.main import app, GlobalConfig
from src.managers.review import ReviewManager
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.task_queue import TaskQueue
from src.llm.argo_provider import ArgoLLMProvider

# Create console for output
console = Console()

# Create review subcommand
review_app = typer.Typer(help="Review operations commands")
app.add_typer(review_app, name="review")


def get_review_manager() -> ReviewManager:
    """Create and return a ReviewManager instance."""
    # Initialize components
    context_memory = ContextMemory()
    task_queue = TaskQueue()
    llm_provider = ArgoLLMProvider()
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider,
    )

    return ReviewManager(context_memory=context_memory, supervisor=supervisor)


@review_app.command(name="submit")
def submit_review(
    hypothesis_id: str = typer.Argument(..., help="Hypothesis ID to review"),
    reviewer_agent_id: str = typer.Option(
        ..., "--reviewer", help="ID of agent submitting review"
    ),
    review_type: str = typer.Option(
        ...,
        "--type",
        help="Review type (initial, full, deep_verification, observation, simulation, tournament)",
    ),
    decision: str = typer.Option(..., "--decision", help="Decision (accept, reject, revise)"),
    correctness: float = typer.Option(
        ..., "--correctness", min=0.0, max=1.0, help="Correctness score (0.0-1.0)"
    ),
    quality: float = typer.Option(
        ..., "--quality", min=0.0, max=1.0, help="Quality score (0.0-1.0)"
    ),
    novelty: float = typer.Option(
        ..., "--novelty", min=0.0, max=1.0, help="Novelty score (0.0-1.0)"
    ),
    safety: float = typer.Option(
        ..., "--safety", min=0.0, max=1.0, help="Safety score (0.0-1.0)"
    ),
    feasibility: float = typer.Option(
        ..., "--feasibility", min=0.0, max=1.0, help="Feasibility score (0.0-1.0)"
    ),
    narrative_feedback: str = typer.Option(
        ..., "--feedback", help="Detailed review feedback"
    ),
    strengths: str = typer.Option(
        ..., "--strengths", help="Comma-separated list of key strengths"
    ),
    weaknesses: str = typer.Option(
        ..., "--weaknesses", help="Comma-separated list of key weaknesses"
    ),
    suggestions: str = typer.Option(
        ..., "--suggestions", help="Comma-separated list of improvement suggestions"
    ),
    confidence: str = typer.Option(
        ..., "--confidence", help="Confidence level (high, medium, low)"
    ),
) -> None:
    """Submit a new review for a hypothesis."""
    import asyncio

    try:
        manager = get_review_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Parse lists
        strengths_list = [s.strip() for s in strengths.split(",")]
        weaknesses_list = [w.strip() for w in weaknesses.split(",")]
        suggestions_list = [s.strip() for s in suggestions.split(",")]

        # Create scores dictionary
        scores = {
            "correctness": correctness,
            "quality": quality,
            "novelty": novelty,
            "safety": safety,
            "feasibility": feasibility,
        }

        # Submit review
        result = asyncio.run(
            manager.submit_review(
                hypothesis_id=hypothesis_id,
                reviewer_agent_id=reviewer_agent_id,
                review_type=review_type,
                decision=decision,
                scores=scores,
                narrative_feedback=narrative_feedback,
                key_strengths=strengths_list,
                key_weaknesses=weaknesses_list,
                improvement_suggestions=suggestions_list,
                confidence_level=confidence,
            )
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            # Use print() instead of console.print() to avoid formatting issues
            print(json.dumps(result))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"id: {result['id']}")
            console.print(f"hypothesis_id: {result['hypothesis_id']}")
            console.print(f"review_type: {result['review_type']}")
            console.print(f"decision: {result['decision']}")
            console.print(f"confidence_level: {result['confidence_level']}")
            console.print("scores:")
            for key, value in result["scores"].items():
                console.print(f"  {key}: {value}")
        else:
            # Text format
            console.print("\n[green]✓[/green] Review submitted")
            console.print(f"  [bold]Review ID:[/bold] {result['id']}")
            console.print(f"  [bold]Hypothesis ID:[/bold] {result['hypothesis_id']}")
            console.print(f"  [bold]Review Type:[/bold] {result['review_type']}")
            console.print(f"  [bold]Decision:[/bold] {result['decision']}")
            console.print(f"  [bold]Confidence:[/bold] {result['confidence_level']}")
            console.print("\n  [bold]Scores:[/bold]")
            for key, value in result["scores"].items():
                console.print(f"    {key.capitalize()}: {value:.2f}")
            console.print()

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to submit review")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@review_app.command(name="list")
def list_reviews(
    hypothesis_id: Optional[str] = typer.Option(
        None, "--hypothesis-id", help="Filter by hypothesis ID"
    ),
    research_id: Optional[str] = typer.Option(
        None, "--research-id", help="Filter by research project ID"
    ),
    review_type: Optional[str] = typer.Option(
        None, "--type", help="Filter by review type"
    ),
    decision: Optional[str] = typer.Option(
        None, "--decision", help="Filter by decision (accept, reject, revise)"
    ),
    min_confidence: Optional[str] = typer.Option(
        None, "--min-confidence", help="Minimum confidence level (high, medium, low)"
    ),
    limit: int = typer.Option(50, "--limit", help="Maximum results"),
) -> None:
    """List reviews with optional filtering."""
    import asyncio

    try:
        manager = get_review_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Get reviews
        results = asyncio.run(
            manager.get_reviews(
                hypothesis_id=hypothesis_id,
                research_id=research_id,
                review_type=review_type,
                decision=decision,
                min_confidence=min_confidence,
                limit=limit,
            )
        )

        # Output based on format
        if GlobalConfig.output_format == "json":
            # Use print() instead of console.print() to avoid formatting issues
            print(json.dumps(results))
        elif GlobalConfig.output_format == "yaml":
            for result in results:
                console.print(f"- id: {result['id']}")
                console.print(f"  hypothesis_id: {result['hypothesis_id']}")
                console.print(f"  review_type: {result['review_type']}")
                console.print(f"  decision: {result['decision']}")
                console.print(f"  confidence_level: {result['confidence_level']}")
                console.print(f"  created_at: {result['created_at']}")
        else:
            # Text format - table
            table = Table(title="Reviews")
            table.add_column("Review ID", style="cyan")
            table.add_column("Hypothesis ID", style="white")
            table.add_column("Type", style="yellow")
            table.add_column("Decision", style="green")
            table.add_column("Confidence", style="magenta")
            table.add_column("Created", style="dim")

            for result in results:
                table.add_row(
                    result["id"],
                    result["hypothesis_id"],
                    result["review_type"],
                    result["decision"],
                    result["confidence_level"],
                    result["created_at"][:10],
                )

            console.print(table)

            if len(results) == limit:
                console.print(
                    f"\n[dim]Showing {limit} results (use --limit to see more)[/dim]"
                )

    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to list reviews")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)


@review_app.command(name="stats")
def review_stats(
    hypothesis_id: str = typer.Argument(..., help="Hypothesis ID to get stats for")
) -> None:
    """Get aggregated statistics for a hypothesis's reviews."""
    import asyncio

    try:
        manager = get_review_manager()

        # Initialize context memory
        asyncio.run(manager.context_memory.initialize())

        # Get review statistics
        stats = asyncio.run(manager.get_review_statistics(hypothesis_id))

        # Output based on format
        if GlobalConfig.output_format == "json":
            # Use print() instead of console.print() to avoid formatting issues
            print(json.dumps(stats.to_dict()))
        elif GlobalConfig.output_format == "yaml":
            console.print(f"hypothesis_id: {stats.hypothesis_id}")
            console.print(f"review_count: {stats.review_count}")
            console.print("average_scores:")
            console.print(f"  correctness: {stats.average_correctness:.3f}")
            console.print(f"  quality: {stats.average_quality:.3f}")
            console.print(f"  novelty: {stats.average_novelty:.3f}")
            console.print(f"  safety: {stats.average_safety:.3f}")
            console.print(f"  feasibility: {stats.average_feasibility:.3f}")
            console.print(f"  overall: {stats.average_overall:.3f}")
            console.print("decision_counts:")
            for decision, count in stats.decision_counts.items():
                console.print(f"  {decision}: {count}")
            console.print("confidence_distribution:")
            for conf, count in stats.confidence_distribution.items():
                console.print(f"  {conf}: {count}")
        else:
            # Text format
            console.print(f"\n[bold]Review Statistics:[/bold] {hypothesis_id}")
            console.print(f"[bold]Total Reviews:[/bold] {stats.review_count}\n")

            console.print("[bold]Average Scores:[/bold]")
            console.print(f"  Correctness:  {stats.average_correctness:.3f}")
            console.print(f"  Quality:      {stats.average_quality:.3f}")
            console.print(f"  Novelty:      {stats.average_novelty:.3f}")
            console.print(f"  Safety:       {stats.average_safety:.3f}")
            console.print(f"  Feasibility:  {stats.average_feasibility:.3f}")
            console.print(f"  Overall:      {stats.average_overall:.3f}\n")

            console.print("[bold]Decision Counts:[/bold]")
            for decision, count in stats.decision_counts.items():
                console.print(f"  {decision.capitalize()}: {count}")

            console.print("\n[bold]Confidence Distribution:[/bold]")
            for conf, count in stats.confidence_distribution.items():
                console.print(f"  {conf.capitalize()}: {count}")
            console.print()

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=64)
    except Exception as e:
        console.print(f"[red]Error:[/red] Failed to get review statistics")
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=70)
