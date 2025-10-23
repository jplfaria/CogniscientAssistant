"""Unit tests for CLI configuration module.

Tests the CLIConfig class including:
- Loading configuration from YAML files
- Saving configuration to YAML files
- Configuration validation
- Default configuration creation
- Dictionary conversion (to_dict/from_dict)
"""

import tempfile
from pathlib import Path

import pytest
import yaml

from src.cli.config import (
    CLIConfig,
    APIConfig,
    AuthConfig,
    LLMConfig,
    OutputConfig,
    ResearchConfig,
    LoggingConfig,
    get_default_config_path,
    load_or_create_default,
)


class TestAPIConfig:
    """Test APIConfig dataclass."""

    def test_api_config_defaults(self) -> None:
        """Test APIConfig default values."""
        config = APIConfig()

        assert config.base_url == "https://api.co-scientist.ai"
        assert config.timeout == 120

    def test_api_config_custom_values(self) -> None:
        """Test APIConfig with custom values."""
        config = APIConfig(base_url="https://custom.api.com", timeout=60)

        assert config.base_url == "https://custom.api.com"
        assert config.timeout == 60


class TestAuthConfig:
    """Test AuthConfig dataclass."""

    def test_auth_config_defaults(self) -> None:
        """Test AuthConfig default values."""
        config = AuthConfig()

        assert config.mode == "local"
        assert config.client_id == "co-scientist-cli"
        assert config.auth_url == "https://auth.co-scientist.ai/authorize"
        assert config.token_url == "https://auth.co-scientist.ai/token"

    def test_auth_config_oauth_mode(self) -> None:
        """Test AuthConfig with OAuth mode."""
        config = AuthConfig(mode="oauth", client_id="custom-client")

        assert config.mode == "oauth"
        assert config.client_id == "custom-client"


class TestLLMConfig:
    """Test LLMConfig dataclass."""

    def test_llm_config_defaults(self) -> None:
        """Test LLMConfig default values."""
        config = LLMConfig()

        assert config.provider == "argo"
        assert config.default_model == "gpt5"  # Updated to gpt5 (current default)
        assert config.base_url == "http://localhost:8000/v1"

    def test_llm_config_custom_provider(self) -> None:
        """Test LLMConfig with custom provider."""
        config = LLMConfig(provider="openai", default_model="gpt-4")

        assert config.provider == "openai"
        assert config.default_model == "gpt-4"


class TestOutputConfig:
    """Test OutputConfig dataclass."""

    def test_output_config_defaults(self) -> None:
        """Test OutputConfig default values."""
        config = OutputConfig()

        assert config.default_format == "text"
        assert config.color == "auto"
        assert config.pager == "auto"
        assert config.table_style == "simple"

    def test_output_config_json_format(self) -> None:
        """Test OutputConfig with JSON format."""
        config = OutputConfig(default_format="json", color="never")

        assert config.default_format == "json"
        assert config.color == "never"


class TestResearchConfig:
    """Test ResearchConfig dataclass."""

    def test_research_config_defaults(self) -> None:
        """Test ResearchConfig default values."""
        config = ResearchConfig()

        assert config.default_hypothesis_count == 20
        assert config.default_generation_method == "literature_based"
        assert config.default_evolution_strategy == "refine"

    def test_research_config_custom_values(self) -> None:
        """Test ResearchConfig with custom values."""
        config = ResearchConfig(
            default_hypothesis_count=50,
            default_generation_method="debate",
            default_evolution_strategy="paradigm_shift",
        )

        assert config.default_hypothesis_count == 50
        assert config.default_generation_method == "debate"
        assert config.default_evolution_strategy == "paradigm_shift"


class TestLoggingConfig:
    """Test LoggingConfig dataclass."""

    def test_logging_config_defaults(self) -> None:
        """Test LoggingConfig default values."""
        config = LoggingConfig()

        assert config.level == "INFO"
        assert config.file is None

    def test_logging_config_with_file(self) -> None:
        """Test LoggingConfig with log file."""
        log_file = Path("/tmp/test.log")
        config = LoggingConfig(level="DEBUG", file=log_file)

        assert config.level == "DEBUG"
        assert config.file == log_file


