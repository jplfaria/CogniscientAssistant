# Specification 033: Tool Calling Infrastructure

**Status:** Active
**Version:** 1.0
**Last Updated:** 2025-10-22
**Dependencies:** 023-llm-abstraction.md, 024-argo-gateway-integration.md

## Overview

This specification defines the centralized tool calling infrastructure that enables LLMs to dynamically invoke external functions during generation. Tool calling (native function calling) complements BAML's structured output generation by providing dynamic data retrieval, system actions, and iterative workflows.

## Motivation

**BAML Limitation:** BAML excels at structured output generation but cannot:
- Fetch data from external sources during generation
- Make decisions based on intermediate results
- Call system APIs or update databases
- Iterate and refine based on tool outputs

**Tool Calling Solution:** Native function calling allows LLMs to:
- Dynamically retrieve data as needed (40-90% token reduction)
- Perform system actions (update Elo ratings, record matches)
- Chain multiple operations in sequence
- Validate and verify data before using it

**Key Insight:** BAML and tool calling are complementary:
- **BAML**: Structured output parsing and validation (type-safe schemas)
- **Tools**: Dynamic data retrieval and system actions (runtime flexibility)

See `docs/baml-vs-tool-calling.md` for detailed comparison.

## Architecture

### Core Components

```
┌─────────────────────────────────────────────────────┐
│                  LLM Provider                        │
│           (Argo/OpenAI-compatible API)              │
└────────────────────┬────────────────────────────────┘
                     │
                     │ Calls functions during generation
                     ▼
         ┌───────────────────────┐
         │    ToolRegistry       │
         │  (Central Registry)   │
         └───────────┬───────────┘
                     │
                     │ Dispatch to handlers
                     ▼
         ┌───────────────────────┐
         │    ToolExecutor       │
         │  (Execution Engine)   │
         └───────────┬───────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
   ┌────────┐  ┌────────┐  ┌────────┐
   │ Data   │  │System  │  │External│
   │ Tools  │  │Action  │  │  API   │
   │        │  │Tools   │  │ Tools  │
   └────────┘  └────────┘  └────────┘
```

### Tool Categories

**1. Data Retrieval Tools**
- Get hypothesis details
- Fetch reviews for hypothesis
- Retrieve match history
- Query proximity graph
- Get review statistics

**2. System Action Tools**
- Update Elo rating
- Record tournament match
- Store hypothesis
- Update review count
- Trigger interventions

**3. External API Tools**
- Search Semantic Scholar
- Verify citations
- Download papers (paper-qa)
- Fetch literature metadata

**4. Conversational Tools**
- Start research
- Generate hypotheses
- Review hypothesis
- Rank hypotheses
- Evolve hypothesis

## Component Details

### 1. ToolRegistry

**File:** `src/llm/tool_registry.py`

```python
from typing import Dict, List, Callable, Any, Optional
from dataclasses import dataclass
from abc import ABC, abstractmethod
import inspect


@dataclass
class ToolDefinition:
    """Tool metadata for LLM function calling."""
    name: str
    description: str
    parameters: Dict[str, Any]  # JSON Schema
    handler: 'ToolHandler'


class ToolHandler(ABC):
    """Base class for tool implementations."""

    @abstractmethod
    async def execute(self, parameters: Dict[str, Any]) -> Any:
        """
        Execute the tool with given parameters.

        Args:
            parameters: Tool parameters from LLM

        Returns:
            Tool execution result (JSON-serializable)
        """
        pass


class ToolRegistry:
    """Central registry for all available tools."""

    def __init__(self):
        self._tools: Dict[str, ToolDefinition] = {}

    def register(
        self,
        name: str,
        handler: ToolHandler,
        description: str,
        parameters: Optional[Dict[str, Any]] = None
    ):
        """
        Register a tool.

        Args:
            name: Tool name (must be unique)
            handler: ToolHandler instance
            description: Human-readable description for LLM
            parameters: JSON Schema for parameters (auto-generated if None)
        """
        if parameters is None:
            parameters = self._generate_schema_from_handler(handler)

        self._tools[name] = ToolDefinition(
            name=name,
            description=description,
            parameters=parameters,
            handler=handler
        )

    def get_tool(self, name: str) -> Optional[ToolDefinition]:
        """Get tool definition by name."""
        return self._tools.get(name)

    def list_tools(self) -> List[str]:
        """List all registered tool names."""
        return list(self._tools.keys())

    def get_tools_for_llm(self) -> List[Dict[str, Any]]:
        """
        Get tool definitions in OpenAI function calling format.

        Returns:
            List of tool definitions for LLM API
        """
        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters
                }
            }
            for tool in self._tools.values()
        ]

    def _generate_schema_from_handler(
        self,
        handler: ToolHandler
    ) -> Dict[str, Any]:
        """Auto-generate JSON Schema from handler's execute signature."""
        sig = inspect.signature(handler.execute)

        # Extract parameter types from type hints
        parameters = {
            "type": "object",
            "properties": {},
            "required": []
        }

        for param_name, param in sig.parameters.items():
            if param_name == "parameters":
                continue

            # Map Python types to JSON Schema types
            param_type = self._python_type_to_json_schema(param.annotation)
            parameters["properties"][param_name] = param_type

            if param.default == inspect.Parameter.empty:
                parameters["required"].append(param_name)

        return parameters

    def _python_type_to_json_schema(self, python_type) -> Dict[str, str]:
        """Convert Python type hint to JSON Schema type."""
        type_map = {
            str: {"type": "string"},
            int: {"type": "integer"},
            float: {"type": "number"},
            bool: {"type": "boolean"},
            list: {"type": "array"},
            dict: {"type": "object"}
        }
        return type_map.get(python_type, {"type": "string"})
```

