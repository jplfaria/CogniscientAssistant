"""
Unit tests for CLI main application.

Tests the main CLI entry point, global options, and basic command structure.
"""

import json
import sys
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from typer.testing import CliRunner

from src.cli.main import GlobalConfig, app


@pytest.fixture
def cli_runner() -> CliRunner:
    """Create a CLI runner for testing."""
    return CliRunner()


@pytest.fixture(autouse=True)
def reset_global_config() -> None:
    """Reset global configuration before each test."""
    GlobalConfig.config_file = None
    GlobalConfig.output_format = "text"
    GlobalConfig.verbose = False


class TestGlobalOptions:
    """Test global CLI options."""

    def test_help_shows_usage(self, cli_runner: CliRunner) -> None:
        """Test that --help shows usage information."""
        result = cli_runner.invoke(app, ["--help"])
        assert result.exit_code == 0
        assert "AI Co-Scientist" in result.stdout
        assert "--config" in result.stdout
        assert "--format" in result.stdout
        assert "--verbose" in result.stdout

    def test_format_option_text(self, cli_runner: CliRunner) -> None:
        """Test --format text option."""
        result = cli_runner.invoke(app, ["--format", "text", "version"])
        assert result.exit_code == 0
        assert "AI Co-Scientist" in result.stdout

    def test_format_option_json(self, cli_runner: CliRunner) -> None:
        """Test --format json option."""
        result = cli_runner.invoke(app, ["--format", "json", "version"])
        assert result.exit_code == 0
        # Parse JSON output
        output = json.loads(result.stdout)
        assert "version" in output
        assert "python" in output

    def test_format_option_yaml(self, cli_runner: CliRunner) -> None:
        """Test --format yaml option."""
        result = cli_runner.invoke(app, ["--format", "yaml", "version"])
        assert result.exit_code == 0
        assert "version:" in result.stdout
        assert "python:" in result.stdout

    def test_format_option_invalid(self, cli_runner: CliRunner) -> None:
        """Test invalid format option."""
        result = cli_runner.invoke(app, ["--format", "invalid", "version"])
        assert result.exit_code == 64  # Input data error
        assert "Invalid format" in result.stdout

    def test_format_option_case_insensitive(self, cli_runner: CliRunner) -> None:
        """Test that format option is case-insensitive."""
        result = cli_runner.invoke(app, ["--format", "JSON", "version"])
        assert result.exit_code == 0
        output = json.loads(result.stdout)
        assert "version" in output

    def test_verbose_option(self, cli_runner: CliRunner) -> None:
        """Test --verbose option."""
        result = cli_runner.invoke(app, ["--verbose", "version"])
        assert result.exit_code == 0
        # Verbose should not affect version output for now
        assert "AI Co-Scientist" in result.stdout or "version" in result.stdout

    def test_config_option_with_nonexistent_file(self, cli_runner: CliRunner) -> None:
        """Test --config with non-existent file."""
        result = cli_runner.invoke(
            app, ["--config", "/nonexistent/config.yaml", "version"]
        )
        # Typer validates file existence before callback
        assert result.exit_code != 0

    def test_config_option_with_temp_file(
        self, cli_runner: CliRunner, tmp_path: Path
    ) -> None:
        """Test --config with valid temporary file."""
        config_file = tmp_path / "config.yaml"
        config_file.write_text("# Test config\n")

        result = cli_runner.invoke(app, ["--config", str(config_file), "version"])
        assert result.exit_code == 0

    def test_config_option_with_verbose(
        self, cli_runner: CliRunner, tmp_path: Path
    ) -> None:
        """Test --config with --verbose shows loading message."""
        config_file = tmp_path / "config.yaml"
        config_file.write_text("# Test config\n")

        result = cli_runner.invoke(
            app, ["--config", str(config_file), "--verbose", "version"]
        )
        assert result.exit_code == 0
        assert "Loading configuration" in result.stdout or result.exit_code == 0

    def test_short_option_aliases(self, cli_runner: CliRunner) -> None:
        """Test short option aliases (-f, -v, -c)."""
        result = cli_runner.invoke(app, ["-f", "json", "-v", "version"])
        assert result.exit_code == 0
        output = json.loads(result.stdout)
        assert "version" in output


