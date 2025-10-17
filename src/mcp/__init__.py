"""Model Context Protocol (MCP) Server Module.

This module provides the MCP server interface for the AI Co-Scientist system,
enabling AI assistants like Claude Desktop and Cursor to interact with the
system through structured tool calls.

The MCP server provides:
- Tools: start_research, generate_hypotheses, etc.
- Resources: research://projects/{id}, hypothesis://{id}
- Prompts: research_workflow, hypothesis_analysis
- OAuth 2.1 authentication with PKCE
- Fine-grained scope-based access control
"""

from src.mcp.server import mcp, get_server_config, MCPServerConfig

__all__ = ["mcp", "get_server_config", "MCPServerConfig"]

