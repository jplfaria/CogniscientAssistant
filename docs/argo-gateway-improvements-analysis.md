# Argo Gateway Improvements Analysis
**Date:** October 22, 2025
**Analyst:** Claude (Sonnet 4.5)
**Purpose:** Compare current AI Co-Scientist implementation against latest Argo Gateway features

## Executive Summary

The Argo Gateway has introduced significant new capabilities that we are **not currently utilizing**:

1. **Tool/Function Calling** (NEW) - Complete support for OpenAI, Google, and Anthropic tool calling
2. **New Models** (NEW) - Claude Haiku 4.5, GPT-5 series, and improved model offerings
3. **Streaming Endpoint** - Separate `/streamchat/` endpoint for streaming responses
4. **Responses API** (v2.7.0+) - New `/v1/responses` endpoint via argo-proxy

**Impact:** We could significantly enhance agent capabilities by adding tool calling support, especially for agents that need to interact with external systems or perform multi-step reasoning.

---

## 1. Tool/Function Calling (MAJOR NEW FEATURE)

### What Argo Now Offers

**Status:** Available in DEV endpoint and through argo-proxy
**Support:** OpenAI, Google (Gemini), and Anthropic (Claude) models
**Endpoints:** `/chat` endpoint (fully functional), `/streaming` endpoint (OpenAI only for now)

#### Tool Calling Schemas

Each vendor requires different schema formats (Argo handles conversion):

**OpenAI Format:**
```python
"tools": [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two numbers together.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "First number"},
                    "b": {"type": "number", "description": "Second number"}
                },
                "required": ["a", "b"]
            }
        }
    }
],
"tool_choice": "auto"
```

**Gemini Format:**
```python
"tools": [
    {
        "name": "add",
        "description": "Add two numbers together.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "a": {"type": "number", "description": "The first number"},
                "b": {"type": "number", "description": "The second number"}
            }
        },
        "required": ["a", "b"]
    }
]
```

**Claude (Anthropic) Format:**
```python
"tools": [
    {
        "name": "get_stock_price",
        "description": "Retrieves the current stock price...",
        "input_schema": {
            "type": "object",
            "properties": {
                "ticker": {
                    "type": "string",
                    "description": "The stock ticker symbol, e.g. AAPL"
                }
            },
            "required": ["ticker"]
        }
    }
],
"tool_choice": {"type": "auto"}
```

#### Response Format

All responses follow consistent format with `tool_calls` field:

```json
{
  "response": {
    "content": "Optional text response",
    "tool_calls": [
      {
        "id": "call_xyz123",
        "function": {
          "arguments": "{\"a\":8,\"b\":5}",
          "name": "add"
        },
        "type": "function"
      }
    ]
  }
}
```

### What We Currently Have

**Current Implementation:** ✅ Basic infrastructure exists but NOT USED

From `argo_provider.py:531`:
```python
def get_capabilities(self) -> Dict[str, Any]:
    return {
        "provider": "argo",
        "supports_streaming": False,
        "supports_multimodal": True,
        "supports_function_calling": True,  # ✅ Declared but not implemented
        "models": self.available_models,
        ...
    }
```

**Gap:** We claim support but have NO implementation:
- No tool schema definitions
- No tool call handling in BAML
- No agent methods that leverage tool calling
- No examples or tests for tool calling

### Recommended Improvements

#### Priority 1: Add Tool Calling to Critical Agents

**Generation Agent** - Could use tools to:
- `search_literature(query: str, filters: dict)` - Search Semantic Scholar
- `get_paper_details(paper_id: str)` - Fetch paper metadata
- `validate_hypothesis(hypothesis: str, criteria: dict)` - Validate against safety rules

**Evolution Agent** - Could use tools to:
- `compare_hypotheses(hyp1_id: str, hyp2_id: str)` - Get similarity scores
- `get_cluster_members(cluster_id: str)` - Get related hypotheses
- `calculate_novelty_score(hypothesis: str)` - Compute novelty metric

**Meta-Review Agent** - Could use tools to:
- `aggregate_reviews(hypothesis_id: str)` - Collect all reviews
- `extract_patterns(review_ids: list)` - Find common themes
- `generate_summary_stats(data: dict)` - Compute statistics

#### Priority 2: Create BAML Tool Definitions

Create new file: `baml_src/tools.baml`

