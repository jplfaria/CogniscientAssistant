"""CLI Configuration Module.

This module provides configuration management for the CLI interface, supporting:
- YAML-based configuration files
- Default configuration values
- Configuration validation
- Configuration persistence

Configuration structure:
- API settings (base_url, timeout)
- Authentication settings (mode, client_id)
- LLM provider settings (provider, default_model, base_url)
- Output preferences (default_format, color, pager, table_style)
- Research defaults (hypothesis_count, generation_method, evolution_strategy)
- Logging settings (level, file)
"""

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

import yaml


logger = logging.getLogger(__name__)


@dataclass
class APIConfig:
    """API configuration settings."""

    base_url: str = "https://api.co-scientist.ai"
    timeout: int = 120  # seconds


@dataclass
class AuthConfig:
    """Authentication configuration settings."""

    mode: str = "local"  # "local" or "oauth"
    client_id: str = "co-scientist-cli"
    auth_url: str = "https://auth.co-scientist.ai/authorize"
    token_url: str = "https://auth.co-scientist.ai/token"


@dataclass
class LLMConfig:
    """LLM provider configuration settings."""

    provider: str = "argo"
    default_model: str = "gpt5"  # Must match backend DEFAULT_MODEL (src/config/model_config.py)
    base_url: str = "http://localhost:8000/v1"  # For local development


@dataclass
class OutputConfig:
    """Output preferences."""

    default_format: str = "text"  # "text", "json", "yaml"
    color: str = "auto"  # "auto", "always", "never"
    pager: str = "auto"  # Use pager for long output (less, more)
    table_style: str = "simple"  # "simple", "grid", "fancy_grid"


@dataclass
class ResearchConfig:
    """Research default settings."""

    default_hypothesis_count: int = 20
    default_generation_method: str = "literature_based"
    default_evolution_strategy: str = "refine"


@dataclass
class LoggingConfig:
    """Logging configuration settings."""

    level: str = "INFO"  # "DEBUG", "INFO", "WARNING", "ERROR"
    file: Optional[Path] = None  # Log file path


