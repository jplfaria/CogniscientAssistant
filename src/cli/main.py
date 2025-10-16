"""
AI Co-Scientist CLI Main Application

Main entry point for the command-line interface.
Defines the Typer app and global options.
"""

import sys
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.traceback import install as install_rich_traceback

# Install rich traceback handler for better error messages
install_rich_traceback(show_locals=False)

# Create the main Typer app
app = typer.Typer(
    name="co-scientist",
    help="AI Co-Scientist: Collaborative AI system for scientific hypothesis generation",
    add_completion=True,
    rich_markup_mode="rich",
    no_args_is_help=True,
)

# Global console for rich output
console = Console()

# Global state for configuration
class GlobalConfig:
    """Global configuration state shared across commands."""

    config_file: Optional[Path] = None
    output_format: str = "text"
    verbose: bool = False

    @classmethod
    def set_config(cls, config: Optional[Path], format: str, verbose: bool) -> None:
        """Set global configuration options."""
        cls.config_file = config
        cls.output_format = format
        cls.verbose = verbose


@app.callback()
def main_callback(
    config: Optional[Path] = typer.Option(
        None,
        "--config",
        "-c",
        help="Path to configuration file (YAML)",
        exists=True,
        dir_okay=False,
        readable=True,
    ),
    format: str = typer.Option(
        "text",
        "--format",
        "-f",
        help="Output format: text, json, yaml",
        case_sensitive=False,
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Enable verbose output",
    ),
) -> None:
    """
    AI Co-Scientist CLI

    Command-line interface for the AI Co-Scientist system.
    Enables expert developers and researchers to interact with the system
    through terminal commands.

    Global Options:
        --config, -c: Path to configuration file (YAML)
        --format, -f: Output format (text, json, yaml)
        --verbose, -v: Enable verbose output
    """
    # Validate format
    valid_formats = ["text", "json", "yaml"]
    if format.lower() not in valid_formats:
        console.print(
            f"[red]Error:[/red] Invalid format '{format}'. "
            f"Valid options: {', '.join(valid_formats)}"
        )
        raise typer.Exit(code=64)  # Exit code 64: Input data error

    # Set global configuration
    GlobalConfig.set_config(config, format.lower(), verbose)

    # Load configuration file if provided
    if config:
        if verbose:
            console.print(f"[dim]Loading configuration from: {config}[/dim]")
        # TODO: Implement configuration loading in future phase


@app.command(name="version")
def version_command() -> None:
    """Show version information."""
    from importlib.metadata import version as get_version

    try:
        pkg_version = get_version("ai-coscientist")
    except Exception:
        pkg_version = "0.1.0-dev"

    if GlobalConfig.output_format == "json":
        import json
        output = {"version": pkg_version, "python": sys.version.split()[0]}
        console.print(json.dumps(output))
    elif GlobalConfig.output_format == "yaml":
        console.print(f"version: {pkg_version}")
        console.print(f"python: {sys.version.split()[0]}")
    else:
        console.print(f"[bold]AI Co-Scientist[/bold] version {pkg_version}")
        console.print(f"Python {sys.version.split()[0]}")


def main() -> None:
    """Main entry point for the CLI."""
    try:
        app()
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation cancelled by user[/yellow]")
        sys.exit(130)  # Exit code 130: Interrupted by user (Ctrl+C)
    except Exception as e:
        if GlobalConfig.verbose:
            console.print_exception()
        else:
            console.print(f"[red]Error:[/red] {e}")
        sys.exit(70)  # Exit code 70: Internal error


if __name__ == "__main__":
    main()