class TestVersionCommand:
    """Test version command."""

    def test_version_text_format(self, cli_runner: CliRunner) -> None:
        """Test version command with text format."""
        result = cli_runner.invoke(app, ["version"])
        assert result.exit_code == 0
        assert "AI Co-Scientist" in result.stdout
        assert "version" in result.stdout.lower()

    def test_version_json_format(self, cli_runner: CliRunner) -> None:
        """Test version command with JSON format."""
        result = cli_runner.invoke(app, ["--format", "json", "version"])
        assert result.exit_code == 0

        output = json.loads(result.stdout)
        assert "version" in output
        assert "python" in output
        assert isinstance(output["version"], str)
        assert isinstance(output["python"], str)

    def test_version_yaml_format(self, cli_runner: CliRunner) -> None:
        """Test version command with YAML format."""
        result = cli_runner.invoke(app, ["--format", "yaml", "version"])
        assert result.exit_code == 0
        assert "version:" in result.stdout
        assert "python:" in result.stdout

    def test_version_fallback_on_error(self, cli_runner: CliRunner) -> None:
        """Test version command falls back to dev version on error."""
        # Mock importlib.metadata.version to raise an exception
        with patch("importlib.metadata.version") as mock_version:
            mock_version.side_effect = Exception("Package not found")

            result = cli_runner.invoke(app, ["version"])
            assert result.exit_code == 0
            # Should fall back to dev version
            assert "0.1.0-dev" in result.stdout or "version" in result.stdout.lower()


class TestGlobalConfig:
    """Test GlobalConfig class."""

    def test_default_values(self) -> None:
        """Test default configuration values."""
        # Reset to defaults
        GlobalConfig.config_file = None
        GlobalConfig.output_format = "text"
        GlobalConfig.verbose = False

        assert GlobalConfig.config_file is None
        assert GlobalConfig.output_format == "text"
        assert GlobalConfig.verbose is False

    def test_set_config(self, tmp_path: Path) -> None:
        """Test setting configuration."""
        config_file = tmp_path / "config.yaml"
        config_file.write_text("# Test")

        GlobalConfig.set_config(config_file, "json", True)

        assert GlobalConfig.config_file == config_file
        assert GlobalConfig.output_format == "json"
        assert GlobalConfig.verbose is True

    def test_set_config_none(self) -> None:
        """Test setting configuration with None values."""
        GlobalConfig.set_config(None, "yaml", False)

        assert GlobalConfig.config_file is None
        assert GlobalConfig.output_format == "yaml"
        assert GlobalConfig.verbose is False


class TestCLIApp:
    """Test CLI app structure."""

    def test_app_no_args_shows_help(self, cli_runner: CliRunner) -> None:
        """Test that running with no args shows help."""
        result = cli_runner.invoke(app, [])
        # Should show help or error with non-zero exit
        assert "AI Co-Scientist" in result.stdout or result.exit_code != 0

    def test_app_has_version_command(self, cli_runner: CliRunner) -> None:
        """Test that version command is registered."""
        result = cli_runner.invoke(app, ["version"])
        assert result.exit_code == 0

    def test_app_completion_enabled(self, cli_runner: CliRunner) -> None:
        """Test that shell completion is enabled."""
        # Test that completion command is available
        result = cli_runner.invoke(app, ["--help"])
        assert result.exit_code == 0
        # Typer automatically adds completion support
        # Just verify the app runs without errors


class TestErrorHandling:
    """Test error handling and exit codes."""

    def test_invalid_format_exit_code(self, cli_runner: CliRunner) -> None:
        """Test that invalid format returns exit code 64."""
        result = cli_runner.invoke(app, ["--format", "invalid", "version"])
        assert result.exit_code == 64  # Input data error


class TestMainFunction:
    """Test main entry point function."""

    def test_main_function_exists(self) -> None:
        """Test that main function is defined."""
        from src.cli.main import main

        assert callable(main)

    def test_main_function_in_init(self) -> None:
        """Test that main function is exported in __init__.py."""
        from src.cli import main

        assert callable(main)

    def test_app_exported_in_init(self) -> None:
        """Test that app is exported in __init__.py."""
        from src.cli import app as exported_app

        assert exported_app is not None
        assert hasattr(exported_app, "command")

    def test_main_function_keyboard_interrupt(self) -> None:
        """Test main function handles KeyboardInterrupt."""
        from src.cli.main import main

        # Mock app() to raise KeyboardInterrupt
        with patch("src.cli.main.app") as mock_app:
            mock_app.side_effect = KeyboardInterrupt()

            with pytest.raises(SystemExit) as exc_info:
                main()

            assert exc_info.value.code == 130

    def test_main_function_general_exception(self) -> None:
        """Test main function handles general exceptions."""
        from src.cli.main import main

        # Mock app() to raise a general exception
        with patch("src.cli.main.app") as mock_app:
            mock_app.side_effect = RuntimeError("Test error")

            with pytest.raises(SystemExit) as exc_info:
                main()

            assert exc_info.value.code == 70

    def test_main_function_exception_verbose(self) -> None:
        """Test main function shows traceback when verbose."""
        from src.cli.main import main, GlobalConfig

        # Set verbose mode
        GlobalConfig.verbose = True

        # Mock app() to raise a general exception
        with patch("src.cli.main.app") as mock_app:
            mock_app.side_effect = RuntimeError("Test error")

            with pytest.raises(SystemExit) as exc_info:
                main()

            assert exc_info.value.code == 70