@dataclass
class CLIConfig:
    """Complete CLI configuration.

    This class manages all configuration for the CLI interface,
    including loading from files, saving to files, and validation.
    """

    api: APIConfig = field(default_factory=APIConfig)
    auth: AuthConfig = field(default_factory=AuthConfig)
    llm: LLMConfig = field(default_factory=LLMConfig)
    output: OutputConfig = field(default_factory=OutputConfig)
    research: ResearchConfig = field(default_factory=ResearchConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)

    @classmethod
    def load(cls, config_path: Path) -> "CLIConfig":
        """Load configuration from YAML file.

        This method:
        1. Reads YAML configuration file
        2. Validates configuration structure
        3. Applies defaults for missing values
        4. Returns CLIConfig instance

        Args:
            config_path: Path to YAML configuration file

        Returns:
            CLIConfig: Loaded configuration instance

        Raises:
            FileNotFoundError: If config file doesn't exist
            ValueError: If configuration is invalid
            yaml.YAMLError: If YAML parsing fails

        Example:
            >>> config = CLIConfig.load(Path("~/.co-scientist/config.yaml"))
            >>> print(config.api.base_url)
            https://api.co-scientist.ai
        """
        if not config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        try:
            # Read YAML file
            with open(config_path, "r") as f:
                config_dict = yaml.safe_load(f)

            if config_dict is None:
                config_dict = {}

            # Validate that it's a dictionary
            if not isinstance(config_dict, dict):
                raise ValueError("Configuration file must contain a YAML dictionary")

            # Create configuration instance from dictionary
            return cls.from_dict(config_dict)

        except yaml.YAMLError as e:
            raise ValueError(f"Invalid YAML in configuration file: {e}")

    @classmethod
    def from_dict(cls, config_dict: dict[str, Any]) -> "CLIConfig":
        """Create CLIConfig from dictionary.

        Args:
            config_dict: Configuration dictionary

        Returns:
            CLIConfig: Configuration instance

        Raises:
            ValueError: If configuration structure is invalid
        """
        # Extract nested configuration sections with defaults
        api_dict = config_dict.get("api", {})
        auth_dict = config_dict.get("auth", {})
        llm_dict = config_dict.get("llm", {})
        output_dict = config_dict.get("output", {})
        research_dict = config_dict.get("research", {})
        logging_dict = config_dict.get("logging", {})

        # Create nested configuration objects
        api = APIConfig(
            base_url=api_dict.get("base_url", "https://api.co-scientist.ai"),
            timeout=api_dict.get("timeout", 120),
        )

        auth = AuthConfig(
            mode=auth_dict.get("mode", "local"),
            client_id=auth_dict.get("client_id", "co-scientist-cli"),
            auth_url=auth_dict.get(
                "auth_url", "https://auth.co-scientist.ai/authorize"
            ),
            token_url=auth_dict.get("token_url", "https://auth.co-scientist.ai/token"),
        )

        llm = LLMConfig(
            provider=llm_dict.get("provider", "argo"),
            default_model=llm_dict.get("default_model", "gpt5"),  # Must match backend default
            base_url=llm_dict.get("base_url", "http://localhost:8000/v1"),
        )

        output = OutputConfig(
            default_format=output_dict.get("default_format", "text"),
            color=output_dict.get("color", "auto"),
            pager=output_dict.get("pager", "auto"),
            table_style=output_dict.get("table_style", "simple"),
        )

        research = ResearchConfig(
            default_hypothesis_count=research_dict.get("default_hypothesis_count", 20),
            default_generation_method=research_dict.get(
                "default_generation_method", "literature_based"
            ),
            default_evolution_strategy=research_dict.get(
                "default_evolution_strategy", "refine"
            ),
        )

        # Handle optional log file path
        log_file = logging_dict.get("file")
        if log_file is not None:
            log_file = Path(log_file).expanduser()

        logging_config = LoggingConfig(
            level=logging_dict.get("level", "INFO"), file=log_file
        )

        return cls(
            api=api,
            auth=auth,
            llm=llm,
            output=output,
            research=research,
            logging=logging_config,
        )

    def save(self, config_path: Path) -> None:
        """Save configuration to YAML file.

        This method:
        1. Converts configuration to dictionary
        2. Writes YAML to file
        3. Sets appropriate file permissions

        Args:
            config_path: Path to save configuration file

        Raises:
            PermissionError: If cannot write to path
            OSError: If I/O error occurs

        Example:
            >>> config = CLIConfig()
            >>> config.api.base_url = "https://custom.api.com"
            >>> config.save(Path("~/.co-scientist/config.yaml"))
        """
        import stat

        # Ensure parent directory exists
        config_path.parent.mkdir(parents=True, exist_ok=True)

        # Convert to dictionary
        config_dict = self.to_dict()

        # Write YAML file
        with open(config_path, "w") as f:
            yaml.safe_dump(
                config_dict, f, default_flow_style=False, sort_keys=False, indent=2
            )

        # Set appropriate permissions (read/write for owner only)
        config_path.chmod(stat.S_IRUSR | stat.S_IWUSR)  # 0600

        logger.info(f"Configuration saved to {config_path}")

    def to_dict(self) -> dict[str, Any]:
        """Convert configuration to dictionary.

        Returns:
            dict: Configuration as dictionary

        Example:
            >>> config = CLIConfig()
            >>> config_dict = config.to_dict()
            >>> print(config_dict["api"]["base_url"])
            https://api.co-scientist.ai
        """
        return {
            "api": {
                "base_url": self.api.base_url,
                "timeout": self.api.timeout,
            },
            "auth": {
                "mode": self.auth.mode,
                "client_id": self.auth.client_id,
                "auth_url": self.auth.auth_url,
                "token_url": self.auth.token_url,
            },
            "llm": {
                "provider": self.llm.provider,
                "default_model": self.llm.default_model,
                "base_url": self.llm.base_url,
            },
            "output": {
                "default_format": self.output.default_format,
                "color": self.output.color,
                "pager": self.output.pager,
                "table_style": self.output.table_style,
            },
            "research": {
                "default_hypothesis_count": self.research.default_hypothesis_count,
                "default_generation_method": self.research.default_generation_method,
                "default_evolution_strategy": self.research.default_evolution_strategy,
            },
            "logging": {
                "level": self.logging.level,
                "file": str(self.logging.file) if self.logging.file else None,
            },
        }

    def validate(self) -> list[str]:
        """Validate configuration values.

        Checks that all configuration values are valid and consistent.

        Returns:
            list[str]: List of validation errors (empty if valid)

        Example:
            >>> config = CLIConfig()
            >>> config.output.default_format = "invalid"
            >>> errors = config.validate()
            >>> print(errors)
            ["Invalid output format: 'invalid'. Valid options: text, json, yaml"]
        """
        errors: list[str] = []

        # Validate API configuration
        if not self.api.base_url:
            errors.append("API base_url cannot be empty")

        if self.api.timeout < 0:
            errors.append("API timeout must be positive")

        # Validate auth configuration
        valid_auth_modes = ["local", "oauth"]
        if self.auth.mode not in valid_auth_modes:
            errors.append(
                f"Invalid auth mode: '{self.auth.mode}'. "
                f"Valid options: {', '.join(valid_auth_modes)}"
            )

        # Validate LLM configuration
        valid_providers = ["argo", "openai", "anthropic", "mock"]
        if self.llm.provider not in valid_providers:
            errors.append(
                f"Invalid LLM provider: '{self.llm.provider}'. "
                f"Valid options: {', '.join(valid_providers)}"
            )

        # Validate output configuration
        valid_formats = ["text", "json", "yaml"]
        if self.output.default_format not in valid_formats:
            errors.append(
                f"Invalid output format: '{self.output.default_format}'. "
                f"Valid options: {', '.join(valid_formats)}"
            )

        valid_color_modes = ["auto", "always", "never"]
        if self.output.color not in valid_color_modes:
            errors.append(
                f"Invalid color mode: '{self.output.color}'. "
                f"Valid options: {', '.join(valid_color_modes)}"
            )

        valid_table_styles = ["simple", "grid", "fancy_grid"]
        if self.output.table_style not in valid_table_styles:
            errors.append(
                f"Invalid table style: '{self.output.table_style}'. "
                f"Valid options: {', '.join(valid_table_styles)}"
            )

        # Validate research configuration
        if self.research.default_hypothesis_count < 1:
            errors.append("Research hypothesis count must be at least 1")

        if self.research.default_hypothesis_count > 100:
            errors.append("Research hypothesis count cannot exceed 100")

        valid_generation_methods = [
            "literature_based",
            "debate",
            "assumptions",
            "expansion",
        ]
        if self.research.default_generation_method not in valid_generation_methods:
            errors.append(
                f"Invalid generation method: '{self.research.default_generation_method}'. "
                f"Valid options: {', '.join(valid_generation_methods)}"
            )

        valid_evolution_strategies = ["refine", "combine", "simplify", "paradigm_shift"]
        if self.research.default_evolution_strategy not in valid_evolution_strategies:
            errors.append(
                f"Invalid evolution strategy: '{self.research.default_evolution_strategy}'. "
                f"Valid options: {', '.join(valid_evolution_strategies)}"
            )

        # Validate logging configuration
        valid_log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if self.logging.level not in valid_log_levels:
            errors.append(
                f"Invalid logging level: '{self.logging.level}'. "
                f"Valid options: {', '.join(valid_log_levels)}"
            )

        # Validate log file path if specified
        if self.logging.file is not None:
            log_file = Path(self.logging.file)
            if log_file.exists() and not log_file.is_file():
                errors.append(f"Log path exists but is not a file: {log_file}")

            # Check if parent directory exists or can be created
            try:
                log_file.parent.mkdir(parents=True, exist_ok=True)
            except (PermissionError, OSError) as e:
                errors.append(f"Cannot create log directory: {e}")

        return errors

    @classmethod
    def create_default(cls, config_path: Optional[Path] = None) -> "CLIConfig":
        """Create a default configuration and optionally save it.

        Args:
            config_path: Optional path to save default configuration

        Returns:
            CLIConfig: Default configuration instance

        Example:
            >>> config = CLIConfig.create_default()
            >>> # Or create and save:
            >>> config = CLIConfig.create_default(Path("~/.co-scientist/config.yaml"))
        """
        config = cls()

        if config_path:
            config.save(config_path)

        return config


