"""Unit tests for BAML auto-regeneration watcher.

Tests the watch-baml.py script that provides hot-reloading
capabilities for BAML source files during development.

Phase: 7.5 (Development Workflow Optimization)
"""

import subprocess
import tempfile
import time
from pathlib import Path
from unittest.mock import MagicMock, Mock, patch

import pytest


class TestBAMLWatcher:
    """Test the BAMLWatcher class functionality."""

    @pytest.mark.unit
    def test_watcher_class_exists(self):
        """Test that BAMLWatcher class exists in script."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should define BAMLWatcher class
        assert "class BAMLWatcher" in content
        assert "FileSystemEventHandler" in content

    @pytest.mark.unit
    def test_watcher_has_required_methods(self):
        """Test that BAMLWatcher has required methods."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should have event handlers
        assert "def on_modified" in content
        assert "def on_created" in content
        assert "def on_deleted" in content

        # Should have regeneration logic
        assert "_regenerate_client" in content
        assert "baml generate" in content


class TestBAMLWatcherIntegration:
    """Integration tests for BAML watcher script."""

    @pytest.mark.unit
    def test_script_exists_and_executable(self):
        """Verify watch-baml.py script exists and is executable."""
        script_path = Path("scripts/development/watch-baml.py")
        assert script_path.exists()
        assert script_path.is_file()

        # Check it's executable on Unix systems
        import os
        import stat

        st = os.stat(script_path)
        is_executable = bool(st.st_mode & stat.S_IXUSR)
        assert is_executable

    @pytest.mark.unit
    def test_script_help_output(self):
        """Test that script provides help output."""
        result = subprocess.run(
            ["python", "scripts/development/watch-baml.py", "--help"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0
        assert "BAML" in result.stdout
        assert "--verbose" in result.stdout
        assert "--debounce" in result.stdout

    @pytest.mark.unit
    def test_script_validates_environment(self, tmp_path):
        """Test that script validates environment before running."""
        # Create a fake script that just runs validation
        test_script = tmp_path / "test_validate.py"
        test_script.write_text(
            """
import sys
sys.path.insert(0, './scripts/development')
# This will fail because we're not in project root
try:
    from pathlib import Path
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "watch_baml",
        Path("scripts/development/watch-baml.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.validate_environment()
    sys.exit(0 if result else 1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
"""
        )

        # When run from tmp_path (not project root), should fail
        result = subprocess.run(
            ["python", str(test_script)],
            cwd=str(tmp_path),
            capture_output=True,
            text=True,
        )

        # Expect failure because baml_src doesn't exist in tmp_path
        assert result.returncode != 0


class TestBAMLRegeneration:
    """Test BAML client regeneration functionality."""

    @pytest.mark.unit
    def test_baml_generate_command_available(self):
        """Test that baml generate command is available."""
        result = subprocess.run(
            ["baml", "generate", "--help"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0
        assert "generate" in result.stdout.lower()

    @pytest.mark.unit
    @pytest.mark.slow
    def test_manual_baml_regeneration(self):
        """Test manual BAML client regeneration works."""
        # This is the command the watcher will run
        result = subprocess.run(
            ["baml", "generate", "--from", "./baml_src"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        # Should succeed (warnings are OK)
        assert result.returncode == 0

        # baml_client should exist after generation
        baml_client = Path("baml_client")
        assert baml_client.exists()
        assert baml_client.is_dir()

        # Should contain __init__.py
        init_file = baml_client / "__init__.py"
        assert init_file.exists()

    @pytest.mark.unit
    def test_baml_client_importable_after_regeneration(self):
        """Test that BAML client can be imported after regeneration."""
        # First ensure client is generated
        subprocess.run(
            ["baml", "generate", "--from", "./baml_src"],
            capture_output=True,
            timeout=30,
        )

        # Should be importable
        try:
            from baml_client import b

            assert b is not None
        except ImportError as e:
            pytest.fail(f"Failed to import baml_client: {e}")


class TestWatcherDebouncing:
    """Test debouncing behavior of the watcher."""

    @pytest.mark.unit
    def test_debounce_delay_configuration(self):
        """Test that debounce delay is configurable."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should have configurable debounce
        assert "debounce_ms" in content
        assert "debounce_delay" in content

        # Should convert ms to seconds
        assert "/ 1000" in content or "/ 1000.0" in content

    @pytest.mark.unit
    def test_debounce_in_cli_args(self):
        """Test that debounce is exposed as CLI argument."""
        result = subprocess.run(
            ["python", "scripts/development/watch-baml.py", "--help"],
            capture_output=True,
            text=True,
        )

        assert "--debounce" in result.stdout


class TestWatcherDocumentation:
    """Test that watcher is properly documented."""

    @pytest.mark.unit
    def test_script_has_docstring(self):
        """Test that watch-baml.py has comprehensive docstring."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should have module docstring
        assert '"""' in content
        assert "BAML" in content
        assert "auto-regeneration" in content.lower() or "hot-reload" in content.lower()

    @pytest.mark.unit
    def test_script_has_usage_examples(self):
        """Test that script provides usage examples."""
        result = subprocess.run(
            ["python", "scripts/development/watch-baml.py", "--help"],
            capture_output=True,
            text=True,
        )

        # Should show examples
        assert "example" in result.stdout.lower()

    @pytest.mark.unit
    def test_script_shows_version_info(self):
        """Test that script validates BAML CLI version."""
        # Run validation (will check baml --version)
        result = subprocess.run(
            ["baml", "--version"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 0
        assert len(result.stdout.strip()) > 0


class TestWatcherErrorHandling:
    """Test error handling in the watcher."""

    @pytest.mark.unit
    def test_has_error_handling_for_missing_baml(self):
        """Test that script handles missing baml CLI."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should catch FileNotFoundError
        assert "FileNotFoundError" in content
        assert "baml command not found" in content or "baml not found" in content

    @pytest.mark.unit
    def test_has_validation_function(self):
        """Test that validation function exists."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should have validation function
        assert "def validate_environment" in content
        assert "baml_src" in content


class TestPhase7_5AutoRegeneration:
    """Verify Phase 7.5 auto-regeneration requirements."""

    @pytest.mark.unit
    def test_watcher_script_exists(self):
        """Verify watcher script is in place."""
        script = Path("scripts/development/watch-baml.py")
        assert script.exists()

    @pytest.mark.unit
    def test_watchdog_dependency_installed(self):
        """Verify watchdog is installed."""
        try:
            import watchdog

            assert watchdog is not None
        except ImportError:
            pytest.fail("watchdog is not installed")

    @pytest.mark.unit
    def test_watchdog_in_dev_dependencies(self):
        """Verify watchdog is listed in pyproject.toml dev dependencies."""
        pyproject = Path("pyproject.toml")
        content = pyproject.read_text()

        assert "watchdog" in content
        assert "[project.optional-dependencies]" in content

    @pytest.mark.unit
    def test_auto_regeneration_documented(self):
        """Verify auto-regeneration is documented."""
        script_path = Path("scripts/development/watch-baml.py")
        content = script_path.read_text()

        # Should explain hot-reloading
        assert "hot" in content.lower() or "reload" in content.lower()
        assert "automatic" in content.lower() or "auto" in content.lower()
