# Argo Tool Calling Integration Plan
**Date:** October 22, 2025
**Status:** Ready to Implement

## Executive Summary

We are **already using argo-proxy** and have the infrastructure for tool calling. We just need to integrate it with our BAML-based agent system.

### Key Clarifications

1. **BAML ≠ Tool Calling**
   - BAML: Structured output parsing (what we use now)
   - Tool Calling: External function execution (what we should add)
   - **They complement each other!**

2. **We're Already Using Latest Models**
   - ✅ Current default: `gpto3` (GPT o3)
   - ✅ Using argo-proxy for OpenAI-compatible interface
   - ✅ Have access to all latest models

3. **What We're Missing**
   - Native tool calling integration with argo-proxy
   - Tool definitions for agents
   - Tool executor layer

---

## How Tool Calling Works with Argo-Proxy

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Agent (Python)                          │
│  - Uses BAML for structured outputs                     │
│  - Uses OpenAI SDK for tool calling                     │
└──────────────────┬──────────────────────────────────────┘
                   │
                   │ OpenAI SDK call with tools=[ ... ]
                   │
┌──────────────────▼──────────────────────────────────────┐
│               argo-proxy (localhost:8000)                │
│  - Converts OpenAI format → Argo Gateway format         │
│  - Handles vendor differences (OpenAI/Claude/Gemini)    │
└──────────────────┬──────────────────────────────────────┘
                   │
                   │ Argo Gateway API call
                   │
┌──────────────────▼──────────────────────────────────────┐
│           Argo Gateway (apps.inside.anl.gov)             │
│  - Routes to appropriate model                           │
│  - Returns tool calls in response                        │
└──────────────────┬──────────────────────────────────────┘
                   │
                   │ LLM response with tool_calls
                   │
┌──────────────────▼──────────────────────────────────────┐
│            Tool Executor (Python)                        │
│  - Executes requested tools                              │
│  - Returns results to LLM                                │
│  - Continues conversation                                │
└──────────────────────────────────────────────────────────┘
```

### Example from Reference Files

**From `argoproxy-function_call_multitools.py`:**

```python
import openai

# Connect to argo-proxy
client = openai.OpenAI(
    api_key="whatever",  # argo-proxy doesn't need real key
    base_url="http://localhost:8000/v1",
)

# Define tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_literature",
            "description": "Search scientific papers on Semantic Scholar",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "limit": {"type": "integer", "description": "Max results"}
                },
                "required": ["query"]
            }
        }
    }
]

# Call LLM with tools
response = client.chat.completions.create(
    model="argo:gpto3",  # Note the "argo:" prefix
    messages=[
        {"role": "user", "content": "Find papers about liver fibrosis"}
    ],
    tools=tools,
    tool_choice="auto"
)

# LLM response includes tool_calls
if response.choices[0].message.tool_calls:
    for tool_call in response.choices[0].message.tool_calls:
        print(f"LLM wants to call: {tool_call.function.name}")
        print(f"With arguments: {tool_call.function.arguments}")
```

---

## Integration Plan

### Phase 1: Add OpenAI SDK Tool Calling (1 day)

**Goal:** Enable agents to use tool calling via OpenAI SDK

#### Step 1.1: Add OpenAI SDK to Dependencies

**File:** `pyproject.toml` or `requirements.txt`

```toml
openai = "^1.0.0"  # For tool calling via argo-proxy
```

#### Step 1.2: Create Tool Definition Registry

**File:** `src/tools/tool_registry.py` (NEW)

```python
"""Registry of tools available to agents."""

from typing import Dict, List, Callable, Any
import json