def get_default_config_path() -> Path:
    """Get the default configuration file path.

    Returns:
        Path: Default configuration path (~/.co-scientist/config.yaml)

    Example:
        >>> path = get_default_config_path()
        >>> print(path)
        /home/user/.co-scientist/config.yaml
    """
    return Path.home() / ".co-scientist" / "config.yaml"


def load_or_create_default(config_path: Optional[Path] = None) -> CLIConfig:
    """Load configuration from file or create default if not found.

    This convenience function:
    1. Uses provided path or default path
    2. Attempts to load existing configuration
    3. Creates default configuration if file doesn't exist
    4. Validates loaded configuration

    Args:
        config_path: Optional configuration file path

    Returns:
        CLIConfig: Loaded or default configuration

    Raises:
        ValueError: If loaded configuration is invalid

    Example:
        >>> config = load_or_create_default()
        >>> # Uses ~/.co-scientist/config.yaml or creates it
    """
    if config_path is None:
        config_path = get_default_config_path()

    if config_path.exists():
        logger.debug(f"Loading configuration from {config_path}")
        config = CLIConfig.load(config_path)
    else:
        logger.debug(f"Creating default configuration at {config_path}")
        config = CLIConfig.create_default(config_path)

    # Validate configuration
    errors = config.validate()
    if errors:
        error_msg = "\n".join(f"  - {error}" for error in errors)
        raise ValueError(f"Configuration validation failed:\n{error_msg}")

    return config