class TestCLIConfig:
    """Test CLIConfig main class."""

    def test_cli_config_defaults(self) -> None:
        """Test CLIConfig with all default values."""
        config = CLIConfig()

        assert isinstance(config.api, APIConfig)
        assert isinstance(config.auth, AuthConfig)
        assert isinstance(config.llm, LLMConfig)
        assert isinstance(config.output, OutputConfig)
        assert isinstance(config.research, ResearchConfig)
        assert isinstance(config.logging, LoggingConfig)

        # Spot check some defaults
        assert config.api.base_url == "https://api.co-scientist.ai"
        assert config.auth.mode == "local"
        assert config.llm.provider == "argo"
        assert config.output.default_format == "text"
        assert config.research.default_hypothesis_count == 20
        assert config.logging.level == "INFO"

    def test_cli_config_to_dict(self) -> None:
        """Test converting CLIConfig to dictionary."""
        config = CLIConfig()
        config_dict = config.to_dict()

        assert isinstance(config_dict, dict)
        assert "api" in config_dict
        assert "auth" in config_dict
        assert "llm" in config_dict
        assert "output" in config_dict
        assert "research" in config_dict
        assert "logging" in config_dict

        # Check nested structure
        assert config_dict["api"]["base_url"] == "https://api.co-scientist.ai"
        assert config_dict["auth"]["mode"] == "local"
        assert config_dict["llm"]["provider"] == "argo"

    def test_cli_config_from_dict(self) -> None:
        """Test creating CLIConfig from dictionary."""
        config_dict = {
            "api": {"base_url": "https://custom.api.com", "timeout": 60},
            "auth": {"mode": "oauth", "client_id": "custom-client"},
            "llm": {"provider": "openai", "default_model": "gpt-4"},
            "output": {"default_format": "json"},
            "research": {"default_hypothesis_count": 30},
            "logging": {"level": "DEBUG"},
        }

        config = CLIConfig.from_dict(config_dict)

        assert config.api.base_url == "https://custom.api.com"
        assert config.api.timeout == 60
        assert config.auth.mode == "oauth"
        assert config.auth.client_id == "custom-client"
        assert config.llm.provider == "openai"
        assert config.llm.default_model == "gpt-4"
        assert config.output.default_format == "json"
        assert config.research.default_hypothesis_count == 30
        assert config.logging.level == "DEBUG"

    def test_cli_config_from_empty_dict(self) -> None:
        """Test creating CLIConfig from empty dictionary uses defaults."""
        config = CLIConfig.from_dict({})

        # Should use all defaults
        assert config.api.base_url == "https://api.co-scientist.ai"
        assert config.auth.mode == "local"
        assert config.llm.provider == "argo"

    def test_cli_config_save_and_load(self) -> None:
        """Test saving and loading configuration."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            # Create config with custom values
            original_config = CLIConfig()
            original_config.api.base_url = "https://custom.api.com"
            original_config.auth.mode = "oauth"
            original_config.llm.provider = "openai"
            original_config.output.default_format = "json"
            original_config.research.default_hypothesis_count = 30

            # Save configuration
            original_config.save(config_path)

            # Verify file exists
            assert config_path.exists()

            # Load configuration
            loaded_config = CLIConfig.load(config_path)

            # Verify values match
            assert loaded_config.api.base_url == "https://custom.api.com"
            assert loaded_config.auth.mode == "oauth"
            assert loaded_config.llm.provider == "openai"
            assert loaded_config.output.default_format == "json"
            assert loaded_config.research.default_hypothesis_count == 30

    def test_cli_config_load_nonexistent_file(self) -> None:
        """Test loading configuration from nonexistent file raises error."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "nonexistent.yaml"

            with pytest.raises(FileNotFoundError, match="Configuration file not found"):
                CLIConfig.load(config_path)

    def test_cli_config_load_invalid_yaml(self) -> None:
        """Test loading invalid YAML raises error."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "invalid.yaml"

            # Write invalid YAML
            config_path.write_text("invalid: yaml: content: [")

            with pytest.raises(ValueError, match="Invalid YAML"):
                CLIConfig.load(config_path)

    def test_cli_config_load_non_dict_yaml(self) -> None:
        """Test loading non-dictionary YAML raises error."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "list.yaml"

            # Write YAML list instead of dict
            config_path.write_text("- item1\n- item2")

            with pytest.raises(ValueError, match="must contain a YAML dictionary"):
                CLIConfig.load(config_path)

    def test_cli_config_save_creates_parent_directory(self) -> None:
        """Test saving configuration creates parent directories."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "subdir" / "config.yaml"

            config = CLIConfig()
            config.save(config_path)

            assert config_path.exists()
            assert config_path.parent.exists()

    def test_cli_config_save_sets_permissions(self) -> None:
        """Test saving configuration sets restrictive permissions."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            config = CLIConfig()
            config.save(config_path)

            # Check permissions (0600 = read/write for owner only)
            import stat

            mode = config_path.stat().st_mode
            # Owner should have read and write
            assert mode & stat.S_IRUSR
            assert mode & stat.S_IWUSR
            # Group and others should have no permissions
            assert not (mode & stat.S_IRGRP)
            assert not (mode & stat.S_IWGRP)
            assert not (mode & stat.S_IROTH)
            assert not (mode & stat.S_IWOTH)