class ToolDefinition:
    """Defines a tool that LLMs can call."""

    def __init__(
        self,
        name: str,
        description: str,
        parameters: Dict[str, Any],
        executor: Callable
    ):
        self.name = name
        self.description = description
        self.parameters = parameters
        self.executor = executor

    def to_openai_schema(self) -> Dict[str, Any]:
        """Convert to OpenAI tool schema."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters
            }
        }

    async def execute(self, arguments: Dict[str, Any]) -> Any:
        """Execute the tool with given arguments."""
        return await self.executor(**arguments)


class ToolRegistry:
    """Registry of all available tools."""

    def __init__(self):
        self._tools: Dict[str, ToolDefinition] = {}

    def register(self, tool: ToolDefinition):
        """Register a tool."""
        self._tools[tool.name] = tool

    def get_tool_schemas(self) -> List[Dict[str, Any]]:
        """Get OpenAI-compatible schemas for all tools."""
        return [tool.to_openai_schema() for tool in self._tools.values()]

    def get_tool(self, name: str) -> ToolDefinition:
        """Get a tool by name."""
        if name not in self._tools:
            raise ValueError(f"Tool not found: {name}")
        return self._tools[name]

    async def execute_tool(self, name: str, arguments: str) -> Any:
        """Execute a tool by name with JSON arguments."""
        tool = self.get_tool(name)
        args = json.loads(arguments)
        return await tool.execute(args)
```

#### Step 1.3: Create Tool Executor Wrapper

**File:** `src/tools/tool_executor.py` (NEW)

```python
"""Tool execution wrapper for LLM tool calling."""

import openai
from typing import List, Dict, Any, Callable
import json
import os

from src.tools.tool_registry import ToolRegistry


class ToolExecutor:
    """Executes multi-turn tool calling workflows with LLMs."""

    def __init__(self, registry: ToolRegistry):
        self.registry = registry

        # Initialize OpenAI client pointing to argo-proxy
        self.client = openai.AsyncOpenAI(
            api_key="not-needed",
            base_url=os.getenv("ARGO_PROXY_URL", "http://localhost:8000/v1")
        )

        self.default_model = os.getenv("DEFAULT_MODEL", "argo:gpto3")
        self.max_iterations = 5  # Prevent infinite loops

    async def execute_with_tools(
        self,
        messages: List[Dict[str, str]],
        available_tools: List[str] = None,
        model: str = None
    ) -> Dict[str, Any]:
        """Execute a conversation with tool calling support.

        Args:
            messages: Conversation messages
            available_tools: List of tool names to make available (None = all)
            model: Model to use (None = default)

        Returns:
            Dict with final_response, tool_calls_made, iterations
        """
        model = model or self.default_model

        # Get tool schemas
        if available_tools:
            tools = [
                self.registry.get_tool(name).to_openai_schema()
                for name in available_tools
            ]
        else:
            tools = self.registry.get_tool_schemas()

        conversation = messages.copy()
        tool_calls_made = []
        iterations = 0

        while iterations < self.max_iterations:
            # Call LLM with current conversation and available tools
            response = await self.client.chat.completions.create(
                model=model,
                messages=conversation,
                tools=tools,
                tool_choice="auto"
            )

            message = response.choices[0].message

            # Check if LLM wants to call tools
            if not message.tool_calls:
                # No more tool calls, return final response
                return {
                    "final_response": message.content,
                    "tool_calls_made": tool_calls_made,
                    "iterations": iterations,
                    "conversation": conversation
                }

            # Add assistant message to conversation
            conversation.append({
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    }
                    for tc in message.tool_calls
                ]
            })

            # Execute each tool call
            for tool_call in message.tool_calls:
                tool_name = tool_call.function.name
                arguments = tool_call.function.arguments

                try:
                    # Execute tool
                    result = await self.registry.execute_tool(tool_name, arguments)

                    # Record tool call
                    tool_calls_made.append({
                        "tool": tool_name,
                        "arguments": json.loads(arguments),
                        "result": result
                    })

                    # Add tool result to conversation
                    conversation.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_name,
                        "content": json.dumps(result)
                    })

                except Exception as e:
                    # Add error to conversation
                    conversation.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_name,
                        "content": json.dumps({"error": str(e)})
                    })

            iterations += 1

        raise RuntimeError(f"Max iterations ({self.max_iterations}) exceeded")
```

#### Step 1.4: Define Literature Search Tools

**File:** `src/tools/literature_tools.py` (NEW)

```python
"""Tools for literature search and retrieval."""

from typing import Dict, List, Any
import httpx

from src.tools.tool_registry import ToolDefinition


async def search_semantic_scholar(query: str, limit: int = 10) -> Dict[str, Any]:
    """Search Semantic Scholar for papers.

    Args:
        query: Search query
        limit: Maximum number of results

    Returns:
        Dict with papers list
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.semanticscholar.org/graph/v1/paper/search",
            params={
                "query": query,
                "limit": limit,
                "fields": "title,abstract,authors,year,citationCount,url"
            }
        )
        response.raise_for_status()
        data = response.json()

        return {
            "papers": [
                {
                    "title": paper.get("title"),
                    "abstract": paper.get("abstract"),
                    "authors": [a.get("name") for a in paper.get("authors", [])],
                    "year": paper.get("year"),
                    "citations": paper.get("citationCount"),
                    "url": paper.get("url")
                }
                for paper in data.get("data", [])
            ],
            "total": data.get("total", 0)
        }


