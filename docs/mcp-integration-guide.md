# AI Co-Scientist MCP Integration Guide

**Version**: 1.0.0
**Last Updated**: October 2025
**MCP Spec Version**: March 2025

## Table of Contents

1. [Introduction](#introduction)
2. [What is MCP?](#what-is-mcp)
3. [Installation & Setup](#installation--setup)
4. [Claude Desktop Integration](#claude-desktop-integration)
5. [Cursor Integration](#cursor-integration)
6. [Authentication](#authentication)
7. [Available Tools](#available-tools)
8. [Available Resources](#available-resources)
9. [Prompt Templates](#prompt-templates)
10. [Workflow Examples](#workflow-examples)
11. [Troubleshooting](#troubleshooting)

## Introduction

The AI Co-Scientist MCP (Model Context Protocol) server enables AI assistants like Claude Desktop and Cursor to interact with the research system through structured tool calls. This guide covers setup, authentication, and usage patterns.

### Who Should Use MCP?

The MCP server is ideal for:

- **Researchers** using Claude Desktop or Cursor for daily work
- **Teams** needing AI-mediated research workflows
- **AI assistants** requiring structured access to research tools
- **Integrators** building custom MCP clients

### Key Benefits

- **Guided workflows** through prompt templates
- **Embedded expertise** in tool descriptions
- **Natural discovery** - AI learns tools automatically
- **Fine-grained security** with OAuth 2.1 and scopes
- **Rate limiting** to prevent abuse

## What is MCP?

The Model Context Protocol (MCP) is an open standard for connecting AI assistants to external tools and data sources.

### Core Concepts

**Tools**: Functions that AI assistants can call (like starting research, generating hypotheses)

**Resources**: Data that AI assistants can read (like research projects, hypotheses)

**Prompts**: Templates that guide AI assistants through workflows

**Authentication**: OAuth 2.1 with PKCE for secure access

### MCP Architecture

```
┌─────────────────┐
│  Claude Desktop │
│   or Cursor     │
└────────┬────────┘
         │ MCP Protocol (JSON-RPC 2.0)
         │
┌────────▼────────┐
│  MCP Server     │
│  (FastMCP)      │
└────────┬────────┘
         │
┌────────▼────────┐
│ AI Co-Scientist │
│  Business Logic │
└─────────────────┘
```

## Installation & Setup

### Prerequisites

- Python 3.11 or higher
- AI Co-Scientist system installed
- Claude Desktop or Cursor (for testing)

### Install MCP Server

```bash
# Install co-scientist with MCP support
pip install co-scientist[mcp]

# Or install from source
git clone https://github.com/co-scientist/co-scientist.git
cd co-scientist
pip install -e ".[mcp]"
```

### Verify Installation

```bash
# Check MCP server is available
python -m src.mcp.server --version
# Output: AI Co-Scientist MCP Server v1.0.0

# List available tools
python -m src.mcp.server --list-tools
# Output: start_research, get_research_status, generate_hypotheses, ...
```

### Start MCP Server

#### Local Development

```bash
# Start server on default port (8080)
python -m src.mcp.server

# Or use custom port
python -m src.mcp.server --port 9000

# With debug logging
python -m src.mcp.server --log-level DEBUG
```

#### Docker Deployment

```bash
# Pull Docker image
docker pull co-scientist/mcp:latest

# Run container
docker run -p 8080:8080 co-scientist/mcp:latest

# With environment variables
docker run -p 8080:8080 \
  -e DATABASE_URL=postgresql://... \
  -e AUTH_MODE=oauth \
  co-scientist/mcp:latest
```

#### Kubernetes Deployment

```bash
# Apply deployment manifest
kubectl apply -f deployments/mcp-server.yaml

# Check status
kubectl get pods -l app=co-scientist-mcp

# Get service URL
kubectl get svc co-scientist-mcp
```

## Claude Desktop Integration

### Configuration

Add the MCP server to Claude Desktop's configuration file.

**Location**:
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- Linux: `~/.config/claude/claude_desktop_config.json`

**Configuration**:

```json
{
  "mcpServers": {
    "co-scientist": {
      "url": "http://localhost:8080",
      "auth": {
        "type": "oauth2",
        "clientId": "claude-desktop-abc123",
        "scopes": [
          "research:read",
          "research:write",
          "hypotheses:generate",
          "hypotheses:evolve",
          "reviews:read",
          "reviews:write"
        ]
      },
      "description": "AI-powered scientific hypothesis generation and evaluation system",
      "icon": "https://co-scientist.ai/icon.png"
    }
  }
}
```

### OAuth Setup

When you first use the MCP server, Claude Desktop will prompt you to authenticate:

1. **Authorization Request**: Claude opens browser to authorization URL
2. **User Login**: You authenticate with your credentials
3. **Authorization**: You approve requested scopes
4. **Token Exchange**: Claude receives access token
5. **Ready**: MCP tools now available

### Using Tools in Claude Desktop

Once configured, you can interact naturally:

**User**: "Help me find new treatments for liver fibrosis using AI Co-Scientist"

**Claude** uses `start_research` tool automatically:

```json
{
  "goal": "Find novel therapeutic targets for liver fibrosis",
  "domain": "biology",
  "hypothesis_count": 30
}
```

**Response**:
```json
{
  "research_id": "res_abc123",
  "goal": "Find novel therapeutic targets for liver fibrosis",
  "domain": "biology",
  "status": "initializing",
  "estimated_time_hours": 2.5
}
```

**Claude**: "I've started a research project to find novel therapeutic targets for liver fibrosis. The research ID is res_abc123. The system is currently initializing and will generate 30 hypotheses over approximately 2.5 hours. I'll check the status in a moment."

### Reading Resources

Claude can read resources directly:

**User**: "Show me the top hypotheses for project res_abc123"

**Claude** reads resource: `research://projects/res_abc123`

**Content**:
```markdown
# Research Project: res_abc123

## Goal
Find novel therapeutic targets for liver fibrosis

## Status
active (78% complete)

## Top Hypotheses
1. **Target KDM4A demethylase** (ELO: 1432)
   Based on literature showing KDM4A upregulation...
```

**Claude**: "I can see your research is 78% complete with the top hypothesis targeting KDM4A demethylase with an ELO score of 1432. Would you like me to review this hypothesis in more detail?"

## Cursor Integration

### Configuration

Add to Cursor's settings (`~/.cursor/settings.json`):

```json
{
  "mcp.servers": {
    "co-scientist": {
      "url": "http://localhost:8080",
      "auth": {
        "type": "oauth2",
        "clientId": "cursor-xyz789",
        "scopes": [
          "research:read",
          "research:write",
          "hypotheses:generate"
        ]
      }
    }
  }
}
```

### Using in Cursor

Tools are available via the command palette or natural language:

**User** (in Cursor): "Start research on AML treatments"

**Cursor AI** uses `start_research` tool:
```json
{
  "goal": "Find novel therapeutic targets for acute myeloid leukemia",
  "domain": "oncology"
}
```

## Authentication

### OAuth 2.1 with PKCE

The MCP server uses OAuth 2.1 with PKCE (Proof Key for Code Exchange) for secure authentication without client secrets.

#### Authorization Flow

```
┌───────────┐                                  ┌────────────┐
│  Client   │                                  │   Auth     │
│ (Claude)  │                                  │  Server    │
└─────┬─────┘                                  └──────┬─────┘
      │                                               │
      │ 1. Generate code_verifier (random)           │
      │    code_challenge = SHA256(code_verifier)    │
      │                                               │
      │ 2. Authorization Request                     │
      │    + client_id                               │
      │    + code_challenge                          │
      │    + scopes                                  │
      ├──────────────────────────────────────────────>│
      │                                               │
      │ 3. User authorizes in browser                │
      │                                               │
      │ 4. Authorization Code                        │
      │<──────────────────────────────────────────────┤
      │                                               │
      │ 5. Token Request                             │
      │    + code                                    │
      │    + code_verifier                           │
      ├──────────────────────────────────────────────>│
      │                                               │
      │ 6. Access Token + Refresh Token              │
      │<──────────────────────────────────────────────┤
```

#### Scopes

Fine-grained permissions control access:

**Read Scopes**:
- `research:read` - Read research projects and status
- `hypotheses:read` - Read hypotheses
- `reviews:read` - Read reviews

**Write Scopes**:
- `research:write` - Create and modify research projects
- `hypotheses:generate` - Generate new hypotheses
- `hypotheses:evolve` - Evolve hypotheses
- `reviews:write` - Create reviews

**Admin**:
- `admin` - Full system access

#### Token Management

**Access Tokens**:
- Short-lived (1 hour)
- JWT format with signature validation
- Automatically refreshed by client

**Refresh Tokens**:
- Long-lived (30 days)
- Rotated on each use
- Securely stored by client

### Local Development Authentication

For local development without OAuth server:

```bash
# Start server with local auth mode
python -m src.mcp.server --auth-mode local

# Create local user
python -m src.mcp.create_user \
  --username researcher@example.com \
  --password secure_password
```

## Available Tools

### Research Management

#### `start_research`

Start a new research project.

**Parameters**:
- `goal` (string, required): Research objective
- `domain` (string, optional): Scientific domain
- `hypothesis_count` (int, optional): Number to generate [default: 20]

**Returns**:
```json
{
  "research_id": "res_abc123",
  "goal": "Find treatments...",
  "domain": "biology",
  "status": "initializing",
  "estimated_time_hours": 2.5
}
```

**Required Scopes**: `research:write`

**Example**:
```
User: Start research on liver fibrosis treatments
Claude uses start_research("Find treatments for liver fibrosis", "biology", 30)
```

---

#### `get_research_status`

Get current status of a research project.

**Parameters**:
- `research_id` (string, required): Research project ID

**Returns**:
```json
{
  "research_id": "res_abc123",
  "goal": "Find treatments...",
  "status": "active",
  "progress": 0.67,
  "hypotheses_generated": 47,
  "hypotheses_reviewed": 35,
  "top_hypothesis": {
    "id": "hyp_def456",
    "summary": "Target KDM4A...",
    "elo_score": 1432
  }
}
```

**Required Scopes**: `research:read`

---

#### `list_research_projects`

List all research projects for authenticated user.

**Parameters**:
- `status` (string, optional): Filter by status
- `limit` (int, optional): Max results [default: 20]

**Returns**: List of research project summaries

**Required Scopes**: `research:read`

---

### Hypothesis Operations

#### `generate_hypotheses`

Generate new hypotheses for a research project.

**Parameters**:
- `research_id` (string, required): Research project ID
- `count` (int, optional): Number to generate [default: 10, max: 50]
- `method` (string, optional): Generation method [default: literature_based]

**Methods**:
- `literature_based` - Extract from literature
- `debate` - Simulated expert debate
- `assumptions` - Challenge assumptions
- `expansion` - Expand on existing hypotheses

**Returns**: List of generated hypotheses

**Required Scopes**: `hypotheses:generate`

---

#### `evolve_hypothesis`

Evolve an existing hypothesis.

**Parameters**:
- `hypothesis_id` (string, required): Hypothesis to evolve
- `strategy` (string, optional): Evolution strategy [default: refine]

**Strategies**:
- `refine` - Improve specificity
- `combine` - Merge with complementary hypothesis
- `simplify` - Reduce complexity
- `paradigm_shift` - Challenge assumptions

**Returns**: Evolved hypothesis with new ID

**Required Scopes**: `hypotheses:evolve`

---

#### `list_hypotheses`

List hypotheses for a research project.

**Parameters**:
- `research_id` (string, required): Research project ID
- `status` (string, optional): Filter by status
- `min_elo` (float, optional): Minimum ELO score
- `limit` (int, optional): Max results [default: 50]

**Returns**: List of hypotheses sorted by ELO

**Required Scopes**: `hypotheses:generate` or `research:read`

---

### Review and Ranking

#### `review_hypothesis`

Create a review for a hypothesis.

**Parameters**:
- `hypothesis_id` (string, required): Hypothesis to review
- `review_type` (string, optional): Review type [default: initial]

**Review Types**:
- `initial` - Quick assessment
- `deep_verification` - Thorough literature review
- `simulation` - Simulated outcomes

**Returns**: Review with scores and recommendations

**Required Scopes**: `reviews:write`

---

#### `rank_hypotheses`

Rank hypotheses using tournament.

**Parameters**:
- `research_id` (string, required): Research project ID
- `method` (string, optional): Ranking method [default: tournament]

**Returns**: Ranked hypotheses with updated ELO scores

**Required Scopes**: `hypotheses:generate`, `reviews:read`

---

### Results

#### `get_results`

Get research results summary.

**Parameters**:
- `research_id` (string, required): Research project ID
- `format` (string, optional): Result format [default: summary]
- `top_n` (int, optional): Number of top hypotheses [default: 10]

**Formats**:
- `summary` - Executive summary
- `detailed` - Full hypotheses with protocols
- `nih_aims` - NIH Specific Aims page

**Returns**: Research results formatted per specification

**Required Scopes**: `research:read`, `hypotheses:generate`

---

## Available Resources

Resources expose data that AI assistants can read directly without tool calls.

### `research://projects/{project_id}`

Expose research project details.

**URI Pattern**: `research://projects/{project_id}`

**Required Scopes**: `research:read`

**Content** (Markdown):
```markdown
# Research Project: res_abc123

## Goal
Find novel therapeutic targets for liver fibrosis

## Status
active (78% complete)

## Statistics
- Hypotheses Generated: 47
- Average ELO Score: 1315

## Top Hypotheses
1. **Target KDM4A demethylase** (ELO: 1432)
   Based on literature showing...
```

**Example**:
```
User: Show me details for project res_abc123
Claude reads resource: research://projects/res_abc123
```

---

### `hypothesis://{hypothesis_id}`

Expose hypothesis details.

**URI Pattern**: `hypothesis://{hypothesis_id}`

**Required Scopes**: `hypotheses:generate`

**Content** (Markdown):
```markdown
# Hypothesis: Target KDM4A demethylase

**ID**: hyp_abc123
**ELO Score**: 1432
**Status**: reviewed

## Rationale
Based on literature showing KDM4A upregulation in fibrotic tissue...

## Experimental Protocol
1. Screen small molecule inhibitors
2. Validate in stellate cell culture
3. Test in mouse model

## Literature Grounding
- Smith et al. (2024) Nature
- Jones et al. (2023) Cell
```

---

## Prompt Templates

Prompt templates guide AI assistants through common workflows.

### `research-workflow`

Complete research workflow template.

**Usage**:
```
User: Help me conduct research on Alzheimer's disease
Claude loads prompt: research-workflow
```

**Template Content**:
```markdown
# AI Co-Scientist Research Workflow

## 1. Start Research Project
Use start_research tool with:
- Clear research goal
- Optional domain specification
- Hypothesis count: 20-30

## 2. Generate Initial Hypotheses
Use generate_hypotheses tool

## 3. Monitor Progress
Use get_research_status periodically

## 4. Review Hypotheses
Use review_hypothesis for promising candidates

## 5. Rank Hypotheses
Use rank_hypotheses with tournament method

## 6. Evolve Top Hypotheses
Use evolve_hypothesis on top 5

## 7. Iterate
Repeat until satisfied

## 8. Export Results
Use get_results to retrieve final results
```

---

### `hypothesis-analysis`

Deep hypothesis analysis template.

**Usage**:
```
User: Analyze hypothesis hyp_abc123 in detail
Claude loads prompt: hypothesis-analysis(hyp_abc123)
```

**Template** guides Claude through:
1. Testability assessment
2. Literature review
3. Mechanism analysis
4. Impact assessment

---

## Workflow Examples

### Example 1: Complete Research Session

**User**: "I need to find new treatments for acute myeloid leukemia using AI Co-Scientist"

**Claude**:
1. Uses `start_research` tool:
   ```json
   {
     "goal": "Find novel therapeutic targets for acute myeloid leukemia",
     "domain": "oncology",
     "hypothesis_count": 30
   }
   ```

2. Receives research ID: `res_xyz789`

3. Uses `get_research_status` to monitor progress

4. Once hypotheses generated, uses `list_hypotheses`:
   ```json
   {
     "research_id": "res_xyz789",
     "min_elo": 1300,
     "limit": 10
   }
   ```

5. Reviews top hypotheses with `review_hypothesis`

6. Evolves promising candidates with `evolve_hypothesis`

7. Exports results with `get_results`:
   ```json
   {
     "research_id": "res_xyz789",
     "format": "summary",
     "top_n": 5
   }
   ```

**Claude**: "I've completed the research on AML. Here are the top 5 hypotheses:

1. **Target FLT3-ITD with novel small molecule** (ELO: 1567)
   - Rationale: FLT3 mutations in 30% of AML
   - Protocol: High-throughput screening...

2. **Combine venetoclax with HDAC inhibitor** (ELO: 1523)
   ..."

---

### Example 2: Hypothesis Evolution

**User**: "Evolve hypothesis hyp_abc123 to make it more testable"

**Claude**:
1. Reads resource `hypothesis://hyp_abc123` to understand current state

2. Uses `evolve_hypothesis`:
   ```json
   {
     "hypothesis_id": "hyp_abc123",
     "strategy": "refine"
   }
   ```

3. Receives evolved hypothesis `hyp_def456`

4. Compares original vs evolved by reading both resources

**Claude**: "I've evolved the hypothesis to make it more testable. Here's the comparison:

**Original** (hyp_abc123):
- Summary: Target epigenetic pathways in cancer
- Issue: Too broad, unclear mechanism

**Evolved** (hyp_def456):
- Summary: Inhibit KDM4A to induce cell cycle arrest in AML cells
- Improvement: Specific target, clear mechanism, measurable outcome
- Protocol: siRNA knockdown, cell cycle analysis, apoptosis assay"

---

### Example 3: Interactive Research

**User**: "Start research on antibiotic resistance, generate 20 hypotheses, then show me the top 5"

**Claude**:
1. `start_research("Investigate mechanisms of antibiotic resistance gene transfer", "microbiology", 20)`

2. Waits for generation to complete (monitors with `get_research_status`)

3. `list_hypotheses(research_id, limit=5, sort_by="elo")`

**Claude**: "Research started on antibiotic resistance. After generating 20 hypotheses, here are the top 5:

1. **Horizontal gene transfer via conjugation** (ELO: 1445)
2. **Plasmid-mediated resistance spread** (ELO: 1398)
..."

**User**: "Evolve hypothesis 1 to include more detail"

**Claude**: Uses `evolve_hypothesis(hyp_id, "refine")`

---

## Troubleshooting

### Common Issues

#### MCP Server Not Found

**Problem**: Claude says "MCP server co-scientist not found"

**Solution**:
1. Verify server is running: `curl http://localhost:8080/health`
2. Check Claude Desktop config file path
3. Restart Claude Desktop after config changes

---

#### Authentication Failed

**Problem**: "Error: OAuth authentication failed"

**Solution**:
1. Check client_id matches OAuth server configuration
2. Verify scopes are correct
3. Clear cached tokens and re-authenticate
4. Check OAuth server logs for detailed error

---

#### Tool Not Available

**Problem**: "Tool start_research not available"

**Solution**:
1. Check required scopes: `research:write`
2. Re-authenticate to get missing scopes
3. Verify MCP server version supports tool

---

#### Rate Limit Exceeded

**Problem**: "Error: Rate limit exceeded. Retry after 60 seconds"

**Solution**:
1. Wait for retry_after duration
2. Reduce request frequency
3. Contact administrator to increase rate limits

---

#### Resource Not Found

**Problem**: "Error: Research project not found: res_xyz"

**Solution**:
1. Use `list_research_projects` to find correct ID
2. Check spelling of research ID
3. Verify you have access to the project (owned by you or shared)

---

### Debug Mode

Enable debug logging in MCP server:

```bash
# Start with debug logging
python -m src.mcp.server --log-level DEBUG

# Check logs
tail -f /var/log/co-scientist/mcp.log
```

Enable debug in Claude Desktop:

1. Open Developer Tools (View > Developer > Developer Tools)
2. Check Console for MCP-related errors
3. Filter by "MCP" or "co-scientist"

### Testing Tools Manually

Test tools using the MCP test client:

```python
from fastmcp.testing import MCPTestClient
from src.mcp.server import mcp

# Create test client
client = MCPTestClient(mcp)

# Set auth context
client.set_auth_context({
    "user_id": "test_user",
    "scopes": ["research:read", "research:write"]
})

# Call tool
result = await client.call_tool(
    "start_research",
    goal="Test goal",
    domain="biology"
)

print(result)
```

### Health Check

Check MCP server health:

```bash
curl http://localhost:8080/health

# Response:
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2025-10-15T14:30:00Z"
}
```

## Best Practices

### 1. Use Prompt Templates

Guide AI assistants through workflows:

**User**: "Help me conduct research on diabetes"

**Claude** automatically loads `research-workflow` prompt and follows steps.

### 2. Monitor Progress

Use `get_research_status` periodically:

```
User: Check status of project res_abc123 every 5 minutes until complete
```

### 3. Evolve Strategically

Only evolve top candidates:

```
User: For project res_abc123, evolve the top 3 hypotheses using refine strategy
```

### 4. Use Resources for Context

Read resources before making decisions:

```
User: Read hypothesis hyp_abc123 and tell me if it's testable
Claude reads resource: hypothesis://hyp_abc123
```

### 5. Export Results Early

Export intermediate results to track progress:

```
User: Every 30 minutes, export current top 5 hypotheses to markdown
```

### 6. Combine with Other Tools

Integrate with other MCP servers:

```
User: Use AI Co-Scientist to generate hypotheses, then search PubMed for related papers
Claude uses co-scientist MCP + pubmed MCP
```

### 7. Handle Errors Gracefully

Check for errors and retry:

```
User: Start research, if it fails retry once
Claude uses try/catch pattern with start_research
```

## Security Considerations

### Scope Minimization

Request only necessary scopes:

```json
{
  "scopes": [
    "research:read",  // Only if reading projects
    "hypotheses:generate"  // Only if generating
  ]
}
```

### Token Storage

Tokens are stored securely:
- Encrypted at rest
- Memory-only for access tokens
- Secure storage for refresh tokens

### Rate Limiting

Respect rate limits:
- Default: 60 requests/minute
- Burst: 10 requests
- Backoff on 429 errors

### Audit Logging

All operations are logged:
- User ID
- Tool called
- Parameters
- Timestamp
- Result

## Next Steps

- Read [CLI User Guide](./cli-user-guide.md) for command-line usage
- See [API Reference](./api-reference.md) for programmatic access
- Check [Examples Repository](https://github.com/co-scientist/examples) for more patterns
- Review [MCP Specification](https://spec.modelcontextprotocol.io/) for advanced usage

## Support

- **MCP Documentation**: https://modelcontextprotocol.io
- **AI Co-Scientist Docs**: https://docs.co-scientist.ai
- **Issue Tracker**: https://github.com/co-scientist/co-scientist/issues
- **Discord**: https://discord.gg/co-scientist

---

**Need Help?** Join our Discord or open an issue on GitHub.