```baml
// Tool definitions for Argo Gateway function calling

// Literature search tools
function SearchLiterature(query: string, filters: dict) -> PaperList {
  client ProductionClient

  // Define as a tool that LLM can call
  tool {
    name "search_literature"
    description "Search scientific literature using Semantic Scholar"
    parameters {
      query: {
        type: "string"
        description: "Search query for literature"
      }
      filters: {
        type: "object"
        description: "Optional filters (year, field, etc.)"
      }
    }
  }
}

// Hypothesis validation tools
function ValidateHypothesis(hypothesis: string, criteria: dict) -> ValidationResult {
  client ProductionClient

  tool {
    name "validate_hypothesis"
    description: "Validate hypothesis against safety and quality criteria"
    parameters {
      hypothesis: {
        type: "string"
        description: "The hypothesis to validate"
      }
      criteria: {
        type: "object"
        description: "Validation criteria (safety, novelty, etc.)"
      }
    }
  }
}
```

#### Priority 3: Update ArgoProvider to Handle Tool Calls

**Add to** `src/llm/argo_provider.py`:

```python
class ArgoLLMProvider(LLMProvider):
    # ... existing code ...

    async def generate_with_tools(
        self,
        request: LLMRequest,
        tools: List[Dict[str, Any]],
        tool_choice: str = "auto"
    ) -> LLMResponse:
        """Generate response with tool calling support.

        Args:
            request: LLM request
            tools: List of tool definitions in vendor-specific format
            tool_choice: Tool selection mode ("auto", "required", specific tool)

        Returns:
            LLMResponse with tool_calls if tools were invoked
        """
        model = request.content.get("parameters", {}).get("model", "gpt4o")

        # Prepare request with tools
        payload = {
            "model": model,
            "messages": request.content.get("messages", []),
            "tools": tools,
            "tool_choice": tool_choice,
            "temperature": request.content.get("temperature", 0.7),
            "max_tokens": request.content.get("max_tokens", 2000)
        }

        try:
            response = await self._client.post(
                "/chat/completions",
                json=payload
            )
            response.raise_for_status()

            result = response.json()

            return LLMResponse(
                request_id=request.request_id,
                status="success",
                response={
                    "content": result["choices"][0]["message"].get("content"),
                    "tool_calls": result["choices"][0]["message"].get("tool_calls")
                },
                error=None
            )
        except Exception as e:
            return LLMResponse(
                request_id=request.request_id,
                status="error",
                response=None,
                error=LLMError(
                    code="TOOL_CALL_ERROR",
                    message=str(e),
                    recoverable=True
                )
            )
```

#### Priority 4: Add Tool Execution Layer

Create new file: `src/tools/tool_executor.py`

```python
"""Tool execution layer for LLM tool calls."""

from typing import Any, Dict, List, Callable
import asyncio


class ToolRegistry:
    """Registry of executable tools."""

    def __init__(self):
        self._tools: Dict[str, Callable] = {}

    def register(self, name: str, func: Callable):
        """Register a tool function."""
        self._tools[name] = func

    async def execute(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """Execute a registered tool.

        Args:
            tool_name: Name of tool to execute
            arguments: Tool arguments

        Returns:
            Tool execution result
        """
        if tool_name not in self._tools:
            raise ValueError(f"Tool not registered: {tool_name}")

        func = self._tools[tool_name]

        # Execute tool (async or sync)
        if asyncio.iscoroutinefunction(func):
            return await func(**arguments)
        else:
            return func(**arguments)


class ToolExecutor:
    """Handles multi-step tool calling workflows."""

    def __init__(self, registry: ToolRegistry, llm_provider: Any):
        self.registry = registry
        self.llm_provider = llm_provider
        self.max_iterations = 10  # Prevent infinite loops

    async def execute_workflow(
        self,
        initial_request: str,
        available_tools: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Execute a multi-step tool calling workflow.

        Args:
            initial_request: User's initial request
            available_tools: Tools available for LLM to call

        Returns:
            Final workflow result
        """
        messages = [
            {"role": "system", "content": "You are a helpful assistant with access to tools."},
            {"role": "user", "content": initial_request}
        ]

        iteration = 0

        while iteration < self.max_iterations:
            # Call LLM with tools
            response = await self.llm_provider.generate_with_tools(
                request={"messages": messages},
                tools=available_tools,
                tool_choice="auto"
            )

            # Check if LLM wants to call tools
            tool_calls = response.response.get("tool_calls")

            if not tool_calls:
                # No more tool calls, return final response
                return {
                    "final_response": response.response.get("content"),
                    "iterations": iteration,
                    "tool_calls_made": []
                }

            # Execute each tool call
            for tool_call in tool_calls:
                tool_name = tool_call["function"]["name"]
                arguments = json.loads(tool_call["function"]["arguments"])

                # Execute tool
                tool_result = await self.registry.execute(tool_name, arguments)

                # Add tool result to conversation
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "name": tool_name,
                    "content": json.dumps(tool_result)
                })

            iteration += 1

        raise RuntimeError(f"Max iterations ({self.max_iterations}) exceeded")
```

