# Tool Development Guide

**Version:** 1.0
**Last Updated:** 2025-10-22
**Phase:** 7.6 - Tool Calling Infrastructure

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Tool Handler Development](#tool-handler-development)
4. [Argo Integration](#argo-integration)
5. [BAML Integration](#baml-integration)
6. [Testing Guidelines](#testing-guidelines)
7. [Best Practices](#best-practices)
8. [Common Patterns](#common-patterns)
9. [Troubleshooting](#troubleshooting)

---

## Overview

### What is Tool Calling?

Tool calling (also called function calling) enables LLMs to execute external functions dynamically during generation. The LLM decides:
- **Which tool** to call based on the task
- **What parameters** to pass to the tool
- **When to call** the tool in the generation flow

### Tool Calling vs BAML

These are **complementary** technologies:

| Aspect | Tool Calling | BAML |
|--------|--------------|------|
| Purpose | Data retrieval, system actions | Structured output parsing, reasoning |
| When to use | Need dynamic context, external data | Need structured responses, complex logic |
| Token efficiency | Reduces input tokens (context) | Reduces parsing complexity |
| Example | Fetch hypothesis reviews | Generate evolution strategy |

**Key principle:** BAML handles reasoning/content generation, tools handle data retrieval and actions.

### Benefits by Phase

| Phase | Agent | Token Reduction | Key Benefit |
|-------|-------|-----------------|-------------|
| Phase 11 | Ranking | 40-60% | Selective context loading |
| Phase 12 | Evolution | 50-70% | Strategy-adaptive context |
| Phase 14 | Meta-Review | 70-93% | Aggregate-first approach |
| Phase 19 | Literature Search | 60-80% | Zero hallucinated citations |
| Phase 21 | Conversational AI | N/A | 50% code reduction |

---

## Architecture

### Component Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        LLM Request                          │
│                  (via Argo Gateway)                         │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Tool Registry                            │
│  - Tool metadata (name, description, parameters)            │
│  - Handler registration and discovery                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Tool Execution Engine                     │
│  - Parameter validation                                     │
│  - Async execution with timeout                             │
│  - Error handling and retry                                 │
│  - Result formatting                                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Tool Handler                             │
│  - Business logic implementation                            │
│  - Context Memory integration                               │
│  - External API calls                                       │
└─────────────────────────────────────────────────────────────┘
```

### Directory Structure

```
src/
├── tools/
│   ├── __init__.py
│   ├── tool_registry.py          # Tool registration and discovery
│   ├── tool_handler.py            # Base class for handlers
│   ├── tool_executor.py           # Execution engine
│   ├── ranking/                   # Phase 11 tools
│   │   ├── __init__.py
│   │   ├── get_hypothesis_details.py
│   │   ├── get_hypothesis_reviews.py
│   │   └── get_similar_hypotheses.py
│   ├── evolution/                 # Phase 12 tools
│   │   ├── __init__.py
│   │   ├── get_hypothesis_weaknesses.py
│   │   └── search_improvement_evidence.py
│   ├── meta_review/               # Phase 14 tools
│   │   ├── __init__.py
│   │   ├── get_review_statistics.py
│   │   └── get_reviews_by_pattern.py
│   ├── literature/                # Phase 19 tools
│   │   ├── __init__.py
│   │   ├── search_semantic_scholar.py
│   │   └── verify_citation.py
│   └── conversational/            # Phase 21 tools
│       ├── __init__.py
│       ├── start_research.py
│       └── generate_hypotheses.py
```

---

## Tool Handler Development

### Step 1: Create Tool Definition

Tools are defined in the Tool Registry with metadata:

```python
# src/tools/tool_registry.py

@dataclass
class ToolDefinition:
    """Metadata for a callable tool."""
    name: str
    description: str
    parameters: dict  # JSON Schema format
    return_type: dict  # JSON Schema format
    handler_class: type  # Reference to handler class
    timeout_seconds: int = 30
    retry_count: int = 3

# Example registration
registry.register(
    ToolDefinition(
        name="get_hypothesis_details",
        description="Fetch full hypothesis details including content, Elo rating, and match history",
        parameters={
            "type": "object",
            "properties": {
                "hypothesis_id": {
                    "type": "string",
                    "description": "UUID of the hypothesis to fetch"
                },
                "include_embedding": {
                    "type": "boolean",
                    "description": "Whether to include embedding vector",
                    "default": False
                }
            },
            "required": ["hypothesis_id"]
        },
        return_type={
            "type": "object",
            "properties": {
                "hypothesis_id": {"type": "string"},
                "content": {"type": "string"},
                "elo_rating": {"type": "number"},
                "match_count": {"type": "integer"}
            }
        },
        handler_class=GetHypothesisDetailsHandler,
        timeout_seconds=10
    )
)
```

### Step 2: Implement Tool Handler

All tool handlers extend `ToolHandler` base class:

```python
# src/tools/tool_handler.py

from abc import ABC, abstractmethod
from typing import Any, Dict

class ToolHandler(ABC):
    """Base class for all tool handlers."""

    @abstractmethod
    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the tool with given parameters.

        Args:
            parameters: Validated parameters from LLM

        Returns:
            Result dictionary (will be JSON-serialized)

        Raises:
            ToolExecutionError: On execution failure
        """
        pass

    def validate_parameters(self, parameters: Dict[str, Any]) -> None:
        """
        Optional: Custom parameter validation.

        Default implementation checks against JSON schema.
        Override for complex validation logic.
        """
        pass
```

### Step 3: Implement Handler Logic

Example: Fetch hypothesis details from Context Memory

```python
# src/tools/ranking/get_hypothesis_details.py

from typing import Any, Dict
from src.tools.tool_handler import ToolHandler
from src.core.context_memory import ContextMemory

class GetHypothesisDetailsHandler(ToolHandler):
    """Tool handler for fetching hypothesis details."""

    def __init__(self, context_memory: ContextMemory):
        self.context = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Fetch hypothesis details from Context Memory."""
        hypothesis_id = parameters["hypothesis_id"]
        include_embedding = parameters.get("include_embedding", False)

        try:
            # Fetch hypothesis from Context Memory
            hypothesis = await self.context.get_hypothesis(hypothesis_id)

            if not hypothesis:
                return {
                    "error": f"Hypothesis not found: {hypothesis_id}",
                    "hypothesis_id": hypothesis_id
                }

            # Build result dictionary
            result = {
                "hypothesis_id": hypothesis.id,
                "content": hypothesis.content,
                "domain": hypothesis.domain,
                "elo_rating": hypothesis.elo_rating,
                "win_count": hypothesis.win_count,
                "loss_count": hypothesis.loss_count,
                "match_count": hypothesis.win_count + hypothesis.loss_count,
                "created_at": hypothesis.created_at.isoformat()
            }

            # Optionally include embedding (large data)
            if include_embedding:
                result["embedding"] = hypothesis.embedding

            return result

        except Exception as e:
            # Tool errors are returned to LLM as structured data
            return {
                "error": f"Failed to fetch hypothesis: {str(e)}",
                "hypothesis_id": hypothesis_id
            }
```

### Step 4: Register Tool

Register the tool in the appropriate module's `__init__.py`:

```python
# src/tools/ranking/__init__.py

from src.tools.tool_registry import get_registry
from src.tools.tool_handler import ToolDefinition
from src.tools.ranking.get_hypothesis_details import GetHypothesisDetailsHandler

def register_ranking_tools(context_memory):
    """Register all ranking-related tools."""
    registry = get_registry()

    registry.register(
        ToolDefinition(
            name="get_hypothesis_details",
            description="Fetch full hypothesis details including content, Elo rating, and match history",
            parameters={
                "type": "object",
                "properties": {
                    "hypothesis_id": {
                        "type": "string",
                        "description": "UUID of the hypothesis to fetch"
                    },
                    "include_embedding": {
                        "type": "boolean",
                        "description": "Whether to include embedding vector",
                        "default": False
                    }
                },
                "required": ["hypothesis_id"]
            },
            return_type={
                "type": "object",
                "properties": {
                    "hypothesis_id": {"type": "string"},
                    "content": {"type": "string"},
                    "elo_rating": {"type": "number"},
                    "match_count": {"type": "integer"}
                }
            },
            handler_class=GetHypothesisDetailsHandler,
            handler_kwargs={"context_memory": context_memory},
            timeout_seconds=10
        )
    )
```

---

## Argo Integration

### Sending Tool Definitions to Argo

Tools are sent to Argo Gateway as OpenAI-compatible function definitions:

```python
# src/providers/argo_provider.py

from src.tools.tool_registry import get_registry

class ArgoProvider:
    """Argo Gateway LLM provider with tool calling support."""

    async def generate_with_tools(
        self,
        messages: list[dict],
        tools: list[str] = None,  # Tool names to include
        model: str = "claudeopus4"
    ) -> dict:
        """
        Generate response with tool calling enabled.

        Args:
            messages: Chat messages
            tools: List of tool names to enable (None = all tools)
            model: Model to use

        Returns:
            Response with tool_calls if LLM chose to call tools
        """
        registry = get_registry()

        # Get tool definitions
        if tools:
            tool_defs = [registry.get_tool(name) for name in tools]
        else:
            tool_defs = registry.list_tools()

        # Convert to OpenAI format
        openai_tools = [self._to_openai_format(tool) for tool in tool_defs]

        # Call Argo with tools
        response = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            tools=openai_tools,
            tool_choice="auto"  # Let LLM decide
        )

        return response

    def _to_openai_format(self, tool_def: ToolDefinition) -> dict:
        """Convert ToolDefinition to OpenAI function format."""
        return {
            "type": "function",
            "function": {
                "name": tool_def.name,
                "description": tool_def.description,
                "parameters": tool_def.parameters
            }
        }
```

### Handling Tool Calls from Argo

When Argo returns `tool_calls`, execute them and send results back:

```python
# src/providers/argo_provider.py

async def execute_tool_call_workflow(
    self,
    messages: list[dict],
    tools: list[str] = None,
    model: str = "claudeopus4",
    max_iterations: int = 5
) -> str:
    """
    Execute full tool calling workflow with multiple iterations.

    Args:
        messages: Initial chat messages
        tools: Available tools
        model: Model to use
        max_iterations: Max tool calling rounds

    Returns:
        Final text response from LLM
    """
    conversation = messages.copy()
    executor = get_tool_executor()

    for iteration in range(max_iterations):
        # Generate response (may include tool_calls)
        response = await self.generate_with_tools(
            messages=conversation,
            tools=tools,
            model=model
        )

        message = response.choices[0].message

        # If no tool calls, we're done
        if not message.tool_calls:
            return message.content

        # Add assistant message to conversation
        conversation.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": message.tool_calls
        })

        # Execute each tool call
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            tool_params = json.loads(tool_call.function.arguments)

            # Execute tool
            result = await executor.execute_tool(tool_name, tool_params)

            # Add tool result to conversation
            conversation.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": tool_name,
                "content": json.dumps(result)
            })

    # Max iterations reached
    return message.content or "Maximum tool calling iterations reached"
```

---

## BAML Integration

### Tool-Enhanced BAML Functions

BAML functions can be enhanced with tool calling instructions:

```baml
// baml_src/ranking.baml

function CompareHypothesesWithTools(
    hypothesis_a_id: string,
    hypothesis_b_id: string,
    comparison_depth: string  // "summary" | "detailed"
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert scientific hypothesis evaluator with access to tools.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis content and metrics
        - get_hypothesis_reviews: Fetch reviews for a hypothesis
        - get_similar_hypotheses: Find similar hypotheses for context

        {{ _.role("user") }}
        Compare these two hypotheses:
        - Hypothesis A: {{ hypothesis_a_id }}
        - Hypothesis B: {{ hypothesis_b_id }}

        Comparison depth: {{ comparison_depth }}

        PROCESS:
        1. Use get_hypothesis_details to fetch both hypotheses
        2. If comparison_depth is "detailed":
           - Use get_hypothesis_reviews to fetch reviews
           - Use get_similar_hypotheses for broader context
        3. Analyze and compare based on:
           - Scientific novelty
           - Correctness/validity
           - Testability
        4. Determine winner

        Return structured ComparisonResult.
    "#
}

class ComparisonResult {
    winner_id string
    reasoning string
    novelty_comparison NoveltyComparison
    correctness_comparison CorrectnessComparison
    confidence_level float
}
```

### Calling Tool-Enhanced BAML from Python

```python
# src/agents/ranking_agent.py

from baml_client import b
from src.providers.argo_provider import ArgoProvider

class RankingAgent:
    """Ranking agent with tool calling support."""

    def __init__(self, argo_provider: ArgoProvider, context_memory: ContextMemory):
        self.argo = argo_provider
        self.context = context_memory

    async def compare_hypotheses(
        self,
        hypothesis_a_id: str,
        hypothesis_b_id: str,
        comparison_depth: str = "summary"
    ) -> ComparisonResult:
        """
        Compare two hypotheses using tool-enhanced BAML.

        Args:
            hypothesis_a_id: First hypothesis UUID
            hypothesis_b_id: Second hypothesis UUID
            comparison_depth: "summary" or "detailed"

        Returns:
            Structured comparison result
        """
        # BAML handles:
        # 1. Prompt formatting with tool instructions
        # 2. LLM generation with tool calling
        # 3. Tool execution coordination
        # 4. Result parsing into ComparisonResult
        result = await b.CompareHypothesesWithTools(
            hypothesis_a_id=hypothesis_a_id,
            hypothesis_b_id=hypothesis_b_id,
            comparison_depth=comparison_depth
        )

        return result
```

---

## Testing Guidelines

### Unit Tests for Tool Handlers

Test each tool handler in isolation:

```python
# tests/unit/test_get_hypothesis_details_tool.py

import pytest
from unittest.mock import AsyncMock
from src.tools.ranking.get_hypothesis_details import GetHypothesisDetailsHandler
from src.core.models import Hypothesis

@pytest.fixture
def mock_context():
    """Mock Context Memory."""
    context = AsyncMock()
    return context

@pytest.fixture
def handler(mock_context):
    """Create handler with mock context."""
    return GetHypothesisDetailsHandler(context_memory=mock_context)

@pytest.mark.asyncio
async def test_get_hypothesis_details_success(handler, mock_context):
    """Test successful hypothesis fetch."""
    # Arrange
    hypothesis = Hypothesis(
        id="hyp-123",
        content="Test hypothesis",
        domain="biology",
        elo_rating=1500,
        win_count=10,
        loss_count=5
    )
    mock_context.get_hypothesis.return_value = hypothesis

    parameters = {"hypothesis_id": "hyp-123"}

    # Act
    result = await handler.execute(parameters)

    # Assert
    assert result["hypothesis_id"] == "hyp-123"
    assert result["content"] == "Test hypothesis"
    assert result["elo_rating"] == 1500
    assert result["match_count"] == 15
    assert "embedding" not in result  # Not requested

@pytest.mark.asyncio
async def test_get_hypothesis_details_not_found(handler, mock_context):
    """Test hypothesis not found."""
    # Arrange
    mock_context.get_hypothesis.return_value = None
    parameters = {"hypothesis_id": "nonexistent"}

    # Act
    result = await handler.execute(parameters)

    # Assert
    assert "error" in result
    assert "not found" in result["error"].lower()
```

### Integration Tests for Tool Calling

Test full tool calling workflow:

```python
# tests/integration/test_phase7_6_tool_calling.py

import pytest
from src.tools.tool_registry import get_registry
from src.tools.tool_executor import get_tool_executor
from src.providers.argo_provider import ArgoProvider

@pytest.mark.asyncio
async def test_tool_calling_workflow(argo_provider, context_memory):
    """Test complete tool calling workflow."""
    # Setup
    registry = get_registry()
    registry.clear()

    # Register tools
    from src.tools.ranking import register_ranking_tools
    register_ranking_tools(context_memory)

    # Create hypotheses
    hyp_a = await context_memory.store_hypothesis(
        Hypothesis(content="Hypothesis A", domain="biology", elo_rating=1500)
    )
    hyp_b = await context_memory.store_hypothesis(
        Hypothesis(content="Hypothesis B", domain="biology", elo_rating=1400)
    )

    # Prepare messages
    messages = [
        {
            "role": "system",
            "content": "You are a hypothesis comparison expert."
        },
        {
            "role": "user",
            "content": f"Compare hypothesis {hyp_a.id} and {hyp_b.id}. Use tools to fetch details."
        }
    ]

    # Execute with tool calling
    response = await argo_provider.execute_tool_call_workflow(
        messages=messages,
        tools=["get_hypothesis_details"],
        model="claudeopus4"
    )

    # Assert
    assert response is not None
    assert hyp_a.id in response or hyp_b.id in response
```

### Real LLM Tests for Token Reduction

Verify actual token reduction benefits:

```python
# tests/integration/test_phase7_6_tool_calling_real.py

import pytest

@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_tool_calling_token_reduction(argo_provider, context_memory):
    """Verify tool calling reduces token usage."""
    # Create 20 hypotheses
    hypotheses = []
    for i in range(20):
        hyp = await context_memory.store_hypothesis(
            Hypothesis(content=f"Hypothesis {i}", domain="biology")
        )
        hypotheses.append(hyp)

    # Approach 1: Load all context (baseline)
    all_context = "\n\n".join(
        f"Hypothesis {h.id}: {h.content}" for h in hypotheses
    )
    messages_baseline = [
        {
            "role": "system",
            "content": "You are a hypothesis analyzer."
        },
        {
            "role": "user",
            "content": f"Analyze these hypotheses:\n\n{all_context}\n\nWhich is most novel?"
        }
    ]

    response_baseline = await argo_provider.generate(
        messages=messages_baseline,
        model="claudeopus4"
    )
    baseline_tokens = response_baseline.usage.prompt_tokens

    # Approach 2: Use tools (optimized)
    messages_tools = [
        {
            "role": "system",
            "content": "You are a hypothesis analyzer with access to tools."
        },
        {
            "role": "user",
            "content": f"Analyze hypotheses {[h.id for h in hypotheses]}. Use get_hypothesis_details tool to fetch only the most promising ones for novelty analysis."
        }
    ]

    response_tools = await argo_provider.execute_tool_call_workflow(
        messages=messages_tools,
        tools=["get_hypothesis_details"],
        model="claudeopus4"
    )
    tools_tokens = response_tools.usage.prompt_tokens

    # Assert token reduction
    reduction_percent = ((baseline_tokens - tools_tokens) / baseline_tokens) * 100
    assert reduction_percent >= 30  # At least 30% reduction
```

---

## Best Practices

### 1. Tool Granularity

**Good:** Focused, single-purpose tools
```python
# ✅ GOOD: Specific, focused tool
get_hypothesis_details(hypothesis_id: str, include_embedding: bool)
get_hypothesis_reviews(hypothesis_id: str, review_type: str)
```

**Bad:** Monolithic, multi-purpose tools
```python
# ❌ BAD: Does too many things
get_all_hypothesis_data(hypothesis_id: str, include_reviews: bool,
                         include_tournaments: bool, include_similar: bool)
```

### 2. Parameter Design

**Good:** Clear, self-documenting parameters
```python
{
    "hypothesis_id": {
        "type": "string",
        "description": "UUID of the hypothesis to fetch",
        "pattern": "^[0-9a-f-]{36}$"
    },
    "review_type": {
        "type": "string",
        "enum": ["novelty", "correctness", "testability"],
        "description": "Type of reviews to fetch"
    }
}
```

**Bad:** Ambiguous or complex parameters
```python
{
    "id": {  # ❌ Too vague
        "type": "string"
    },
    "options": {  # ❌ Too complex
        "type": "object",
        "additionalProperties": True
    }
}
```

### 3. Error Handling

**Always return structured errors to LLM:**

```python
async def execute(self, parameters: dict) -> dict:
    """Execute tool with robust error handling."""
    try:
        # Business logic
        result = await self._do_work(parameters)
        return result

    except ValueError as e:
        # Validation error - LLM can retry with better params
        return {
            "error": f"Invalid parameter: {str(e)}",
            "error_type": "validation_error",
            "can_retry": True
        }

    except Exception as e:
        # Unexpected error - LLM should try different approach
        return {
            "error": f"Tool execution failed: {str(e)}",
            "error_type": "execution_error",
            "can_retry": False
        }
```

### 4. Performance Optimization

**Use timeouts and limits:**

```python
@dataclass
class ToolDefinition:
    timeout_seconds: int = 30  # Prevent hanging
    max_result_size: int = 10_000  # Prevent token overflow

async def execute(self, parameters: dict) -> dict:
    """Execute with size limits."""
    result = await self._fetch_data(parameters)

    # Truncate large results
    if len(json.dumps(result)) > self.max_result_size:
        result = self._summarize(result)

    return result
```

### 5. Testing Requirements

**Every tool handler MUST have:**
- ✅ Unit tests for success case
- ✅ Unit tests for error cases
- ✅ Unit tests for edge cases (empty data, large data)
- ✅ Integration test with Context Memory
- ✅ Real LLM test for token reduction (if applicable)

---

## Common Patterns

### Pattern 1: Selective Context Loading (Ranking Agent)

**Problem:** Tournament needs context for 2 hypotheses, but loading all 50 wastes tokens.

**Solution:** LLM fetches only what it needs.

```baml
function CompareHypothesesWithTools(
    hypothesis_a_id: string,
    hypothesis_b_id: string
) -> ComparisonResult {
    prompt #"
        PROCESS:
        1. get_hypothesis_details for hypothesis A
        2. get_hypothesis_details for hypothesis B
        3. Compare and determine winner
    "#
}
```

**Token Reduction:** 40-60%

### Pattern 2: Aggregate-First Approach (Meta-Review Agent)

**Problem:** Synthesizing 100+ hypotheses exceeds context limits.

**Solution:** Fetch aggregates first, then drill down.

```baml
function SynthesizeResearchWithTools() -> MetaReview {
    prompt #"
        PROCESS:
        1. get_review_statistics to understand patterns
        2. get_reviews_by_pattern for most frequent patterns
        3. get_top_hypotheses_summary for winners
        4. Synthesize high-level findings
        5. ONLY if needed: get_hypothesis_details for specific examples
    "#
}
```

**Token Reduction:** 70-93%

### Pattern 3: Iterative Query Refinement (Literature Search)

**Problem:** Initial search may not find relevant papers.

**Solution:** LLM refines queries iteratively.

```baml
function GenerateHypothesisFromLiteratureWithTools(
    research_goal: string
) -> HypothesisWithEvidence {
    prompt #"
        PROCESS:
        1. search_semantic_scholar with initial query from research_goal
        2. Analyze results - relevant?
        3. If not relevant: refine query and search again
        4. get_paper_details for most promising papers
        5. Generate hypothesis
        6. verify_citation for all citations (zero hallucinations!)
    "#
}
```

**Token Reduction:** 60-80%
**Key Benefit:** Zero hallucinated citations via `verify_citation`

### Pattern 4: Strategy-Adaptive Loading (Evolution Agent)

**Problem:** Different evolution strategies need different context.

**Solution:** Load context based on strategy.

```baml
function EvolveHypothesisWithTools(
    hypothesis_id: string,
    strategy: string  // "refine" | "combine" | "simplify" | "paradigm_shift"
) -> EvolvedHypothesis {
    prompt #"
        PROCESS (strategy-specific):

        REFINE:
        1. get_hypothesis_weaknesses
        2. search_improvement_evidence for each weakness
        3. Integrate improvements

        COMBINE:
        1. get_complementary_hypotheses
        2. Synthesize best elements

        SIMPLIFY:
        1. get_hypothesis_details (basic info only)
        2. Reduce complexity

        PARADIGM_SHIFT:
        1. get_hypothesis_details
        2. extract_debate_insights for alternative perspectives
        3. Generate radical alternative
    "#
}
```

**Token Reduction:** 50-70%

### Pattern 5: LLM + Tools = Simplified Architecture (Conversational AI)

**Problem:** Intent router + handlers + BAML = complex architecture.

**Solution:** LLM with tools handles everything.

```python
# OLD APPROACH (3 components)
class ConversationGraph:
    def _create_graph(self):
        graph.add_node("intent_router", self._route_intent)
        graph.add_node("start_research_handler", self._handle_start_research)
        graph.add_node("generate_handler", self._handle_generate)
        # ... 10 more handlers

# NEW APPROACH (1 component)
class ConversationGraph:
    def _create_tool_enhanced_graph(self):
        graph.add_node("handle_with_tools", self._handle_message_with_tools)
        # Done! LLM + tools handle everything
```

**Code Reduction:** 50%
**Key Benefit:** Natural parameter extraction (LLM understands vs regex)

---

## Troubleshooting

### Tool Not Being Called

**Symptom:** LLM generates text instead of calling tool.

**Causes:**
1. Tool description unclear
2. Tool not registered
3. Tool not included in `tools` parameter

**Solution:**
```python
# 1. Improve description
description="Fetch full hypothesis details including content, Elo rating, and match history. Use this when you need to analyze or compare hypotheses."

# 2. Verify registration
registry = get_registry()
print(registry.list_tools())  # Should include your tool

# 3. Include in request
response = await argo_provider.generate_with_tools(
    messages=messages,
    tools=["get_hypothesis_details"],  # ← Explicitly include
    model="claudeopus4"
)
```

### Tool Call Fails with Timeout

**Symptom:** Tool execution exceeds timeout.

**Causes:**
1. Slow external API
2. Large data fetch
3. Inefficient handler logic

**Solution:**
```python
# 1. Increase timeout for slow operations
ToolDefinition(
    name="download_pdf",
    timeout_seconds=60  # ← Longer timeout
)

# 2. Paginate large data
async def execute(self, parameters: dict) -> dict:
    limit = parameters.get("limit", 20)  # ← Limit results
    offset = parameters.get("offset", 0)

    results = await self._fetch_paginated(limit, offset)
    return results

# 3. Add caching
async def execute(self, parameters: dict) -> dict:
    cache_key = f"hyp_{parameters['hypothesis_id']}"

    # Check cache first
    cached = await self.cache.get(cache_key)
    if cached:
        return cached

    result = await self._fetch_data(parameters)
    await self.cache.set(cache_key, result, ttl=300)
    return result
```

### Token Reduction Not Achieved

**Symptom:** Tool calling uses same or more tokens as baseline.

**Causes:**
1. Tool results too verbose
2. LLM fetching unnecessary data
3. No aggregation before detail fetch

**Solution:**
```python
# 1. Summarize tool results
async def execute(self, parameters: dict) -> dict:
    full_data = await self._fetch_all()

    # Return summary, not full data
    return {
        "summary": self._summarize(full_data),
        "count": len(full_data),
        "top_3": full_data[:3]  # Only top items
    }

# 2. Update prompt to guide LLM
prompt #"
    IMPORTANT: Fetch only the minimum data needed.
    Start with summary tools (get_review_statistics) before detail tools.
    Only use get_hypothesis_details if you need specific hypothesis content.
"#

# 3. Add aggregate tools
registry.register(
    ToolDefinition(
        name="get_review_statistics",  # ← Aggregate first
        description="Get summary statistics about reviews (pattern frequencies, average scores). Use this BEFORE fetching individual reviews."
    )
)
```

### LLM Makes Wrong Tool Choice

**Symptom:** LLM calls wrong tool for the task.

**Causes:**
1. Ambiguous tool descriptions
2. Similar tool names
3. Missing tool for the task

**Solution:**
```python
# 1. Clarify descriptions with examples
description="""
Fetch full hypothesis details including content, Elo rating, and match history.

Use this tool when you need to:
- Compare two hypotheses
- Analyze hypothesis content
- Check Elo ratings

Do NOT use this tool for:
- Fetching reviews (use get_hypothesis_reviews)
- Finding similar hypotheses (use get_similar_hypotheses)
"""

# 2. Use distinct naming
# ❌ BAD
get_hypothesis()
get_hypothesis_data()

# ✅ GOOD
get_hypothesis_details()
get_hypothesis_reviews()
get_hypothesis_tournaments()
```

---

## Appendix: Tool Catalog

### Ranking Agent Tools (Phase 11)

| Tool | Purpose | Token Impact |
|------|---------|--------------|
| `get_hypothesis_details` | Fetch hypothesis content and metrics | Replaces full context |
| `get_hypothesis_reviews` | Fetch reviews for hypothesis | Selective review loading |
| `get_similar_hypotheses` | Find similar hypotheses | Context enrichment |
| `get_tournament_history` | Fetch match history | Historical analysis |
| `calculate_diversity_score` | Compute diversity metric | Avoid redundant comparisons |

### Evolution Agent Tools (Phase 12)

| Tool | Purpose | Token Impact |
|------|---------|--------------|
| `get_hypothesis_weaknesses` | Extract weaknesses from reviews | Focused improvement |
| `search_improvement_evidence` | Find literature for weakness | Evidence-based evolution |
| `validate_evolved_hypothesis` | Check if evolution addresses weaknesses | Quality assurance |
| `get_complementary_hypotheses` | Find mergeable hypotheses | Combination strategy |
| `extract_debate_insights` | Get alternative perspectives | Paradigm shift strategy |

### Meta-Review Agent Tools (Phase 14)

| Tool | Purpose | Token Impact |
|------|---------|--------------|
| `get_review_statistics` | Get aggregate review metrics | 70-93% reduction |
| `get_reviews_by_pattern` | Fetch reviews mentioning pattern | Selective detail fetch |
| `get_iteration_comparison` | Compare two iterations | Trend analysis |
| `get_hypothesis_cluster_summary` | Get cluster statistics | Group-level insights |
| `calculate_consensus_metrics` | Measure agreement across reviews | Consensus identification |

### Literature Search Tools (Phase 19)

| Tool | Purpose | Token Impact |
|------|---------|--------------|
| `search_semantic_scholar` | Search papers by query | Iterative refinement |
| `get_paper_details` | Fetch paper metadata | Selective paper analysis |
| `verify_citation` | Check if DOI exists | Zero hallucinations |
| `download_pdf` | Download paper PDF | Deep analysis |
| `analyze_citation_network` | Get citation relationships | Context discovery |

### Conversational AI Tools (Phase 21)

| Tool | Purpose | Code Impact |
|------|---------|-------------|
| `start_research` | Start research project | 50% code reduction |
| `generate_hypotheses` | Generate hypotheses | Replaces intent handler |
| `rank_hypotheses` | Run tournament | Replaces intent handler |
| `evolve_hypothesis` | Evolve hypothesis | Replaces intent handler |
| `get_research_status` | Get project status | Replaces status handler |
| `export_results` | Export research results | Replaces export handler |

---

## References

- [IMPLEMENTATION_PLAN.md Phase 7.6](/Users/jplfaria/repos/CogniscientAssistant/IMPLEMENTATION_PLAN.md)
- [Spec 009: Ranking Agent](/Users/jplfaria/repos/CogniscientAssistant/specs/009-ranking-agent.md)
- [Spec 010: Evolution Agent](/Users/jplfaria/repos/CogniscientAssistant/specs/010-evolution-agent.md)
- [Spec 012: Meta-Review Agent](/Users/jplfaria/repos/CogniscientAssistant/specs/012-meta-review-agent.md)
- [Spec 029: Scientific Literature Search](/Users/jplfaria/repos/CogniscientAssistant/specs/029-scientific-literature-search.md)
- [Spec 031: Conversational AI Architecture](/Users/jplfaria/repos/CogniscientAssistant/specs/031-conversational-ai-architecture.md)
- [OpenAI Function Calling Documentation](https://platform.openai.com/docs/guides/function-calling)
- [Argo Gateway API Documentation](internal)
