"""
Text Formatter for CLI Output

Provides rich-formatted text output with tables, panels, and styled text
for human-readable CLI responses.
"""

from typing import Any, Dict, List, Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn


class TextFormatter:
    """Rich-based text formatter for CLI output."""

    def __init__(self, console: Optional[Console] = None) -> None:
        """Initialize text formatter.

        Args:
            console: Rich console instance. If None, creates a new one.
        """
        self.console = console or Console()

    def format_research_project(self, project: Dict[str, Any]) -> None:
        """Format and display a research project.

        Args:
            project: Research project data dictionary
        """
        # Create title panel
        title = Panel(
            f"[bold cyan]{project.get('goal', 'Unknown Goal')}[/bold cyan]",
            title="Research Project",
            border_style="cyan",
        )
        self.console.print(title)

        # Create info table
        table = Table(show_header=False, box=None)
        table.add_column("Field", style="bold")
        table.add_column("Value")

        table.add_row("ID", f"[cyan]{project.get('research_id', 'N/A')}[/cyan]")
        table.add_row("Status", self._format_status(project.get("status", "unknown")))

        if project.get("domain"):
            table.add_row("Domain", f"[yellow]{project['domain']}[/yellow]")

        table.add_row(
            "Hypotheses", str(project.get("hypothesis_count", 0))
        )

        if project.get("created_at"):
            table.add_row("Created", project["created_at"])

        if project.get("estimated_time_hours"):
            table.add_row(
                "Estimated Time",
                f"{project['estimated_time_hours']} hours",
            )

        self.console.print(table)
        self.console.print()

    def format_research_status(self, status: Dict[str, Any]) -> None:
        """Format and display research project status.

        Args:
            status: Research status data dictionary
        """
        # Header
        self.console.print(f"\n[bold]Research:[/bold] {status['goal']}")
        self.console.print(f"[bold]Status:[/bold] {self._format_status(status['status'])}")

        # Progress
        progress_pct = int(status.get("progress", 0.0) * 100)
        self.console.print(f"[bold]Progress:[/bold] {progress_pct}% complete\n")

        # Hypothesis statistics
        self.console.print("[bold]Hypotheses:[/bold]")
        self.console.print(f"  Generated: {status.get('hypotheses_generated', 0)}")
        self.console.print(f"  Reviewed: {status.get('hypotheses_reviewed', 0)}")
        self.console.print(
            f"  In tournament: {status.get('hypotheses_in_tournament', 0)}\n"
        )

        # Top hypothesis
        if status.get("top_hypothesis"):
            top = status["top_hypothesis"]
            panel = Panel(
                f"[bold]{top.get('summary', 'No summary')}[/bold]\n\n"
                f"[dim]ID: {top.get('id', 'N/A')}[/dim]\n"
                f"[dim]ELO: {top.get('elo_score', 0):.0f} | Status: {top.get('status', 'unknown')}[/dim]",
                title="[green]Top Hypothesis[/green]",
                border_style="green",
            )
            self.console.print(panel)

        # Timestamps
        if status.get("last_update"):
            self.console.print(f"\n[dim]Last Update: {status['last_update']}[/dim]")

        if status.get("estimated_completion_minutes"):
            self.console.print(
                f"[dim]Estimated Completion: {status['estimated_completion_minutes']} minutes[/dim]\n"
            )

    def format_hypothesis_list(self, hypotheses: List[Dict[str, Any]]) -> None:
        """Format and display a list of hypotheses as a table.

        Args:
            hypotheses: List of hypothesis data dictionaries
        """
        if not hypotheses:
            self.console.print("[yellow]No hypotheses found[/yellow]")
            return

        table = Table(title="Hypotheses", show_lines=False)
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Summary", style="white")
        table.add_column("ELO", justify="right", style="green")
        table.add_column("Status", style="yellow")

        for hyp in hypotheses:
            # Truncate long summaries
            summary = hyp.get("summary", "No summary")
            if len(summary) > 60:
                summary = summary[:57] + "..."

            table.add_row(
                hyp.get("id", "N/A")[:8],  # Truncate ID
                summary,
                f"{hyp.get('elo_score', 1200):.0f}",
                hyp.get("status", "unknown"),
            )

        self.console.print(table)

        if len(hypotheses) > 0:
            self.console.print(f"\n[dim]Showing {len(hypotheses)} hypotheses[/dim]\n")

    def format_hypothesis_details(self, hypothesis: Dict[str, Any]) -> None:
        """Format and display detailed hypothesis information.

        Args:
            hypothesis: Hypothesis data dictionary
        """
        # Header panel
        header = Panel(
            f"[bold cyan]{hypothesis.get('summary', 'No summary')}[/bold cyan]",
            title=f"Hypothesis {hypothesis.get('id', 'N/A')[:8]}",
            border_style="cyan",
        )
        self.console.print(header)

        # Metadata table
        meta_table = Table(show_header=False, box=None)
        meta_table.add_column("Field", style="bold")
        meta_table.add_column("Value")

        meta_table.add_row("Category", hypothesis.get("category", "unknown"))
        meta_table.add_row("ELO Rating", f"{hypothesis.get('elo_rating', 1200):.0f}")
        meta_table.add_row(
            "Confidence", f"{hypothesis.get('confidence_score', 0):.0%}"
        )
        meta_table.add_row(
            "Reviews", str(hypothesis.get("review_count", 0))
        )

        if hypothesis.get("generation_method"):
            meta_table.add_row("Method", hypothesis["generation_method"])

        self.console.print(meta_table)
        self.console.print()

        # Full description
        if hypothesis.get("full_description"):
            desc_panel = Panel(
                hypothesis["full_description"],
                title="[yellow]Description[/yellow]",
                border_style="yellow",
            )
            self.console.print(desc_panel)
            self.console.print()

        # Novelty claim
        if hypothesis.get("novelty_claim"):
            novelty_panel = Panel(
                hypothesis["novelty_claim"],
                title="[green]Novelty Claim[/green]",
                border_style="green",
            )
            self.console.print(novelty_panel)
            self.console.print()

        # Assumptions
        if hypothesis.get("assumptions"):
            self.console.print("[bold]Assumptions:[/bold]")
            for i, assumption in enumerate(hypothesis["assumptions"], 1):
                self.console.print(f"  {i}. {assumption}")
            self.console.print()

        # Experimental protocol
        if hypothesis.get("experimental_protocol"):
            protocol = hypothesis["experimental_protocol"]
            self.console.print("[bold]Experimental Protocol:[/bold]")

            if protocol.get("objective"):
                self.console.print(f"  [cyan]Objective:[/cyan] {protocol['objective']}")

            if protocol.get("methodology"):
                self.console.print(
                    f"  [cyan]Methodology:[/cyan] {protocol['methodology']}"
                )

            if protocol.get("timeline"):
                self.console.print(f"  [cyan]Timeline:[/cyan] {protocol['timeline']}")

            self.console.print()

    def format_review_list(self, reviews: List[Dict[str, Any]]) -> None:
        """Format and display a list of reviews.

        Args:
            reviews: List of review data dictionaries
        """
        if not reviews:
            self.console.print("[yellow]No reviews found[/yellow]")
            return

        table = Table(title="Reviews", show_lines=False)
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Type", style="yellow")
        table.add_column("Decision", style="white")
        table.add_column("Avg Score", justify="right", style="green")
        table.add_column("Confidence", style="dim")

        for review in reviews:
            scores = review.get("scores", {})
            avg_score = self._calculate_average_score(scores)

            table.add_row(
                review.get("id", "N/A")[:8],
                review.get("review_type", "unknown"),
                self._format_decision(review.get("decision", "unknown")),
                f"{avg_score:.2f}",
                review.get("confidence_level", "unknown"),
            )

        self.console.print(table)
        self.console.print(f"\n[dim]Showing {len(reviews)} reviews[/dim]\n")

    def format_review_details(self, review: Dict[str, Any]) -> None:
        """Format and display detailed review information.

        Args:
            review: Review data dictionary
        """
        # Header
        title = f"Review {review.get('id', 'N/A')[:8]} - {review.get('review_type', 'Unknown')}"
        self.console.print(f"\n[bold cyan]{title}[/bold cyan]\n")

        # Metadata
        meta_table = Table(show_header=False, box=None)
        meta_table.add_column("Field", style="bold")
        meta_table.add_column("Value")

        meta_table.add_row("Decision", self._format_decision(review.get("decision")))
        meta_table.add_row("Confidence", review.get("confidence_level", "unknown"))

        if review.get("reviewer_agent_id"):
            meta_table.add_row("Reviewer", review["reviewer_agent_id"])

        self.console.print(meta_table)
        self.console.print()

        # Scores
        if review.get("scores"):
            scores_table = Table(title="Scores", show_header=True)
            scores_table.add_column("Metric", style="bold")
            scores_table.add_column("Score", justify="right")

            for metric, score in review["scores"].items():
                scores_table.add_row(metric.title(), f"{score:.2f}")

            avg_score = self._calculate_average_score(review["scores"])
            scores_table.add_row(
                "[bold]Average[/bold]", f"[bold]{avg_score:.2f}[/bold]"
            )

            self.console.print(scores_table)
            self.console.print()

        # Narrative feedback
        if review.get("narrative_feedback"):
            feedback_panel = Panel(
                review["narrative_feedback"],
                title="[yellow]Feedback[/yellow]",
                border_style="yellow",
            )
            self.console.print(feedback_panel)
            self.console.print()

        # Strengths and weaknesses
        if review.get("key_strengths"):
            self.console.print("[bold green]Key Strengths:[/bold green]")
            for strength in review["key_strengths"]:
                self.console.print(f"  • {strength}")
            self.console.print()

        if review.get("key_weaknesses"):
            self.console.print("[bold red]Key Weaknesses:[/bold red]")
            for weakness in review["key_weaknesses"]:
                self.console.print(f"  • {weakness}")
            self.console.print()

        # Improvement suggestions
        if review.get("improvement_suggestions"):
            self.console.print("[bold cyan]Suggestions for Improvement:[/bold cyan]")
            for suggestion in review["improvement_suggestions"]:
                self.console.print(f"  • {suggestion}")
            self.console.print()

    def format_ranking_summary(
        self, hypotheses: List[Dict[str, Any]], top_n: int = 10
    ) -> None:
        """Format and display ranking summary with top hypotheses.

        Args:
            hypotheses: List of hypothesis data dictionaries (sorted by ELO)
            top_n: Number of top hypotheses to display
        """
        if not hypotheses:
            self.console.print("[yellow]No hypotheses to rank[/yellow]")
            return

        # Display top N
        top_hypotheses = hypotheses[:top_n]

        self.console.print(f"\n[bold cyan]Top {len(top_hypotheses)} Hypotheses[/bold cyan]\n")

        for i, hyp in enumerate(top_hypotheses, 1):
            # Create panel for each top hypothesis
            content = f"[bold]{hyp.get('summary', 'No summary')}[/bold]\n\n"
            content += f"[dim]ID: {hyp.get('id', 'N/A')[:8]} | "
            content += f"Category: {hyp.get('category', 'unknown')} | "
            content += f"Reviews: {hyp.get('review_count', 0)}[/dim]"

            # Support both elo_rating and elo_score field names
            elo = hyp.get('elo_rating') or hyp.get('elo_score', 1200)
            panel = Panel(
                content,
                title=f"#{i} - ELO {elo:.0f}",
                border_style="cyan" if i == 1 else "blue",
            )
            self.console.print(panel)

        self.console.print()

    def format_success_message(self, message: str) -> None:
        """Format and display a success message.

        Args:
            message: Success message to display
        """
        self.console.print(f"\n[green]✓[/green] {message}\n")

    def format_error_message(
        self, message: str, suggestion: Optional[str] = None
    ) -> None:
        """Format and display an error message.

        Args:
            message: Error message to display
            suggestion: Optional suggestion for resolution
        """
        self.console.print(f"[red]Error:[/red] {message}")
        if suggestion:
            self.console.print(f"[yellow]Suggestion:[/yellow] {suggestion}")

    def format_info_message(self, message: str) -> None:
        """Format and display an info message.

        Args:
            message: Info message to display
        """
        self.console.print(f"[cyan]ℹ[/cyan] {message}")

    # Helper methods

    def _format_status(self, status: str) -> str:
        """Format status with appropriate color.

        Args:
            status: Status string

        Returns:
            Formatted status string with color
        """
        status_colors = {
            "active": "green",
            "initializing": "yellow",
            "paused": "yellow",
            "stopped": "red",
            "completed": "cyan",
            "failed": "red",
        }
        color = status_colors.get(status.lower(), "white")
        return f"[{color}]{status}[/{color}]"

    def _format_decision(self, decision: Optional[str]) -> str:
        """Format review decision with appropriate color.

        Args:
            decision: Decision string

        Returns:
            Formatted decision string with color
        """
        if not decision:
            return "[dim]unknown[/dim]"

        decision_colors = {
            "accept": "green",
            "reject": "red",
            "revise": "yellow",
        }
        color = decision_colors.get(decision.lower(), "white")
        return f"[{color}]{decision}[/{color}]"

    def _calculate_average_score(self, scores: Dict[str, float]) -> float:
        """Calculate average of score values.

        Args:
            scores: Dictionary of score names to values

        Returns:
            Average score
        """
        if not scores:
            return 0.0

        return sum(scores.values()) / len(scores)