---

## 2. New Models Available

### What Argo Now Offers

**Recent Additions (October 2025):**

1. **Claude Haiku 4.5** - Fast, cheap, effective
   - Model ID: `claudehaiku45`
   - 200K input / 64K output tokens
   - **Important:** Does NOT accept both `temperature` AND `top_p` (only one or neither)
   - Cost: Significantly cheaper than Opus/Sonnet

2. **GPT-5 Series** (dev only)
   - `gpt5`, `gpt5mini`, `gpt5nano`
   - 272K input / 128K output tokens
   - Training data: Up to October 24, 2024
   - Accepts `temperature`, `top_p`, `max_completion_tokens`

3. **GPT-4.1 Series** (dev only)
   - `gpt41`, `gpt41mini`, `gpt41nano`
   - **1M input tokens** / 16K output
   - Accepts standard parameters

4. **Updated Claude Models:**
   - `claudeopus41` - Opus 4.1 (newest)
   - `claudesonnet45` - Sonnet 4.5 (newest)
   - All require max_tokens to be set

### What We Currently Have

From `clients-argo.baml`:
```baml
client<llm> ArgoClaude {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudeopus4"  // ❌ Old model, should be claudeopus41
    api_key ""
  }
}

client<llm> ArgoGemini {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gemini25pro"  // ✅ Correct
    api_key ""
  }
}
```

From `argo_provider.py:324`:
```python
self.available_models = [
    "gpt4o", "gpt35", "gpt35large", "gpt4turbo",
    "claudeopus4", "claudesonnet4", "claudesonnet37",  # ❌ Missing new models
    "gemini25pro", "gemini25flash"
]
```

### Recommended Improvements

#### Update BAML Clients

**File:** `baml_src/clients-argo.baml`

```baml
// Add new model-specific clients

// Claude Haiku 4.5 - Fast and cheap
client<llm> ArgoClaudeHaiku {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudehaiku45"
    api_key ""
    // Note: Only set temperature OR top_p, not both
  }
}

// Claude Opus 4.1 - Latest reasoning model
client<llm> ArgoClaudeOpus {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudeopus41"  // Updated from claudeopus4
    api_key ""
  }
}

// Claude Sonnet 4.5 - Latest balanced model
client<llm> ArgoClaudeSonnet {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudesonnet45"  // Updated from claudesonnet4
    api_key ""
  }
}

// GPT-5 (when available in prod)
client<llm> ArgoGPT5 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt5"
    api_key ""
  }
}

// GPT-4.1 (when available in prod)
client<llm> ArgoGPT41 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt41"
    api_key ""
  }
}
```

#### Update Available Models List

**File:** `src/llm/argo_provider.py`

```python
# Update line 324
self.available_models = [
    # OpenAI models
    "gpt4o", "gpt35", "gpt35large", "gpt4turbo",
    # Claude models (updated)
    "claudeopus41", "claudesonnet45", "claudehaiku45",  # NEW
    "claudeopus4", "claudesonnet4", "claudesonnet37",   # Keep for backward compat
    # Gemini models
    "gemini25pro", "gemini25flash",
    # GPT-5 series (when available)
    "gpt5", "gpt5mini", "gpt5nano",
    # GPT-4.1 series (when available)
    "gpt41", "gpt41mini", "gpt41nano"
]
```

#### Update Model Selector Costs

**File:** `src/llm/argo_provider.py` (line 114)