### 2. ToolExecutor

**File:** `src/llm/tool_executor.py`

```python
from typing import Any, Dict, List
import logging
from src.llm.tool_registry import ToolRegistry


logger = logging.getLogger(__name__)


class ToolExecutionError(Exception):
    """Raised when tool execution fails."""
    pass


class ToolExecutor:
    """Executes tools requested by LLM."""

    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    async def execute(
        self,
        tool_name: str,
        parameters: Dict[str, Any]
    ) -> Any:
        """
        Execute a single tool.

        Args:
            tool_name: Name of tool to execute
            parameters: Tool parameters from LLM

        Returns:
            Tool execution result

        Raises:
            ToolExecutionError: If tool execution fails
        """
        tool = self.registry.get_tool(tool_name)

        if not tool:
            raise ToolExecutionError(f"Tool '{tool_name}' not found")

        try:
            logger.info(f"Executing tool: {tool_name} with params: {parameters}")
            result = await tool.handler.execute(parameters)
            logger.info(f"Tool {tool_name} completed successfully")
            return result

        except Exception as e:
            logger.error(f"Tool {tool_name} failed: {e}", exc_info=True)
            raise ToolExecutionError(f"Tool {tool_name} execution failed: {str(e)}")

    async def execute_batch(
        self,
        tool_calls: List[Dict[str, Any]]
    ) -> List[Any]:
        """
        Execute multiple tools (potentially in parallel).

        Args:
            tool_calls: List of tool calls from LLM
            Each call: {"name": str, "parameters": dict}

        Returns:
            List of results in same order as tool_calls
        """
        import asyncio

        tasks = [
            self.execute(call["name"], call["parameters"])
            for call in tool_calls
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to error messages
        return [
            {"error": str(r)} if isinstance(r, Exception) else r
            for r in results
        ]
```

### 3. Data Retrieval Tool Handlers

**File:** `src/llm/data_tool_handlers.py`