async def get_paper_details(paper_id: str) -> Dict[str, Any]:
    """Get detailed information about a paper.

    Args:
        paper_id: Semantic Scholar paper ID

    Returns:
        Dict with paper details
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"https://api.semanticscholar.org/graph/v1/paper/{paper_id}",
            params={
                "fields": "title,abstract,authors,year,citationCount,references,citations,url,venue"
            }
        )
        response.raise_for_status()
        return response.json()


# Define tool schemas
SEARCH_LITERATURE_TOOL = ToolDefinition(
    name="search_literature",
    description="Search for scientific papers on Semantic Scholar by keyword or topic",
    parameters={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query (e.g., 'liver fibrosis mechanisms')"
            },
            "limit": {
                "type": "integer",
                "description": "Maximum number of results to return (default: 10, max: 100)",
                "default": 10
            }
        },
        "required": ["query"]
    },
    executor=search_semantic_scholar
)

GET_PAPER_DETAILS_TOOL = ToolDefinition(
    name="get_paper_details",
    description="Get detailed information about a specific paper using its Semantic Scholar ID",
    parameters={
        "type": "object",
        "properties": {
            "paper_id": {
                "type": "string",
                "description": "The Semantic Scholar paper ID"
            }
        },
        "required": ["paper_id"]
    },
    executor=get_paper_details
)
```

---

### Phase 2: Integrate with Generation Agent (2 days)

**Goal:** Enable Generation Agent to search literature during hypothesis generation

#### Step 2.1: Update Generation Agent

**File:** `src/agents/generation_agent.py`

```python
from src.tools.tool_registry import ToolRegistry
from src.tools.tool_executor import ToolExecutor
from src.tools.literature_tools import SEARCH_LITERATURE_TOOL, GET_PAPER_DETAILS_TOOL


class GenerationAgent:
    def __init__(self, llm_provider, context_memory, safety_logger):
        self.llm_provider = llm_provider
        self.context_memory = context_memory
        self.safety_logger = safety_logger

        # Initialize tool registry
        self.tool_registry = ToolRegistry()
        self.tool_registry.register(SEARCH_LITERATURE_TOOL)
        self.tool_registry.register(GET_PAPER_DETAILS_TOOL)

        # Initialize tool executor
        self.tool_executor = ToolExecutor(self.tool_registry)

    async def generate_from_literature(
        self,
        task: Task,
        topic: str
    ) -> Hypothesis:
        """Generate hypothesis using literature search tools.

        Args:
            task: Task containing research goal
            topic: Topic to search literature for

        Returns:
            Hypothesis grounded in literature
        """
        # Prepare messages
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a scientific researcher generating hypotheses. "
                    "You have access to literature search tools. "
                    "Use them to find relevant papers before generating hypotheses."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Generate a novel, testable hypothesis about: {topic}\n\n"
                    f"Research goal: {task.description}\n\n"
                    "Steps:\n"
                    "1. Search for relevant literature\n"
                    "2. Review key findings\n"
                    "3. Identify gaps\n"
                    "4. Propose a hypothesis that addresses a gap"
                )
            }
        ]

        # Execute with tools
        result = await self.tool_executor.execute_with_tools(
            messages=messages,
            available_tools=["search_literature", "get_paper_details"],
            model=os.getenv("GENERATION_MODEL", "argo:claudeopus41")
        )

        # Parse final response into Hypothesis using BAML
        # (BAML still used for structured output!)
        hypothesis_text = result["final_response"]

        # Extract citations from tool calls
        citations = []
        for tool_call in result["tool_calls_made"]:
            if tool_call["tool"] == "search_literature":
                for paper in tool_call["result"].get("papers", []):
                    citations.append({
                        "title": paper["title"],
                        "url": paper["url"],
                        "year": paper["year"]
                    })

        # Use BAML to structure the hypothesis
        hypothesis = await self.baml_client.GenerateHypothesisStructured(
            hypothesis_text=hypothesis_text,
            citations=citations
        )

        return hypothesis
```

---

## BAML + Tool Calling: How They Work Together

### Example Workflow

```python
# 1. Agent uses Tool Calling to get data
result = await tool_executor.execute_with_tools(
    messages=[
        {"role": "user", "content": "Generate hypothesis about liver fibrosis"}
    ],
    available_tools=["search_literature"]
)

# LLM process:
# - Calls search_literature("liver fibrosis mechanisms")
# - Receives: [{title: "...", abstract: "..."}, ...]
# - Generates hypothesis based on papers
# - Returns: "Based on Wang et al. (2023), I hypothesize that..."

# 2. Agent uses BAML to structure the output
hypothesis = await baml_client.GenerateHypothesis(
    text=result["final_response"],
    citations=extract_citations(result["tool_calls_made"])
)

# BAML ensures:
# - hypothesis.claim is a string
# - hypothesis.rationale is a string
# - hypothesis.citations is a list of Citation objects
# - All required fields are present
```

### Key Insight

**Tool Calling = DURING generation** (LLM decides what data to fetch)
**BAML = AFTER generation** (ensure output matches schema)

They complement each other perfectly:
- Tool calling makes LLM outputs more accurate (grounded in data)
- BAML makes LLM outputs more reliable (typed and validated)

---

## Implementation Priority

### Immediate (This Week)

1. **Add OpenAI SDK** - 15 minutes
2. **Create tool registry** - 2 hours
3. **Create tool executor** - 3 hours
4. **Define literature tools** - 2 hours
5. **Test with simple example** - 2 hours

**Total:** ~1 day

### Next Week

6. **Integrate with Generation Agent** - 1 day
7. **Add comprehensive tests** - 1 day
8. **Update documentation** - 0.5 days

**Total:** ~2.5 days

### Phase 19 (When Ready)

9. **Expand to all agents** - 1 week
10. **Add more tools** (validation, clustering, etc.) - 1 week

---

## Testing Strategy

### Unit Tests

**File:** `tests/unit/test_tool_executor.py`

```python
import pytest
from src.tools.tool_registry import ToolRegistry, ToolDefinition
from src.tools.tool_executor import ToolExecutor


@pytest.mark.asyncio
async def test_tool_execution():
    """Test basic tool execution."""
    registry = ToolRegistry()

    # Register a simple tool
    async def add(a: int, b: int) -> int:
        return a + b

    registry.register(ToolDefinition(
        name="add",
        description="Add two numbers",
        parameters={
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"}
            },
            "required": ["a", "b"]
        },
        executor=add
    ))

    executor = ToolExecutor(registry)

    # Execute with tools
    result = await executor.execute_with_tools(
        messages=[
            {"role": "user", "content": "What is 5 + 3?"}
        ],
        available_tools=["add"]
    )

    # Should have called the add tool
    assert len(result["tool_calls_made"]) > 0
    assert result["tool_calls_made"][0]["tool"] == "add"
    assert result["tool_calls_made"][0]["result"] == 8
```

### Integration Tests

**File:** `tests/integration/test_generation_with_tools.py`

```python
@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_generation_agent_with_literature_search():
    """Test Generation Agent using literature search tools."""
    agent = GenerationAgent(...)

    task = Task(
        description="Find novel approaches to liver fibrosis treatment"
    )

    hypothesis = await agent.generate_from_literature(
        task=task,
        topic="liver fibrosis mechanisms"
    )

    # Verify hypothesis is grounded in literature
    assert len(hypothesis.citations) > 0
    assert "liver" in hypothesis.claim.lower() or "fibrosis" in hypothesis.claim.lower()

    # Verify BAML structured it correctly
    assert isinstance(hypothesis.claim, str)
    assert isinstance(hypothesis.rationale, str)
    assert isinstance(hypothesis.citations, list)
```

---

## Summary

### What We Have
- ✅ argo-proxy running (localhost:8000)
- ✅ Latest models (gpto3)
- ✅ BAML for structured outputs
- ✅ Reference examples for tool calling

### What We Need
- ❌ OpenAI SDK integration
- ❌ Tool registry and executor
- ❌ Literature search tools
- ❌ Agent integration

### Time Estimate
- **Phase 1:** 1 day (basic infrastructure)
- **Phase 2:** 2.5 days (agent integration + testing)
- **Total:** ~3.5 days for complete tool calling support

### Key Insight
Tool calling and BAML are **complementary**:
- Tool calling: Get accurate data during generation
- BAML: Structure the output after generation

Together they make agents more **accurate** (tool data) and **reliable** (typed outputs).