```python
self.model_costs = {
    # Existing models
    "gpto3": (15.0, 60.0),
    "gpt4o": (5.0, 15.0),
    "gpt35": (0.5, 1.5),

    # Updated Claude models
    "claudeopus41": (15.0, 75.0),  # NEW - Opus 4.1
    "claudesonnet45": (3.0, 15.0),  # NEW - Sonnet 4.5
    "claudehaiku45": (0.8, 4.0),    # NEW - Haiku 4.5 (estimate)
    "claudeopus4": (15.0, 75.0),    # Keep for backward compat
    "claudesonnet4": (3.0, 15.0),

    # Gemini models
    "gemini25pro": (3.5, 10.5),
    "gemini25flash": (0.075, 0.3),

    # GPT-5 series (estimates)
    "gpt5": (10.0, 30.0),      # NEW
    "gpt5mini": (5.0, 15.0),   # NEW
    "gpt5nano": (2.5, 7.5),    # NEW

    # GPT-4.1 series (estimates)
    "gpt41": (8.0, 24.0),      # NEW
    "gpt41mini": (4.0, 12.0),  # NEW
    "gpt41nano": (2.0, 6.0),   # NEW
}
```

#### Update Task Preferences for New Models

```python
self.task_preferences = {
    "generation": ["claudeopus41", "claudesonnet45", "gpt5", "gpt4o"],  # Updated
    "reasoning": ["gpto3", "gpt5", "claudeopus41", "gpt41", "gemini25pro"],  # Updated
    "simple_query": ["claudehaiku45", "gpt35", "gemini25flash"],  # Updated - use cheap Haiku
    "analysis": ["gpt5", "gpt41", "gemini25pro", "claudesonnet45"],  # Updated
    "summarization": ["claudehaiku45", "claudesonnet45", "gpt35"],  # Updated
}
```

---

## 3. Streaming Support

### What Argo Now Offers

**Endpoint:** `https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/`
**Status:** Working for all OpenAI, Google, and Anthropic models
**Library:** Requires `httpx` (not `requests`)

**Example from documentation:**
```python
import httpx

async def stream_chat():
    async with httpx.AsyncClient() as client:
        async with client.stream(
            'POST',
            'https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/',
            json={
                "user": "username",
                "model": "gpt4o",
                "messages": [{"role": "user", "content": "Tell me a story"}],
                "temperature": 0.7
            }
        ) as response:
            async for chunk in response.aiter_text():
                print(chunk, end='')
```

### What We Currently Have

From `argo_provider.py:529`:
```python
def get_capabilities(self) -> Dict[str, Any]:
    return {
        "provider": "argo",
        "supports_streaming": False,  # ❌ Set to False
        ...
    }
```

**Gap:** We claim NO streaming support, but Argo has it available.

### Recommended Improvements

#### Add Streaming Support to ArgoProvider

**Update** `src/llm/argo_provider.py`:

```python
class ArgoLLMProvider(LLMProvider):
    def __init__(self, ...):
        # ... existing init ...

        # Add streaming URL
        self.stream_url = os.getenv(
            "ARGO_STREAM_URL",
            "https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/"
        )

    async def generate_stream(
        self,
        request: LLMRequest,
        callback: Callable[[str], None]
    ) -> LLMResponse:
        """Generate response with streaming support.

        Args:
            request: LLM request
            callback: Function called with each text chunk

        Returns:
            Complete LLMResponse after streaming finishes
        """
        model = request.content.get("parameters", {}).get("model", "gpt4o")

        payload = {
            "user": self.auth_user,
            "model": model,
            "messages": request.content.get("messages", []),
            "temperature": request.content.get("temperature", 0.7),
            "max_tokens": request.content.get("max_tokens", 2000)
        }

        full_response = []

        try:
            async with self._client.stream(
                'POST',
                self.stream_url,
                json=payload,
                timeout=self.timeout
            ) as response:
                response.raise_for_status()

                async for chunk in response.aiter_text():
                    if chunk:
                        full_response.append(chunk)
                        callback(chunk)  # Call user callback

            return LLMResponse(
                request_id=request.request_id,
                status="success",
                response={
                    "content": "".join(full_response),
                    "streamed": True
                },
                error=None
            )
        except Exception as e:
            return LLMResponse(
                request_id=request.request_id,
                status="error",
                response=None,
                error=LLMError(
                    code="STREAM_ERROR",
                    message=str(e),
                    recoverable=True
                )
            )

    def get_capabilities(self) -> Dict[str, Any]:
        return {
            "provider": "argo",
            "supports_streaming": True,  # ✅ Update to True
            ...
        }
```

#### Use Streaming for Long-Running Agents

**Example:** Meta-Review Agent could stream its synthesis:

```python
# In src/agents/meta_review_agent.py

async def synthesize_findings_stream(
    self,
    hypotheses: List[Hypothesis],
    callback: Callable[[str], None]
) -> MetaReview:
    """Synthesize findings with streaming progress updates."""

    request = LLMRequest(
        request_id=str(uuid.uuid4()),
        content={
            "messages": [
                {"role": "system", "content": "You are synthesizing research findings..."},
                {"role": "user", "content": f"Synthesize these hypotheses: {hypotheses}"}
            ],
            "parameters": {"model": "claudesonnet45"}
        }
    )

    # Stream the synthesis
    response = await self.llm_provider.generate_stream(
        request,
        callback=lambda chunk: callback(f"[Synthesis] {chunk}")
    )

    return MetaReview(content=response.response["content"])
```

---

## 4. Argo Proxy Version (v2.7.0+)

### What's New in Argo Proxy

**From README_argo-openai-proxy.md:**

1. **Responses API** (`/v1/responses`) - Available from v2.7.0
   - OpenAI's new Responses API endpoint
   - Example provided in reference files

2. **Version Endpoint** (`/version`) - Available from v2.7.0.post1
   - Returns proxy version
   - Notifies if new version available

3. **Health Endpoint** (`/health`) - Existing
   - Returns 200 OK if server running

### What We Currently Have

**Current Version:** Unclear from codebase (need to check installed version)

**Backup Available:** We have backups of v2.7.6 in:
- `/Users/jplfaria/repos/CogniscientAssistant/backups/argo-proxy-pre-2.7.7/`

### Recommended Improvements

#### Check and Upgrade Argo Proxy

```bash
# Check current version
argo-proxy --version

# Check if upgrade available
pip install argo-proxy --upgrade

# Or use specific version
pip install argo-proxy==2.7.7  # or latest
```

#### Add Version Monitoring

**Create:** `src/llm/argo_proxy_monitor.py`

```python
"""Monitor Argo proxy version and status."""

import httpx
from packaging import version


class ArgoProxyMonitor:
    """Monitors Argo proxy status and version."""

    def __init__(self, proxy_url: str):
        self.proxy_url = proxy_url
        self._client = httpx.AsyncClient(base_url=proxy_url)

    async def check_version(self) -> dict:
        """Check proxy version and if update available.

        Returns:
            Dict with version info
        """
        try:
            response = await self._client.get("/version")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {
                "error": str(e),
                "version": "unknown"
            }

    async def check_health(self) -> bool:
        """Check if proxy is healthy.

        Returns:
            True if healthy, False otherwise
        """
        try:
            response = await self._client.get("/health")
            return response.status_code == 200
        except Exception:
            return False
```

---

## 5. Parameter Handling Updates

### Important Parameter Rules

**From documentation:**

1. **Temperature and Top_P:**
   - Can only specify ONE, not both
   - Claude Haiku 4.5 and Sonnet 4.5: If both passed, top_p is ignored
   - Argo API does not pass either unless you set one or the other

2. **Max Tokens vs Max Completion Tokens:**
   - o1/o3 series: Use `max_completion_tokens` (not `max_tokens`)
   - GPT-4.1 series: Accept both
   - GPT-5 series: Use `max_completion_tokens` (not `max_tokens`)
   - Claude models: Require `max_tokens` to be set

3. **System Prompts:**
   - o1-series: Does NOT accept system role in messages
   - All other models: Accept system role

### Recommended Improvements

#### Add Parameter Validation

**Create:** `src/llm/argo_parameter_validator.py`