class TestCLIConfigValidation:
    """Test CLIConfig validation methods."""

    def test_validate_default_config(self) -> None:
        """Test validating default configuration passes."""
        config = CLIConfig()
        errors = config.validate()

        assert errors == []

    def test_validate_empty_api_base_url(self) -> None:
        """Test validation fails for empty API base URL."""
        config = CLIConfig()
        config.api.base_url = ""

        errors = config.validate()

        assert len(errors) > 0
        assert any("base_url cannot be empty" in error for error in errors)

    def test_validate_negative_api_timeout(self) -> None:
        """Test validation fails for negative API timeout."""
        config = CLIConfig()
        config.api.timeout = -1

        errors = config.validate()

        assert len(errors) > 0
        assert any("timeout must be positive" in error for error in errors)

    def test_validate_invalid_auth_mode(self) -> None:
        """Test validation fails for invalid auth mode."""
        config = CLIConfig()
        config.auth.mode = "invalid"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid auth mode" in error for error in errors)

    def test_validate_invalid_llm_provider(self) -> None:
        """Test validation fails for invalid LLM provider."""
        config = CLIConfig()
        config.llm.provider = "unknown"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid LLM provider" in error for error in errors)

    def test_validate_invalid_output_format(self) -> None:
        """Test validation fails for invalid output format."""
        config = CLIConfig()
        config.output.default_format = "xml"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid output format" in error for error in errors)

    def test_validate_invalid_color_mode(self) -> None:
        """Test validation fails for invalid color mode."""
        config = CLIConfig()
        config.output.color = "sometimes"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid color mode" in error for error in errors)

    def test_validate_invalid_table_style(self) -> None:
        """Test validation fails for invalid table style."""
        config = CLIConfig()
        config.output.table_style = "fancy"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid table style" in error for error in errors)

    def test_validate_hypothesis_count_too_low(self) -> None:
        """Test validation fails for hypothesis count < 1."""
        config = CLIConfig()
        config.research.default_hypothesis_count = 0

        errors = config.validate()

        assert len(errors) > 0
        assert any("hypothesis count must be at least 1" in error for error in errors)

    def test_validate_hypothesis_count_too_high(self) -> None:
        """Test validation fails for hypothesis count > 100."""
        config = CLIConfig()
        config.research.default_hypothesis_count = 101

        errors = config.validate()

        assert len(errors) > 0
        assert any("hypothesis count cannot exceed 100" in error for error in errors)

    def test_validate_invalid_generation_method(self) -> None:
        """Test validation fails for invalid generation method."""
        config = CLIConfig()
        config.research.default_generation_method = "random"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid generation method" in error for error in errors)

    def test_validate_invalid_evolution_strategy(self) -> None:
        """Test validation fails for invalid evolution strategy."""
        config = CLIConfig()
        config.research.default_evolution_strategy = "mutate"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid evolution strategy" in error for error in errors)

    def test_validate_invalid_log_level(self) -> None:
        """Test validation fails for invalid log level."""
        config = CLIConfig()
        config.logging.level = "TRACE"

        errors = config.validate()

        assert len(errors) > 0
        assert any("Invalid logging level" in error for error in errors)

    def test_validate_multiple_errors(self) -> None:
        """Test validation returns all errors."""
        config = CLIConfig()
        config.api.base_url = ""
        config.auth.mode = "invalid"
        config.output.default_format = "xml"

        errors = config.validate()

        # Should have at least 3 errors
        assert len(errors) >= 3