```python
from typing import Dict, List, Any, Optional
from src.llm.tool_registry import ToolHandler
from src.context.memory import ContextMemory


class GetHypothesisDetailsTool(ToolHandler):
    """Fetch detailed information about a specific hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get hypothesis details.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            include_reviews: bool - Whether to include review summary (default: False)

        Returns:
            Hypothesis details as dict
        """
        hypothesis_id = parameters["hypothesis_id"]
        include_reviews = parameters.get("include_reviews", False)

        hypothesis = await self.context_memory.get_hypothesis(hypothesis_id)

        if not hypothesis:
            return {"error": f"Hypothesis {hypothesis_id} not found"}

        result = {
            "id": hypothesis.id,
            "summary": hypothesis.summary,
            "elo_rating": hypothesis.elo_rating,
            "category": hypothesis.category,
            "confidence_score": hypothesis.confidence_score,
            "iteration": hypothesis.iteration,
            "created_at": hypothesis.created_at.isoformat()
        }

        if include_reviews:
            reviews = await self.context_memory.get_reviews(hypothesis_id)
            result["review_count"] = len(reviews)
            result["avg_rating"] = sum(r.overall_score for r in reviews) / len(reviews) if reviews else 0

        return result


class GetHypothesisReviewsTool(ToolHandler):
    """Fetch all reviews for a specific hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Get reviews for hypothesis.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            limit: int - Max reviews to return (default: 10)

        Returns:
            List of review summaries
        """
        hypothesis_id = parameters["hypothesis_id"]
        limit = parameters.get("limit", 10)

        reviews = await self.context_memory.get_reviews(hypothesis_id)

        return [
            {
                "review_id": r.id,
                "reviewer": r.reviewer_id,
                "overall_score": r.overall_score,
                "feedback": r.feedback[:200],  # Truncate for brevity
                "created_at": r.created_at.isoformat()
            }
            for r in reviews[:limit]
        ]


class GetMatchHistoryTool(ToolHandler):
    """Fetch tournament match history for a hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get match history for hypothesis.

        Parameters:
            hypothesis_id: str - ID of hypothesis

        Returns:
            Match statistics
        """
        hypothesis_id = parameters["hypothesis_id"]

        matches = await self.context_memory.get_matches_for_hypothesis(hypothesis_id)

        wins = sum(1 for m in matches if m.winner_id == hypothesis_id)
        losses = len(matches) - wins

        return {
            "total_matches": len(matches),
            "wins": wins,
            "losses": losses,
            "win_rate": wins / len(matches) if matches else 0,
            "recent_opponents": [
                m.loser_id if m.winner_id == hypothesis_id else m.winner_id
                for m in matches[-5:]
            ]
        }


class GetReviewStatisticsTool(ToolHandler):
    """Fetch aggregated review statistics."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get review statistics.

        Parameters:
            research_id: str - Optional research ID filter

        Returns:
            Aggregated statistics
        """
        research_id = parameters.get("research_id")

        stats = await self.context_memory.get_review_statistics(research_id)

        return {
            "total_reviews": stats["total_reviews"],
            "avg_correctness": stats["avg_correctness"],
            "avg_novelty": stats["avg_novelty"],
            "avg_feasibility": stats["avg_feasibility"],
            "reviews_last_24h": stats["recent_activity"]["last_24h"],
            "top_rated_hypothesis_id": stats.get("top_hypothesis_id")
        }
```

### 4. System Action Tool Handlers

**File:** `src/llm/action_tool_handlers.py`

```python
from typing import Dict, Any
from src.llm.tool_registry import ToolHandler
from src.context.memory import ContextMemory


class UpdateEloRatingTool(ToolHandler):
    """Update Elo rating for a hypothesis."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update Elo rating.

        Parameters:
            hypothesis_id: str - ID of hypothesis
            new_rating: float - New Elo rating

        Returns:
            Confirmation with old/new ratings
        """
        hypothesis_id = parameters["hypothesis_id"]
        new_rating = parameters["new_rating"]

        hypothesis = await self.context_memory.get_hypothesis(hypothesis_id)
        old_rating = hypothesis.elo_rating

        hypothesis.elo_rating = new_rating
        await self.context_memory.update_hypothesis(hypothesis)

        return {
            "hypothesis_id": hypothesis_id,
            "old_rating": old_rating,
            "new_rating": new_rating,
            "change": new_rating - old_rating
        }


class RecordTournamentMatchTool(ToolHandler):
    """Record a tournament match result."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Record match result.

        Parameters:
            winner_id: str - ID of winning hypothesis
            loser_id: str - ID of losing hypothesis
            reasoning: str - Comparison reasoning
            confidence: float - Confidence in result

        Returns:
            Match ID and updated Elo ratings
        """
        from src.core.models import TournamentMatch

        match = TournamentMatch(
            winner_id=parameters["winner_id"],
            loser_id=parameters["loser_id"],
            reasoning=parameters.get("reasoning", ""),
            confidence=parameters.get("confidence", 0.5)
        )

        await self.context_memory.store_match(match)

        return {
            "match_id": match.id,
            "winner_id": match.winner_id,
            "loser_id": match.loser_id
        }
```

## Integration Patterns

### Pattern 1: Tools + BAML for Agent Methods

**Use Case:** Ranking Agent comparing hypotheses

```python
from baml_client import b

async def compare_hypotheses(
    self,
    hypothesis_a_id: str,
    hypothesis_b_id: str
) -> ComparisonResult:
    """
    Compare two hypotheses using tools + BAML.

    1. Tools: Fetch necessary data dynamically (60% token reduction)
    2. BAML: Generate structured reasoning (type-safe output)
    """

    # Tools provide data to BAML function
    # LLM can call tools as needed during BAML execution
    comparison = await b.CompareHypothesesWithTools(
        hypothesis_a_id=hypothesis_a_id,
        hypothesis_b_id=hypothesis_b_id
    )

    # BAML guarantees ComparisonResult structure
    return comparison
```