```python
"""Validates Argo Gateway request parameters."""

from typing import Dict, Any, List


class ArgoParameterValidator:
    """Validates parameters for Argo Gateway requests."""

    # Models that don't accept certain parameters
    NO_TEMPERATURE_MODELS = {"gpto1", "gpto3", "gpto1mini", "gpto3mini"}
    NO_SYSTEM_ROLE_MODELS = {"gpto1", "gpto1mini"}
    REQUIRE_MAX_COMPLETION_TOKENS = {"gpto1", "gpto3", "gpto1mini", "gpto3mini", "gpt5", "gpt5mini", "gpt5nano"}
    TEMPERATURE_OR_TOPP_ONLY = {"claudehaiku45", "claudesonnet45"}

    @classmethod
    def validate_parameters(
        cls,
        model: str,
        parameters: Dict[str, Any]
    ) -> tuple[bool, List[str]]:
        """Validate parameters for a model.

        Args:
            model: Model name
            parameters: Request parameters

        Returns:
            (is_valid, list_of_errors)
        """
        errors = []

        # Check temperature/top_p for o-series models
        if model in cls.NO_TEMPERATURE_MODELS:
            if "temperature" in parameters:
                errors.append(f"{model} does not accept 'temperature' parameter")
            if "top_p" in parameters:
                errors.append(f"{model} does not accept 'top_p' parameter")

        # Check for both temperature AND top_p (not allowed)
        if model in cls.TEMPERATURE_OR_TOPP_ONLY:
            if "temperature" in parameters and "top_p" in parameters:
                errors.append(f"{model} only accepts temperature OR top_p, not both")

        # Check max_tokens vs max_completion_tokens
        if model in cls.REQUIRE_MAX_COMPLETION_TOKENS:
            if "max_tokens" in parameters and "max_completion_tokens" not in parameters:
                errors.append(f"{model} requires 'max_completion_tokens' instead of 'max_tokens'")

        return (len(errors) == 0, errors)

    @classmethod
    def fix_parameters(
        cls,
        model: str,
        parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Automatically fix parameters for a model.

        Args:
            model: Model name
            parameters: Request parameters

        Returns:
            Fixed parameters
        """
        fixed = parameters.copy()

        # Remove disallowed parameters
        if model in cls.NO_TEMPERATURE_MODELS:
            fixed.pop("temperature", None)
            fixed.pop("top_p", None)

        # Fix temperature/top_p conflict (prefer temperature)
        if model in cls.TEMPERATURE_OR_TOPP_ONLY:
            if "temperature" in fixed and "top_p" in fixed:
                fixed.pop("top_p")

        # Convert max_tokens to max_completion_tokens
        if model in cls.REQUIRE_MAX_COMPLETION_TOKENS:
            if "max_tokens" in fixed:
                fixed["max_completion_tokens"] = fixed.pop("max_tokens")

        return fixed
```

---

## 6. Implementation Priority Recommendations

### Phase 1: Quick Wins (1-2 days)

1. **Update model lists** in BAML and ArgoProvider
   - Add Claude Haiku 4.5, Sonnet 4.5, Opus 4.1
   - Add GPT-5 and GPT-4.1 series (for future)
   - Update model costs and task preferences

2. **Add parameter validation**
   - Implement `ArgoParameterValidator`
   - Integrate into ArgoProvider

3. **Verify argo-proxy version**
   - Check installed version
   - Upgrade to latest (≥2.7.7)

### Phase 2: Major Features (1 week)

4. **Add streaming support**
   - Implement `generate_stream()` method
   - Update capabilities flag
   - Add streaming tests

5. **Add tool calling infrastructure**
   - Create `baml_src/tools.baml`
   - Implement `generate_with_tools()` method
   - Create `ToolRegistry` and `ToolExecutor`

### Phase 3: Agent Integration (2 weeks)

6. **Integrate tools into agents**
   - Generation Agent: Literature search tools
   - Evolution Agent: Similarity/clustering tools
   - Meta-Review Agent: Aggregation tools

7. **Add streaming to long-running agents**
   - Meta-Review synthesis
   - Generation from literature
   - Evolution strategies

### Phase 4: Testing & Documentation (1 week)

8. **Comprehensive testing**
   - Tool calling tests (all vendors)
   - Streaming tests
   - Parameter validation tests
   - Real LLM tests with new models

9. **Update documentation**
   - Tool calling guide
   - Streaming examples
   - Model selection guide
   - Parameter reference

---

## 7. Files Requiring Updates

### High Priority

1. **baml_src/clients-argo.baml**
   - Add new model clients
   - Update existing model versions

2. **src/llm/argo_provider.py**
   - Update `available_models` list
   - Update `model_costs` dictionary
   - Update `task_preferences`
   - Add `generate_with_tools()` method
   - Add `generate_stream()` method
   - Set `supports_streaming: True`

3. **docs/argo-gateway-complete-guide.md**
   - Add tool calling section
   - Add streaming section
   - Update model list
   - Add parameter rules

### Medium Priority

4. **baml_src/tools.baml** (NEW FILE)
   - Define tool schemas for agents

5. **src/tools/tool_executor.py** (NEW FILE)
   - Implement tool execution layer

