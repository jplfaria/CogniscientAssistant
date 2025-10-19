# AI Co-Scientist API Reference

**Version**: 1.0.0
**Last Updated**: October 2025
**Base URL**: `https://api.co-scientist.ai` (or `http://localhost:8080` for local)

## Table of Contents

1. [Introduction](#introduction)
2. [Authentication](#authentication)
3. [Business Logic API](#business-logic-api)
4. [MCP Server API](#mcp-server-api)
5. [Error Handling](#error-handling)
6. [Rate Limiting](#rate-limiting)
7. [Versioning](#versioning)
8. [SDKs](#sdks)

## Introduction

The AI Co-Scientist provides two API layers:

1. **Business Logic API**: Python classes for direct integration
2. **MCP Server API**: JSON-RPC 2.0 over HTTP for MCP clients

### Choosing an API

**Use Business Logic API** when:
- Building Python applications
- Need direct access to agents and components
- Want minimal overhead
- Running in same process

**Use MCP Server API** when:
- Building non-Python applications
- Using AI assistants (Claude, Cursor)
- Need OAuth 2.1 authentication
- Running distributed services

## Authentication

### Business Logic API

No authentication required for local usage. Access control managed by system configuration.

```python
from src.managers.research import ResearchManager
from src.core.context_memory import ContextMemory
from src.core.task_queue import TaskQueue
from src.agents.supervisor import SupervisorAgent

# Initialize components (no auth needed)
context_memory = ContextMemory()
task_queue = TaskQueue()
supervisor = SupervisorAgent(context_memory, task_queue)

# Create manager
manager = ResearchManager(context_memory, task_queue, supervisor)
```

### MCP Server API

OAuth 2.1 with PKCE required for all requests.

**Authorization Flow**:

```
1. Generate code_verifier and code_challenge
2. GET /oauth/authorize?client_id=...&code_challenge=...&scope=...
3. User authorizes in browser
4. Receive authorization code
5. POST /oauth/token with code and code_verifier
6. Receive access_token and refresh_token
```

**Using Access Token**:

```bash
curl -H "Authorization: Bearer $ACCESS_TOKEN" \
  https://api.co-scientist.ai/mcp
```

See [MCP Integration Guide](./mcp-integration-guide.md) for detailed authentication instructions.

## Business Logic API

### ResearchManager

Manages research project lifecycle.

#### Constructor

```python
class ResearchManager:
    def __init__(
        self,
        context_memory: ContextMemory,
        task_queue: TaskQueue,
        supervisor: SupervisorAgent
    ):
        """Initialize ResearchManager.

        Args:
            context_memory: Context memory instance
            task_queue: Task queue instance
            supervisor: Supervisor agent instance
        """
```

#### Methods

##### `start_research`

Start a new research project.

```python
async def start_research(
    self,
    goal: str,
    domain: Optional[str] = None,
    hypothesis_count: int = 20
) -> ResearchProject:
    """Start new research project.

    Args:
        goal: Research objective in natural language
        domain: Optional scientific domain (biology, chemistry, etc.)
        hypothesis_count: Number of hypotheses to generate [default: 20]

    Returns:
        ResearchProject with id, goal, domain, status, etc.

    Raises:
        ValueError: If goal is too short, unsafe, or invalid
        RuntimeError: If system resources unavailable

    Example:
        >>> manager = ResearchManager(memory, queue, supervisor)
        >>> project = await manager.start_research(
        ...     "Find treatments for liver fibrosis",
        ...     domain="biology",
        ...     hypothesis_count=30
        ... )
        >>> print(project.id)
        res_abc123
    """
```

**Return Type**:

```python
@dataclass
class ResearchProject:
    id: str  # Research ID (e.g., res_abc123)
    goal: str  # Research objective
    domain: str  # Scientific domain
    status: str  # initializing, active, paused, completed
    created_at: datetime  # Creation timestamp
    hypothesis_count: int  # Current hypothesis count
```

---

##### `get_status`

Get research project status.

```python
async def get_status(
    self,
    research_id: str
) -> ResearchStatus:
    """Get research project status.

    Args:
        research_id: Research project identifier

    Returns:
        ResearchStatus with progress, hypothesis counts, top candidate

    Raises:
        ValueError: If research_id not found

    Example:
        >>> status = await manager.get_status("res_abc123")
        >>> print(f"Progress: {status.progress * 100:.0f}%")
        Progress: 67%
        >>> print(f"Top: {status.top_hypothesis.summary}")
        Top: Target KDM4A demethylase...
    """
```

**Return Type**:

```python
@dataclass
class ResearchStatus:
    research_id: str
    goal: str
    status: str  # initializing, active, paused, completed
    progress: float  # 0.0 to 1.0
    hypotheses_generated: int
    hypotheses_reviewed: int
    hypotheses_in_tournament: int
    top_hypothesis: Optional[Hypothesis]
    last_update: datetime
    estimated_completion_minutes: Optional[int]
```

---

##### `list_projects`

List all research projects.

```python
async def list_projects(
    self,
    status: Optional[str] = None,
    limit: int = 20
) -> list[ResearchProject]:
    """List research projects.

    Args:
        status: Optional filter by status (active, completed, paused)
        limit: Maximum results [default: 20, max: 100]

    Returns:
        List of research projects

    Example:
        >>> projects = await manager.list_projects(status="active")
        >>> for p in projects:
        ...     print(f"{p.id}: {p.goal}")
        res_abc123: Find treatments for liver fibrosis
        res_def456: Investigate AML mechanisms
    """
```

---

##### `pause_research`

Pause an active research project.

```python
async def pause_research(
    self,
    research_id: str
) -> ResearchProject:
    """Pause research project.

    Args:
        research_id: Research project identifier

    Returns:
        Updated research project

    Raises:
        ValueError: If research_id not found or not active
    """
```

---

##### `resume_research`

Resume a paused research project.

```python
async def resume_research(
    self,
    research_id: str
) -> ResearchProject:
    """Resume research project.

    Args:
        research_id: Research project identifier

    Returns:
        Updated research project

    Raises:
        ValueError: If research_id not found or not paused
    """
```

---

##### `export_results`

Export research results.

```python
async def export_results(
    self,
    research_id: str,
    format: str = "markdown",
    top_n: int = 10,
    include_protocols: bool = True
) -> str:
    """Export research results.

    Args:
        research_id: Research project identifier
        format: Export format (markdown, json, yaml, pdf, docx, html, nih-aims)
        top_n: Number of top hypotheses to include [default: 10]
        include_protocols: Include experimental protocols [default: True]

    Returns:
        Formatted results as string

    Raises:
        ValueError: If research_id not found or invalid format

    Example:
        >>> results = await manager.export_results(
        ...     "res_abc123",
        ...     format="markdown",
        ...     top_n=5
        ... )
        >>> with open("results.md", "w") as f:
        ...     f.write(results)
    """
```

---

### HypothesisManager

Manages hypothesis lifecycle.

#### Constructor

```python
class HypothesisManager:
    def __init__(
        self,
        context_memory: ContextMemory,
        supervisor: SupervisorAgent
    ):
        """Initialize HypothesisManager.

        Args:
            context_memory: Context memory instance
            supervisor: Supervisor agent instance
        """
```

#### Methods

##### `generate`

Generate new hypotheses.

```python
async def generate(
    self,
    research_id: str,
    count: int = 10,
    method: str = "literature_based"
) -> list[Hypothesis]:
    """Generate new hypotheses.

    Args:
        research_id: Research project identifier
        count: Number to generate [default: 10, max: 50]
        method: Generation method (literature_based, debate, assumptions, expansion)

    Returns:
        List of generated hypotheses

    Raises:
        ValueError: If count > 50, invalid method, or research_id not found
        RuntimeError: If generation fails

    Example:
        >>> hypotheses = await manager.generate(
        ...     "res_abc123",
        ...     count=20,
        ...     method="debate"
        ... )
        >>> for hyp in hypotheses:
        ...     print(f"{hyp.id}: {hyp.summary}")
        hyp_abc: Target KDM4A demethylase
        hyp_def: Inhibit DNMT3B methylation
    """
```

**Return Type**:

```python
@dataclass
class Hypothesis:
    id: str  # Hypothesis ID (e.g., hyp_abc123)
    research_id: str  # Parent research project
    summary: str  # Concise description (50-100 words)
    rationale: str  # Scientific justification
    experimental_protocol: str  # Validation approach
    predictions: list[str]  # Testable predictions
    literature_citations: list[str]  # Supporting references
    elo_score: float  # Rating (1000-2000)
    status: str  # pending, reviewed, evolved
    created_at: datetime
    parent_id: Optional[str]  # If evolved from another hypothesis
```

---

##### `evolve`

Evolve an existing hypothesis.

```python
async def evolve(
    self,
    hypothesis_id: str,
    strategy: str = "refine"
) -> Hypothesis:
    """Evolve existing hypothesis.

    Args:
        hypothesis_id: Hypothesis to evolve
        strategy: Evolution strategy (refine, combine, simplify, paradigm_shift)

    Returns:
        Evolved hypothesis with new ID (original preserved)

    Raises:
        ValueError: If hypothesis_id not found or invalid strategy
        RuntimeError: If evolution fails

    Example:
        >>> evolved = await manager.evolve(
        ...     "hyp_abc123",
        ...     strategy="refine"
        ... )
        >>> print(f"Original: {hypothesis_id}")
        Original: hyp_abc123
        >>> print(f"Evolved: {evolved.id}")
        Evolved: hyp_def456
        >>> print(f"Parent: {evolved.parent_id}")
        Parent: hyp_abc123
    """
```

---

##### `list`

List hypotheses with filtering.

```python
async def list(
    self,
    research_id: str,
    min_elo: Optional[float] = None,
    status: Optional[str] = None,
    limit: int = 50
) -> list[Hypothesis]:
    """List hypotheses with filtering.

    Args:
        research_id: Research project identifier
        min_elo: Optional minimum ELO score
        status: Optional filter by status (pending, reviewed, evolved)
        limit: Maximum results [default: 50, max: 200]

    Returns:
        List of hypotheses sorted by ELO (descending)

    Example:
        >>> hypotheses = await manager.list(
        ...     "res_abc123",
        ...     min_elo=1400,
        ...     limit=10
        ... )
        >>> for hyp in hypotheses:
        ...     print(f"{hyp.elo_score:.0f}: {hyp.summary}")
        1432: Target KDM4A demethylase
        1398: Inhibit DNMT3B methylation
    """
```

---

##### `get`

Get hypothesis details.

```python
async def get(
    self,
    hypothesis_id: str
) -> Hypothesis:
    """Get hypothesis details.

    Args:
        hypothesis_id: Hypothesis identifier

    Returns:
        Hypothesis object

    Raises:
        ValueError: If hypothesis_id not found

    Example:
        >>> hyp = await manager.get("hyp_abc123")
        >>> print(hyp.summary)
        Target KDM4A demethylase to reverse stellate cell activation
        >>> print(hyp.elo_score)
        1432
    """
```

---

##### `add`

Add custom hypothesis manually.

```python
async def add(
    self,
    research_id: str,
    summary: str,
    rationale: str,
    experimental_protocol: str,
    predictions: Optional[list[str]] = None,
    citations: Optional[list[str]] = None
) -> Hypothesis:
    """Add custom hypothesis manually.

    Args:
        research_id: Research project identifier
        summary: Hypothesis summary (required)
        rationale: Scientific justification (required)
        experimental_protocol: Validation approach (required)
        predictions: Optional testable predictions
        citations: Optional literature citations

    Returns:
        Created hypothesis

    Example:
        >>> hyp = await manager.add(
        ...     research_id="res_abc123",
        ...     summary="Target protein X for disease Y",
        ...     rationale="Based on recent findings...",
        ...     experimental_protocol="Screen small molecules...",
        ...     predictions=["Increased survival", "Reduced symptoms"]
        ... )
    """
```

---

### ReviewManager

Manages hypothesis reviews.

#### Methods

##### `create_review`

Create a review for a hypothesis.

```python
async def create_review(
    self,
    hypothesis_id: str,
    review_type: str = "initial"
) -> Review:
    """Create review for hypothesis.

    Args:
        hypothesis_id: Hypothesis to review
        review_type: Review type (initial, deep_verification, simulation)

    Returns:
        Review object

    Raises:
        ValueError: If hypothesis_id not found or invalid review_type

    Example:
        >>> review = await manager.create_review(
        ...     "hyp_abc123",
        ...     review_type="deep_verification"
        ... )
        >>> print(review.scores.overall)
        0.87
        >>> for strength in review.strengths:
        ...     print(f"+ {strength}")
        + Strong literature grounding
        + Clear experimental protocol
    """
```

**Return Type**:

```python
@dataclass
class Review:
    id: str
    hypothesis_id: str
    review_type: str
    scores: ReviewScores
    strengths: list[str]
    weaknesses: list[str]
    recommendations: list[str]
    citations: list[str]
    created_at: datetime

@dataclass
class ReviewScores:
    plausibility: float  # 0.0-1.0
    novelty: float
    testability: float
    safety: float
    overall: float  # Weighted average
```

---

##### `get_review`

Get review details.

```python
async def get_review(
    self,
    review_id: str
) -> Review:
    """Get review details.

    Args:
        review_id: Review identifier

    Returns:
        Review object

    Raises:
        ValueError: If review_id not found
    """
```

---

##### `list_reviews`

List reviews with filtering.

```python
async def list_reviews(
    self,
    hypothesis_id: Optional[str] = None,
    research_id: Optional[str] = None,
    review_type: Optional[str] = None,
    limit: int = 50
) -> list[Review]:
    """List reviews with filtering.

    Args:
        hypothesis_id: Optional filter by hypothesis
        research_id: Optional filter by research project
        review_type: Optional filter by review type
        limit: Maximum results [default: 50, max: 200]

    Returns:
        List of reviews

    Example:
        >>> reviews = await manager.list_reviews(
        ...     hypothesis_id="hyp_abc123"
        ... )
        >>> for r in reviews:
        ...     print(f"{r.review_type}: {r.scores.overall:.2f}")
        initial: 0.75
        deep_verification: 0.87
    """
```

---

### RankingManager

Manages hypothesis ranking.

#### Methods

##### `run_tournament`

Run tournament to rank hypotheses.

```python
async def run_tournament(
    self,
    research_id: str,
    method: str = "tournament"
) -> list[Hypothesis]:
    """Run tournament to rank hypotheses.

    Args:
        research_id: Research project identifier
        method: Ranking method (tournament, direct_comparison)

    Returns:
        Ranked hypotheses with updated ELO scores

    Raises:
        ValueError: If research_id not found or invalid method
        RuntimeError: If tournament fails

    Example:
        >>> ranked = await manager.run_tournament("res_abc123")
        >>> for i, hyp in enumerate(ranked[:5], 1):
        ...     print(f"{i}. {hyp.summary} (ELO: {hyp.elo_score:.0f})")
        1. Target KDM4A demethylase (ELO: 1432)
        2. Inhibit DNMT3B methylation (ELO: 1398)
        3. Block TGF-β signaling (ELO: 1365)
    """
```

---

##### `update_elo_scores`

Update ELO scores based on match results.

```python
async def update_elo_scores(
    self,
    winner_id: str,
    loser_id: str,
    k_factor: int = 32
) -> tuple[float, float]:
    """Update ELO scores based on match result.

    Args:
        winner_id: Winning hypothesis ID
        loser_id: Losing hypothesis ID
        k_factor: ELO K-factor [default: 32]

    Returns:
        Tuple of (new_winner_elo, new_loser_elo)

    Example:
        >>> new_winner, new_loser = await manager.update_elo_scores(
        ...     winner_id="hyp_abc123",
        ...     loser_id="hyp_def456"
        ... )
        >>> print(f"Winner: {new_winner:.0f}, Loser: {new_loser:.0f}")
        Winner: 1445, Loser: 1385
    """
```

---

## MCP Server API

The MCP Server provides a JSON-RPC 2.0 API over HTTP.

### Base Endpoint

```
POST https://api.co-scientist.ai/mcp
Content-Type: application/json
Authorization: Bearer {access_token}
```

### Request Format

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "method": "tools/call",
  "params": {
    "name": "start_research",
    "arguments": {
      "goal": "Find treatments for liver fibrosis",
      "domain": "biology",
      "hypothesis_count": 30
    }
  }
}
```

### Response Format

**Success**:

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "result": {
    "research_id": "res_abc123",
    "goal": "Find treatments for liver fibrosis",
    "domain": "biology",
    "status": "initializing",
    "estimated_time_hours": 2.5
  }
}
```

**Error**:

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "error": {
    "code": "invalid_input",
    "message": "Research goal too short (minimum 10 characters)",
    "details": {
      "field": "goal",
      "min_length": 10,
      "actual_length": 5
    }
  }
}
```

### Available Methods

See [MCP Integration Guide](./mcp-integration-guide.md) for complete tool reference.

**Research Management**:
- `start_research`
- `get_research_status`
- `list_research_projects`

**Hypothesis Operations**:
- `generate_hypotheses`
- `evolve_hypothesis`
- `list_hypotheses`

**Review and Ranking**:
- `review_hypothesis`
- `rank_hypotheses`

**Results**:
- `get_results`

### Resource Access

**Method**: `resources/read`

**Request**:

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "method": "resources/read",
  "params": {
    "uri": "research://projects/res_abc123"
  }
}
```

**Response**:

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "result": {
    "uri": "research://projects/res_abc123",
    "mimeType": "text/markdown",
    "text": "# Research Project: res_abc123\n\n## Goal\nFind novel therapeutic targets..."
  }
}
```

### Prompt Templates

**Method**: `prompts/get`

**Request**:

```json
{
  "jsonrpc": "2.0",
  "id": "request_id_123",
  "method": "prompts/get",
  "params": {
    "name": "research-workflow",
    "arguments": {}
  }
}
```

## Error Handling

### Error Codes

```python
class ErrorCode:
    INVALID_INPUT = "invalid_input"  # Validation failed
    RESOURCE_NOT_FOUND = "resource_not_found"  # Resource doesn't exist
    PERMISSION_DENIED = "permission_denied"  # Insufficient permissions
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"  # Too many requests
    INTERNAL_ERROR = "internal_error"  # System failure
```

### Error Response Structure

```python
@dataclass
class ErrorResponse:
    code: str  # Error code
    message: str  # Human-readable message
    details: dict  # Additional context
```

**Example**:

```json
{
  "error": {
    "code": "resource_not_found",
    "message": "Research project not found: res_xyz",
    "details": {
      "resource_type": "research_project",
      "resource_id": "res_xyz"
    }
  }
}
```

### Exception Handling (Python)

```python
from src.mcp.errors import (
    CoScientistError,
    ResourceNotFoundError,
    InsufficientPermissionsError,
    RateLimitExceededError
)

try:
    project = await manager.start_research("goal")
except ValueError as e:
    # Input validation error
    print(f"Invalid input: {e}")
except ResourceNotFoundError as e:
    # Resource doesn't exist
    print(f"Not found: {e}")
except InsufficientPermissionsError as e:
    # Permission denied
    print(f"Access denied: {e}")
except RateLimitExceededError as e:
    # Rate limit exceeded
    print(f"Rate limited. Retry after: {e.retry_after}")
except CoScientistError as e:
    # General error
    print(f"Error ({e.code}): {e.message}")
```

## Rate Limiting

### Limits

- **Default**: 60 requests/minute per user
- **Burst**: 10 requests
- **Algorithm**: Token bucket

### Rate Limit Headers

```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 42
X-RateLimit-Reset: 1697472000
```

### Rate Limit Exceeded Response

```json
{
  "error": {
    "code": "rate_limit_exceeded",
    "message": "Rate limit exceeded. Retry after 45 seconds.",
    "details": {
      "retry_after": 45,
      "limit": 60,
      "reset": 1697472000
    }
  }
}
```

### Handling Rate Limits

```python
import time
from src.mcp.errors import RateLimitExceededError

async def call_with_retry(func, *args, **kwargs):
    """Call function with automatic rate limit retry."""
    while True:
        try:
            return await func(*args, **kwargs)
        except RateLimitExceededError as e:
            print(f"Rate limited. Waiting {e.retry_after} seconds...")
            time.sleep(e.retry_after)
            # Retry
```

## Versioning

### API Versioning

The API uses semantic versioning:

- **Major version**: Breaking changes
- **Minor version**: New features (backward compatible)
- **Patch version**: Bug fixes

**Current Version**: `1.0.0`

### Version Header

All requests should include API version:

```
X-API-Version: 1.0.0
```

### Deprecation Policy

- **Warning Period**: 6 months before removal
- **Deprecation Header**: Included in responses

```
X-API-Deprecated: true
X-API-Sunset: 2026-04-01
```

## SDKs

### Python SDK

```bash
pip install co-scientist
```

```python
from co_scientist import CoScientist

# Initialize client
client = CoScientist(api_key="your_api_key")

# Start research
project = await client.research.start(
    goal="Find treatments for liver fibrosis",
    domain="biology"
)

# Get status
status = await client.research.get_status(project.id)

# Generate hypotheses
hypotheses = await client.hypotheses.generate(
    research_id=project.id,
    count=20
)

# Evolve hypothesis
evolved = await client.hypotheses.evolve(
    hypothesis_id=hypotheses[0].id,
    strategy="refine"
)

# Export results
results = await client.results.export(
    research_id=project.id,
    format="markdown"
)
```

### TypeScript SDK (Coming Soon)

```typescript
import { CoScientist } from '@co-scientist/sdk';

const client = new CoScientist({ apiKey: 'your_api_key' });

const project = await client.research.start({
  goal: 'Find treatments for liver fibrosis',
  domain: 'biology'
});
```

### CLI (Already Available)

```bash
co-scientist research start "Find treatments for liver fibrosis"
```

## Examples

### Complete Research Workflow

```python
from src.managers.research import ResearchManager
from src.managers.hypotheses import HypothesisManager
from src.managers.ranking import RankingManager

# Initialize
research_mgr = ResearchManager(memory, queue, supervisor)
hyp_mgr = HypothesisManager(memory, supervisor)
rank_mgr = RankingManager(memory, supervisor)

# Start research
project = await research_mgr.start_research(
    goal="Find treatments for liver fibrosis",
    domain="biology",
    hypothesis_count=30
)

# Wait for generation to complete
while True:
    status = await research_mgr.get_status(project.id)
    if status.hypotheses_generated >= 30:
        break
    await asyncio.sleep(5)

# Run tournament
ranked = await rank_mgr.run_tournament(project.id)

# Evolve top 5
for hyp in ranked[:5]:
    evolved = await hyp_mgr.evolve(hyp.id, strategy="refine")
    print(f"Evolved {hyp.id} -> {evolved.id}")

# Export results
results = await research_mgr.export_results(
    project.id,
    format="markdown",
    top_n=10
)

with open("results.md", "w") as f:
    f.write(results)
```

## Support

- **API Documentation**: https://docs.co-scientist.ai/api
- **SDK Documentation**: https://docs.co-scientist.ai/sdk
- **Issue Tracker**: https://github.com/co-scientist/co-scientist/issues
- **Email**: api-support@co-scientist.ai

---

**Need Help?** Visit https://docs.co-scientist.ai or open an issue on GitHub.