**BAML Function with Tools:**

```baml
function CompareHypothesesWithTools(
    hypothesis_a_id: string,
    hypothesis_b_id: string
) -> ComparisonResult {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are an expert at comparing scientific hypotheses.

        Available tools:
        - get_hypothesis_details: Fetch hypothesis metadata
        - get_hypothesis_reviews: Fetch review summaries
        - get_match_history: Fetch tournament history

        {{ _.role("user") }}
        Compare these hypotheses:
        - Hypothesis A: {{ hypothesis_a_id }}
        - Hypothesis B: {{ hypothesis_b_id }}

        Use tools to fetch only the data you need.
        Return structured comparison with winner and reasoning.
    "#
}
```

### Pattern 2: Conversational AI with System Actions

**Use Case:** Natural language interface to AI Co-Scientist

See `specs/031-conversational-ai-architecture.md` lines 456-1027 for complete implementation.

```python
# Single BAML function handles everything
response = await b.HandleUserMessageWithTools(
    message="Find treatments for liver fibrosis",
    conversation_history=state["messages"],
    session_state=state
)

# LLM process (internal):
# 1. Calls: start_research("liver fibrosis treatments", "medicine")
# 2. Calls: generate_hypotheses(research_id, 10, "literature_based")
# 3. Returns: Natural language response with results
```

### Pattern 3: Literature Search with Citation Validation

**Use Case:** Generate hypothesis with verified citations

See `specs/029-scientific-literature-search.md` lines 269-694 for complete implementation.

```python
hypothesis = await b.GenerateHypothesisFromLiteratureWithTools(
    research_goal="Find treatments for liver fibrosis",
    domain="medicine",
    constraints=["Must target cellular mechanisms"]
)

# LLM process (internal):
# 1. Calls: search_semantic_scholar("liver fibrosis treatments", limit=20)
# 2. Analyzes results, notices gap in epigenetic approaches
# 3. Calls: search_semantic_scholar("epigenetic liver fibrosis", limit=10)
# 4. Generates hypothesis citing specific papers
# 5. Calls: verify_citation(doi="10.1038/...") for each citation
# 6. Returns: HypothesisWithEvidence (0% hallucinated citations)
```

## Tool Registration

**File:** `src/llm/tool_setup.py`

```python
from src.llm.tool_registry import ToolRegistry
from src.llm.data_tool_handlers import *
from src.llm.action_tool_handlers import *
from src.context.memory import ContextMemory


def setup_tool_registry(context_memory: ContextMemory) -> ToolRegistry:
    """
    Setup and register all system tools.

    Returns:
        Configured ToolRegistry ready for use
    """
    registry = ToolRegistry()

    # Data retrieval tools
    registry.register(
        name="get_hypothesis_details",
        handler=GetHypothesisDetailsTool(context_memory),
        description="Fetch detailed information about a specific hypothesis including Elo rating, category, and summary"
    )

    registry.register(
        name="get_hypothesis_reviews",
        handler=GetHypothesisReviewsTool(context_memory),
        description="Fetch all reviews for a specific hypothesis with ratings and feedback"
    )

    registry.register(
        name="get_match_history",
        handler=GetMatchHistoryTool(context_memory),
        description="Fetch tournament match history for a hypothesis including wins, losses, and opponents"
    )

    registry.register(
        name="get_review_statistics",
        handler=GetReviewStatisticsTool(context_memory),
        description="Fetch aggregated review statistics including average ratings and recent activity"
    )

    # System action tools
    registry.register(
        name="update_elo_rating",
        handler=UpdateEloRatingTool(context_memory),
        description="Update the Elo rating for a hypothesis after a tournament match"
    )

    registry.register(
        name="record_tournament_match",
        handler=RecordTournamentMatchTool(context_memory),
        description="Record a tournament match result with winner, loser, and reasoning"
    )

    return registry
```

## Performance Impact

### Token Usage Reduction

| Agent | BAML Only | Tools + BAML | Savings |
|-------|-----------|--------------|---------|
| Ranking Agent | 8000 tokens | 3000 tokens | 62% |
| Evolution Agent | 6000 tokens | 2000 tokens | 67% |
| Meta-Review Agent | 10000 tokens | 2500 tokens | 75% |
| Literature Search | 40000 tokens | 4000 tokens | 90% |