6. **src/llm/argo_parameter_validator.py** (NEW FILE)
   - Parameter validation logic

7. **tests/integration/test_argo_tool_calling.py** (NEW FILE)
   - Tool calling integration tests

8. **tests/integration/test_argo_streaming.py** (NEW FILE)
   - Streaming integration tests

### Low Priority

9. **specs/024-argo-gateway-integration.md**
   - Update with new capabilities
   - Add tool calling specification
   - Add streaming specification

10. **IMPLEMENTATION_PLAN.md**
    - Add tasks for new features (if needed)

---

## 8. Cost-Benefit Analysis

### Benefits of Implementing Tool Calling

**Research Quality:**
- ✅ More accurate hypotheses (grounded in literature)
- ✅ Better validation (automated safety checks)
- ✅ Reduced hallucination (facts from tools, not generation)

**Development Velocity:**
- ✅ Faster agent development (reusable tools)
- ✅ Better testability (tools can be unit tested)
- ✅ Easier debugging (tool calls are explicit)

**Cost Efficiency:**
- ✅ Fewer LLM calls (tools handle lookups)
- ✅ Smaller prompts (don't need to include data)
- ✅ Use cheaper models (Haiku for tool calling, Opus for reasoning)

### Costs of Implementation

**Development Time:**
- Phase 1: 1-2 days
- Phase 2: 1 week
- Phase 3: 2 weeks
- Phase 4: 1 week
- **Total:** ~4 weeks

**Testing Complexity:**
- Need to mock tool execution
- Need to test all vendor formats (OpenAI, Gemini, Claude)
- Real LLM tests will be longer (multi-step workflows)

**Maintenance:**
- Keep tool schemas in sync with BAML
- Update when Argo changes tool calling format
- Monitor tool execution costs

### Recommended Decision

**Implement Tool Calling:** YES - High value, moderate effort

**Priority Order:**
1. Literature search tools (Phase 19 integration)
2. Hypothesis validation tools (Safety Framework)
3. Clustering/similarity tools (Evolution/Proximity agents)

**Don't Implement Yet:**
- Complex multi-agent tool orchestration
- External API integrations (wait for actual need)
- Tool learning/discovery (future research)

---

## 9. Summary of Changes Needed

### Immediate (Can do now)

| File | Change | Effort |
|------|--------|--------|
| `baml_src/clients-argo.baml` | Add Haiku 4.5, update Opus/Sonnet versions | 15 min |
| `src/llm/argo_provider.py` | Update `available_models` list | 10 min |
| `src/llm/argo_provider.py` | Update `model_costs` dictionary | 15 min |
| `src/llm/argo_provider.py` | Update `task_preferences` | 10 min |
| `argo-proxy` | Verify version ≥2.7.7 | 5 min |

**Total:** ~1 hour

### Short-term (Next sprint)

| Feature | Files to Create/Update | Effort |
|---------|------------------------|--------|
| Parameter Validation | Create `argo_parameter_validator.py` | 2 hours |
| Streaming Support | Update `argo_provider.py` | 4 hours |
| Version Monitoring | Create `argo_proxy_monitor.py` | 2 hours |

**Total:** ~1 day

### Medium-term (Phase 19 or later)

| Feature | Files to Create/Update | Effort |
|---------|------------------------|--------|
| Tool Calling | `tools.baml`, `argo_provider.py`, `tool_executor.py` | 1 week |
| Agent Integration | Update all agent files | 1-2 weeks |
| Comprehensive Tests | Create test files for tools/streaming | 1 week |

**Total:** ~3-4 weeks

---

## 10. Conclusion

Argo Gateway has significantly expanded its capabilities, particularly with **tool/function calling** support across all major LLM vendors. We are currently not leveraging these new features, which represents a missed opportunity to:

1. Ground agent outputs in real data (literature search)
2. Reduce hallucination (facts from tools, not LLM generation)
3. Improve cost efficiency (smaller models with tool access)
4. Enable multi-step reasoning (tool orchestration)

**Recommended Next Steps:**

1. **Immediate:** Update model lists and costs (1 hour)
2. **Next Sprint:** Add parameter validation and streaming (1 day)
3. **Phase 19:** Integrate tool calling with literature search (1 week)
4. **Future:** Expand tools to all agents (2-3 weeks)

The most impactful improvement is **tool calling** - it aligns perfectly with Phase 19 (Literature Search Integration) and would make that implementation significantly more powerful.
