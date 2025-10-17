#!/usr/bin/env bash

# AI Co-Scientist MCP Server Startup Script
#
# This script starts the FastMCP server for the AI Co-Scientist system.
# The server provides tools, resources, and prompts for AI assistants like
# Claude Desktop and Cursor.
#
# Usage:
#   ./scripts/start-mcp-server.sh [options]
#
# Options:
#   --port PORT       Server port (default: 8080)
#   --host HOST       Server host (default: 0.0.0.0)
#   --config FILE     Configuration file path
#   --dev             Run in development mode (hot reload)
#   --log-level LEVEL Logging level (DEBUG, INFO, WARNING, ERROR)
#   --help            Show this help message

set -e  # Exit on error

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Default configuration
PORT=8080
HOST="0.0.0.0"
CONFIG_FILE=""
DEV_MODE=false
LOG_LEVEL="INFO"

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --port)
            PORT="$2"
            shift 2
            ;;
        --host)
            HOST="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --dev)
            DEV_MODE=true
            shift
            ;;
        --log-level)
            LOG_LEVEL="$2"
            shift 2
            ;;
        --help)
            echo "Usage: $0 [options]"
            echo ""
            echo "Options:"
            echo "  --port PORT       Server port (default: 8080)"
            echo "  --host HOST       Server host (default: 0.0.0.0)"
            echo "  --config FILE     Configuration file path"
            echo "  --dev             Run in development mode (hot reload)"
            echo "  --log-level LEVEL Logging level (DEBUG, INFO, WARNING, ERROR)"
            echo "  --help            Show this help message"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            echo "Use --help for usage information"
            exit 1
            ;;
    esac
done

# Change to project root
cd "$PROJECT_ROOT"

# Check if virtual environment exists
if [[ ! -d ".venv" ]]; then
    echo "❌ Virtual environment not found at .venv"
    echo "   Run: python -m venv .venv && source .venv/bin/activate && pip install -e ."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Check if fastmcp is installed
if ! python -c "import fastmcp" 2>/dev/null; then
    echo "❌ fastmcp not installed"
    echo "   Run: pip install fastmcp"
    exit 1
fi

# Check if project is installed
if ! python -c "import src.mcp.server" 2>/dev/null; then
    echo "❌ Project not installed"
    echo "   Run: pip install -e ."
    exit 1
fi

# Set environment variables
export LOG_LEVEL="$LOG_LEVEL"
export MCP_SERVER_HOST="$HOST"
export MCP_SERVER_PORT="$PORT"

if [[ -n "$CONFIG_FILE" ]]; then
    export MCP_CONFIG_FILE="$CONFIG_FILE"
fi

# Display startup info
echo "🚀 Starting AI Co-Scientist MCP Server"
echo "   Host: $HOST"
echo "   Port: $PORT"
echo "   Log Level: $LOG_LEVEL"
if [[ "$DEV_MODE" == "true" ]]; then
    echo "   Mode: Development (hot reload enabled)"
else
    echo "   Mode: Production"
fi
if [[ -n "$CONFIG_FILE" ]]; then
    echo "   Config: $CONFIG_FILE"
fi
echo ""

# Start server
if [[ "$DEV_MODE" == "true" ]]; then
    # Development mode with hot reload
    python -m fastmcp dev src/mcp/server.py \
        --host "$HOST" \
        --port "$PORT" \
        --reload
else
    # Production mode
    python -m fastmcp run src/mcp/server.py \
        --host "$HOST" \
        --port "$PORT"
fi