### Why Tool Calling Reduces Tokens

**Without Tools (BAML Only):**
- Must pass ALL data upfront in prompt
- Cannot refine or filter based on intermediate results
- LLM receives irrelevant data it won't use

**With Tools:**
- LLM fetches only what it needs
- Iterative refinement (search → analyze → refine → search again)
- Fresh data from memory (no stale context)

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_tool_registry.py`

```python
import pytest
from src.llm.tool_registry import ToolRegistry, ToolHandler


class MockTool(ToolHandler):
    async def execute(self, parameters):
        return {"result": "success"}


def test_register_tool():
    """Test tool registration."""
    registry = ToolRegistry()

    registry.register(
        name="mock_tool",
        handler=MockTool(),
        description="A mock tool for testing"
    )

    assert "mock_tool" in registry.list_tools()
    tool = registry.get_tool("mock_tool")
    assert tool.name == "mock_tool"


def test_get_tools_for_llm():
    """Test OpenAI function format generation."""
    registry = ToolRegistry()

    registry.register(
        name="test_tool",
        handler=MockTool(),
        description="Test tool",
        parameters={
            "type": "object",
            "properties": {
                "param1": {"type": "string"}
            }
        }
    )

    tools = registry.get_tools_for_llm()

    assert len(tools) == 1
    assert tools[0]["type"] == "function"
    assert tools[0]["function"]["name"] == "test_tool"
```

### Integration Tests

**File:** `tests/integration/test_tool_execution.py`

```python
import pytest
from src.llm.tool_registry import ToolRegistry
from src.llm.tool_executor import ToolExecutor
from src.llm.data_tool_handlers import GetHypothesisDetailsTool


@pytest.mark.asyncio
async def test_tool_execution(mock_context_memory):
    """Test end-to-end tool execution."""
    registry = ToolRegistry()

    registry.register(
        name="get_hypothesis_details",
        handler=GetHypothesisDetailsTool(mock_context_memory),
        description="Get hypothesis details"
    )

    executor = ToolExecutor(registry)

    result = await executor.execute(
        tool_name="get_hypothesis_details",
        parameters={"hypothesis_id": "hyp_test123"}
    )

    assert "id" in result
    assert result["id"] == "hyp_test123"
```

## Domain-Specific Tool Implementations

### Literature Search Tools

See `specs/029-scientific-literature-search.md` for:
- SearchSemanticScholarTool (lines 468-508)
- VerifyCitationTool (lines 510-533)
- GetPaperDetailsTool
- DownloadPDFTool (paper-qa)

### Conversational AI Tools

See `specs/031-conversational-ai-architecture.md` for:
- StartResearchTool (lines 812-837)
- GenerateHypothesesTool (lines 839-868)
- GetTopHypothesesTool (lines 870-906)
- ReviewHypothesisTool
- RankHypothesesTool
- EvolveHypothesisTool
- GetResearchStatusTool

## Implementation Phases

### Phase 7.6: Core Infrastructure (This Spec)

Tasks:
1. Implement ToolRegistry with auto-schema generation
2. Implement ToolExecutor with error handling
3. Create data retrieval tool handlers
4. Create system action tool handlers
5. Implement tool_setup.py for registration
6. Write unit tests for registry and executor
7. Write integration tests for tool execution
8. Update agent base class to accept ToolRegistry

### Phase 19: Literature Search Tools

See `specs/029-scientific-literature-search.md`

### Phase 21: Conversational AI Tools

See `specs/031-conversational-ai-architecture.md`

## Success Criteria

1. **Tool Registration**: All core tools registered and available
2. **Schema Generation**: Auto-generated schemas match manual definitions
3. **Execution**: Tools execute correctly with proper error handling
4. **Token Reduction**: 40-60% reduction in Ranking/Evolution agents
5. **Coverage**: >80% test coverage for tool infrastructure
6. **Integration**: Agents can use tools without BAML fallback

## References

- **BAML vs Tool Calling**: `docs/baml-vs-tool-calling.md`
- **Literature Search Tools**: `specs/029-scientific-literature-search.md` (lines 269-694)
- **Conversational AI Tools**: `specs/031-conversational-ai-architecture.md` (lines 456-1027)
- **Argo Gateway**: `specs/024-argo-gateway-integration.md`
- **LLM Abstraction**: `specs/023-llm-abstraction.md`