class TestCLIConfigHelpers:
    """Test helper functions."""

    def test_get_default_config_path(self) -> None:
        """Test getting default config path."""
        path = get_default_config_path()

        assert isinstance(path, Path)
        assert path.name == "config.yaml"
        assert ".co-scientist" in str(path)

    def test_create_default_config(self) -> None:
        """Test creating default configuration."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            config = CLIConfig.create_default(config_path)

            # Config created with defaults
            assert config.api.base_url == "https://api.co-scientist.ai"

            # File saved
            assert config_path.exists()

    def test_create_default_config_without_path(self) -> None:
        """Test creating default configuration without saving."""
        config = CLIConfig.create_default()

        # Config created with defaults
        assert config.api.base_url == "https://api.co-scientist.ai"

    def test_load_or_create_default_loads_existing(self) -> None:
        """Test load_or_create_default loads existing configuration."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            # Create existing config
            original = CLIConfig()
            original.api.base_url = "https://custom.api.com"
            original.save(config_path)

            # Load or create should load existing
            loaded = load_or_create_default(config_path)

            assert loaded.api.base_url == "https://custom.api.com"

    def test_load_or_create_default_creates_new(self) -> None:
        """Test load_or_create_default creates new configuration."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            # Should create new config with defaults
            config = load_or_create_default(config_path)

            assert config.api.base_url == "https://api.co-scientist.ai"
            assert config_path.exists()

    def test_load_or_create_default_validates(self) -> None:
        """Test load_or_create_default validates configuration."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"

            # Create invalid config
            invalid_dict = {"output": {"default_format": "invalid"}}
            with open(config_path, "w") as f:
                yaml.safe_dump(invalid_dict, f)

            # Should raise validation error
            with pytest.raises(ValueError, match="Configuration validation failed"):
                load_or_create_default(config_path)


class TestCLIConfigRoundTrip:
    """Test round-trip conversion (config -> dict -> config)."""

    def test_roundtrip_default_config(self) -> None:
        """Test round-trip conversion of default config."""
        original = CLIConfig()

        # Convert to dict and back
        config_dict = original.to_dict()
        restored = CLIConfig.from_dict(config_dict)

        # Should be identical
        assert restored.api.base_url == original.api.base_url
        assert restored.auth.mode == original.auth.mode
        assert restored.llm.provider == original.llm.provider
        assert restored.output.default_format == original.output.default_format
        assert (
            restored.research.default_hypothesis_count
            == original.research.default_hypothesis_count
        )
        assert restored.logging.level == original.logging.level

    def test_roundtrip_custom_config(self) -> None:
        """Test round-trip conversion of custom config."""
        original = CLIConfig()
        original.api.base_url = "https://custom.api.com"
        original.auth.mode = "oauth"
        original.llm.provider = "openai"
        original.llm.default_model = "gpt-4"
        original.output.default_format = "json"
        original.research.default_hypothesis_count = 50

        # Convert to dict and back
        config_dict = original.to_dict()
        restored = CLIConfig.from_dict(config_dict)

        # Should match custom values
        assert restored.api.base_url == "https://custom.api.com"
        assert restored.auth.mode == "oauth"
        assert restored.llm.provider == "openai"
        assert restored.llm.default_model == "gpt-4"
        assert restored.output.default_format == "json"
        assert restored.research.default_hypothesis_count == 50

    def test_roundtrip_with_log_file(self) -> None:
        """Test round-trip conversion with log file path."""
        original = CLIConfig()
        original.logging.file = Path("/tmp/test.log")

        # Convert to dict and back
        config_dict = original.to_dict()
        restored = CLIConfig.from_dict(config_dict)

        # Log file should be restored as Path
        assert restored.logging.file == Path("/tmp/test.log")
