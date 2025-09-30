#!/usr/bin/env python3
"""BAML Client Auto-Regeneration Watcher

Watches baml_src/ directory for changes and automatically regenerates
the Python client code when .baml files are modified.

This enables hot-reloading during development - developers can modify
BAML functions and immediately use the updated client without manually
running `baml generate`.

Usage:
    python scripts/development/watch-baml.py [--verbose]

Features:
    - Watches baml_src/ directory recursively
    - Auto-regenerates on .baml file changes
    - Debounces rapid changes (500ms delay)
    - Provides clear terminal output with status
    - Graceful shutdown on Ctrl+C

Requirements:
    - watchdog: pip install watchdog
    - baml CLI: installed in virtual environment

Phase: 7.5 (Development Workflow Optimization)
"""

import argparse
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Set

try:
    from watchdog.events import FileSystemEvent, FileSystemEventHandler
    from watchdog.observers import Observer
except ImportError:
    print("ERROR: watchdog is not installed")
    print("Install with: pip install watchdog")
    sys.exit(1)


class BAMLWatcher(FileSystemEventHandler):
    """File system event handler for BAML source files."""

    def __init__(self, verbose: bool = False, debounce_ms: int = 500):
        """Initialize the BAML watcher.

        Args:
            verbose: Enable verbose logging
            debounce_ms: Debounce delay in milliseconds
        """
        self.verbose = verbose
        self.debounce_delay = debounce_ms / 1000.0
        self.pending_changes: Set[str] = set()
        self.last_regeneration: float = 0

    def on_modified(self, event: FileSystemEvent) -> None:
        """Handle file modification events."""
        if event.is_directory:
            return

        path = Path(event.src_path)

        # Only watch .baml files
        if path.suffix != ".baml":
            return

        if self.verbose:
            print(f"[{self._timestamp()}] Detected change: {path.name}")

        self.pending_changes.add(str(path))
        self._schedule_regeneration()

    def on_created(self, event: FileSystemEvent) -> None:
        """Handle file creation events."""
        self.on_modified(event)

    def on_deleted(self, event: FileSystemEvent) -> None:
        """Handle file deletion events."""
        if event.is_directory:
            return

        path = Path(event.src_path)
        if path.suffix == ".baml":
            if self.verbose:
                print(f"[{self._timestamp()}] File deleted: {path.name}")
            self._schedule_regeneration()

    def _schedule_regeneration(self) -> None:
        """Schedule a client regeneration with debouncing."""
        # Check if we recently regenerated
        time_since_last = time.time() - self.last_regeneration

        if time_since_last < self.debounce_delay:
            if self.verbose:
                print(
                    f"[{self._timestamp()}] Debouncing... "
                    f"(waiting {self.debounce_delay}s)"
                )
            time.sleep(self.debounce_delay - time_since_last)

        # Regenerate if we have pending changes
        if self.pending_changes:
            self._regenerate_client()

    def _regenerate_client(self) -> None:
        """Run baml generate to regenerate the Python client."""
        changed_files = ", ".join(Path(p).name for p in self.pending_changes)
        self.pending_changes.clear()

        print(f"\n{'=' * 70}")
        print(f"[{self._timestamp()}] Regenerating BAML client...")
        print(f"Changed files: {changed_files}")
        print(f"{'=' * 70}\n")

        try:
            # Run baml generate
            result = subprocess.run(
                ["baml", "generate", "--from", "./baml_src"],
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode == 0:
                print(f"✅ [{self._timestamp()}] Client regenerated successfully!")

                # Show warnings if present
                if result.stderr and self.verbose:
                    print("\nWarnings:")
                    print(result.stderr)

            else:
                print(f"❌ [{self._timestamp()}] Regeneration failed!")
                print("\nError output:")
                print(result.stderr or result.stdout)

        except subprocess.TimeoutExpired:
            print(f"❌ [{self._timestamp()}] Regeneration timed out!")

        except FileNotFoundError:
            print(f"❌ [{self._timestamp()}] baml command not found!")
            print("Ensure baml is installed: pip install baml-py")

        except Exception as e:
            print(f"❌ [{self._timestamp()}] Unexpected error: {e}")

        finally:
            self.last_regeneration = time.time()
            print(f"\nWatching for changes... (Press Ctrl+C to stop)\n")

    @staticmethod
    def _timestamp() -> str:
        """Get current timestamp string."""
        return datetime.now().strftime("%H:%M:%S")


def validate_environment() -> bool:
    """Validate that required directories and tools exist.

    Returns:
        True if environment is valid, False otherwise
    """
    # Check baml_src directory
    baml_src = Path("baml_src")
    if not baml_src.exists():
        print("❌ ERROR: baml_src/ directory not found!")
        print("Run this script from the project root directory.")
        return False

    if not baml_src.is_dir():
        print("❌ ERROR: baml_src exists but is not a directory!")
        return False

    # Check for .baml files
    baml_files = list(baml_src.glob("*.baml"))
    if not baml_files:
        print("⚠️  WARNING: No .baml files found in baml_src/")
        print("The watcher will start, but there's nothing to watch yet.")

    # Check baml CLI
    try:
        result = subprocess.run(
            ["baml", "--version"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode != 0:
            print("❌ ERROR: baml command failed!")
            return False

        if result.stdout:
            print(f"✅ Found baml CLI: {result.stdout.strip()}")

    except FileNotFoundError:
        print("❌ ERROR: baml command not found!")
        print("Install with: pip install baml-py")
        return False

    except subprocess.TimeoutExpired:
        print("❌ ERROR: baml command timed out!")
        return False

    # Check baml_client directory (will be created if missing)
    baml_client = Path("baml_client")
    if not baml_client.exists():
        print("⚠️  WARNING: baml_client/ not found - will be created on first change")

    return True


def main() -> int:
    """Main entry point for the BAML watcher.

    Returns:
        Exit code (0 for success, 1 for error)
    """
    parser = argparse.ArgumentParser(
        description="Watch BAML source files and auto-regenerate client",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Start watching with default settings
  python scripts/development/watch-baml.py

  # Start with verbose output
  python scripts/development/watch-baml.py --verbose

  # Custom debounce delay (milliseconds)
  python scripts/development/watch-baml.py --debounce 1000

The watcher will run until you press Ctrl+C.
        """,
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    parser.add_argument(
        "--debounce",
        type=int,
        default=500,
        metavar="MS",
        help="Debounce delay in milliseconds (default: 500)",
    )

    args = parser.parse_args()

    # Validate environment
    print("Validating environment...")
    if not validate_environment():
        return 1

    print("\n" + "=" * 70)
    print("BAML Client Auto-Regeneration Watcher")
    print("=" * 70)
    print(f"Watching: baml_src/")
    print(f"Debounce: {args.debounce}ms")
    print(f"Verbose: {args.verbose}")
    print("=" * 70)
    print("\nWatching for changes... (Press Ctrl+C to stop)\n")

    # Create watcher and observer
    event_handler = BAMLWatcher(
        verbose=args.verbose,
        debounce_ms=args.debounce,
    )

    observer = Observer()
    observer.schedule(event_handler, path="baml_src", recursive=True)
    observer.start()

    try:
        # Keep running until interrupted
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n\n" + "=" * 70)
        print("Shutting down watcher...")
        print("=" * 70)
        observer.stop()

    observer.join()

    print("\n✅ Watcher stopped cleanly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
