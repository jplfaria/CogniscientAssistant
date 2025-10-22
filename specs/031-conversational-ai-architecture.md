# Specification 031: Conversational AI Architecture

**Status:** Draft
**Version:** 1.0
**Last Updated:** 2025-10-21
**Dependencies:** 017-natural-language-interface.md, 017d-chat-interface-implementation.md

## Overview

This specification defines the conversational AI architecture that enables natural language interaction with AI Co-Scientist. The system uses LangGraph for conversation state management, Redis for session persistence, semantic intent routing for command classification, and multi-turn clarification for ambiguous requests.

## Motivation

**Current Limitation:** Users must know specific CLI commands:
```bash
aicoscientist research start "goal" --domain biology
aicoscientist hypothesis generate --count 10 --method literature_based
aicoscientist hypothesis review hyp_abc123
```

This creates barriers for scientists unfamiliar with command syntax.

**Solution:** Natural conversation:
```
User: Find treatments for liver fibrosis
AI: I've started research on liver fibrosis treatments! Would you like me to:
    1. Generate hypotheses immediately
    2. Search literature first
    3. Configure search parameters

User: Search literature first
AI: Searching scientific literature... Found 47 relevant papers.
    Generating hypotheses based on recent findings...

User: What's the top hypothesis?
AI: The highest-ranked hypothesis (Elo: 1432) is:
    "Target KDM4A histone demethylase to reverse fibrosis..."

User: Tell me more about KDM4A
AI: KDM4A is a JmjC-domain histone demethylase that...
```

**Key Requirements:**
1. **Context Awareness**: Remember previous exchanges
2. **Intent Classification**: Understand what user wants
3. **Ambiguity Handling**: Ask clarifying questions
4. **Session Persistence**: Resume conversations across sessions
5. **Multi-Turn Workflows**: Handle complex multi-step interactions

## Architecture

### Conversation Flow

```
┌──────────────────────────────────────────────────────┐
│              User Message Input                       │
└────────────────────┬─────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Load Session Context │
         │  (LangGraph + Redis)  │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Intent Classification│
         │  (Semantic Routing)   │
         └───────────┬───────────┘
                     │
                     ├──> start_research
                     ├──> generate_hypotheses
                     ├──> review_hypothesis
                     ├──> rank_hypotheses
                     ├──> get_status
                     ├──> ask_question
                     └──> clarify (ambiguous)
                     │
                     ▼
         ┌───────────────────────┐
         │  Execute Intent       │
         │  (Delegate to Agent)  │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Generate Response    │
         │  (Natural Language)   │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  Update Session State │
         │  (Save to Redis)      │
         └───────────────────────┘
```

### Technology Stack

**ContextMemory (File-Based):**
- **ContextMemory**: Existing file-based storage (`.aicoscientist/context/kv_store/`)
- **Session persistence**: Store conversation state per user
- **Simple deployment**: No external dependencies
- **Future migration**: Redis available if multi-server deployment needed

**Redis Migration Path (Future):**
- Add Redis when: Multi-server deployment, session expiration (TTL), or high-frequency access
- Migration: Replace `ContextMemory.store()` with `redis.set()` calls
- Minimal code changes: Session interface remains the same

**Intent Classification:**
- **Semantic Similarity**: Embedding-based routing
- **LangChain EmbeddingRouterChain**: Built-in semantic router
- **Confidence Threshold**: Trigger clarification when confidence < 0.7

**Response Generation:**
- **BAML Functions**: Structured response generation
- **Context Injection**: Include session state in prompts
- **Streaming**: Real-time response streaming

## Conversation State

### State Schema

**File:** `src/chat/conversation_state.py`

```python
from typing import TypedDict, List, Optional
from datetime import datetime


class Message(TypedDict):
    """Individual conversation message."""
    role: str  # "user" | "assistant" | "system"
    content: str
    timestamp: datetime
    metadata: dict


class ConversationState(TypedDict):
    """Complete conversation state managed by LangGraph."""

    # Short-term memory (current conversation)
    messages: List[Message]
    current_intent: Optional[str]
    last_response: Optional[str]
    clarification_needed: bool
    pending_action: Optional[dict]

    # Long-term memory (research context)
    research_id: Optional[str]
    active_hypotheses: List[str]
    last_hypothesis_id: Optional[str]
    top_ranked_ids: List[str]

    # User preferences (persisted across sessions)
    preferred_domain: Optional[str]
    preferred_models: List[str]
    generation_method: str
    notification_settings: dict

    # Session metadata
    user_id: str
    session_id: str
    started_at: datetime
    last_activity: datetime
```

### State Persistence

**Thread-Scoped (Conversation):**
```python
# Each conversation thread has isolated state
config = {
    "configurable": {
        "thread_id": f"chat_{user_id}_{session_id}"
    }
}

# LangGraph automatically loads/saves state per thread
result = await graph.ainvoke({"messages": [new_message]}, config)
```

**Cross-Thread (User Preferences):**
```python
from langgraph.store.redis import RedisStore

# Long-term memory persists across all threads for a user
long_term_store = RedisStore(conn=redis_client)

# Save preference (available in all conversations)
await long_term_store.put(
    namespace=("users", user_id),
    key="preferences",
    value={
        "preferred_domain": "biology",
        "preferred_models": ["o3", "claude-opus-4"]
    }
)

# Retrieve in any conversation
preferences = await long_term_store.get(
    namespace=("users", user_id),
    key="preferences"
)
```

## Intent Classification

### Semantic Intent Router

**File:** `src/chat/intent_router.py`

```python
from typing import List, Tuple
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains.router import EmbeddingRouterChain
from langchain.prompts import PromptTemplate


class IntentRouter:
    """Routes user messages to appropriate intent handlers using semantic similarity."""

    INTENT_DESCRIPTIONS = {
        "start_research": [
            "start new research on {topic}",
            "begin investigating {topic}",
            "research {topic}",
            "find treatments for {disease}",
            "explore solutions for {problem}"
        ],
        "generate_hypotheses": [
            "generate hypotheses",
            "create new ideas",
            "come up with theories",
            "what are some hypotheses for {topic}",
            "suggest hypotheses"
        ],
        "review_hypothesis": [
            "review hypothesis {id}",
            "what do you think about {hypothesis}",
            "critique this idea: {hypothesis}",
            "evaluate hypothesis {id}",
            "review {id}"
        ],
        "rank_hypotheses": [
            "rank the hypotheses",
            "which hypothesis is best",
            "compare hypotheses",
            "run tournament",
            "order by quality"
        ],
        "get_status": [
            "what's the status",
            "show me progress",
            "how is research going",
            "give me an update",
            "where are we at"
        ],
        "ask_question": [
            "what is {concept}",
            "explain {topic}",
            "tell me about {subject}",
            "why does {phenomenon} happen",
            "how does {mechanism} work"
        ]
    }

    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.router = self._create_router()

    def _create_router(self) -> EmbeddingRouterChain:
        """Create semantic router from intent descriptions."""

        # Flatten intent descriptions into (intent, example) pairs
        intent_examples = []
        for intent, examples in self.INTENT_DESCRIPTIONS.items():
            for example in examples:
                intent_examples.append((intent, example))

        # Create router
        router = EmbeddingRouterChain.from_names_and_descriptions(
            names_and_descriptions=intent_examples,
            embeddings=self.embeddings,
            top_k=3  # Return top 3 matches
        )

        return router

    async def classify(
        self,
        message: str,
        context: dict,
        confidence_threshold: float = 0.7
    ) -> Tuple[str, float, bool]:
        """
        Classify user message into intent.

        Returns:
            (intent, confidence, needs_clarification)
        """

        # Get semantic matches
        result = await self.router.aroute(message)

        top_intent = result["destination"]
        confidence = result.get("similarity", 0.0)

        # Check if clarification needed
        needs_clarification = confidence < confidence_threshold

        # Handle ambiguous messages
        if needs_clarification:
            return "clarify", confidence, True

        # Handle context-dependent intents
        intent = self._resolve_context_dependent_intent(
            intent=top_intent,
            message=message,
            context=context
        )

        return intent, confidence, False

    def _resolve_context_dependent_intent(
        self,
        intent: str,
        message: str,
        context: dict
    ) -> str:
        """Resolve intents that depend on conversation context."""

        # If user asks "what about X?" after reviewing hypothesis,
        # interpret as question about X in context of that hypothesis
        if intent == "ask_question" and context.get("last_hypothesis_id"):
            # Could be asking about concept in hypothesis
            return "explain_hypothesis_concept"

        # If user says "rank them" after generating hypotheses,
        # interpret as rank_hypotheses
        if intent == "rank_hypotheses" and not context.get("active_hypotheses"):
            # No hypotheses to rank yet
            return "clarify"

        return intent


class ClarificationHandler:
    """Handles ambiguous messages by asking clarifying questions."""

    async def handle_clarification(
        self,
        message: str,
        top_intents: List[Tuple[str, float]],
        context: dict
    ) -> str:
        """Generate clarifying question for ambiguous input."""

        # BAML function for generating clarification
        from baml_client import b

        clarification = await b.GenerateClarification(
            user_message=message,
            possible_intents=json.dumps([
                {"intent": intent, "confidence": conf}
                for intent, conf in top_intents[:3]
            ]),
            conversation_context=json.dumps(context)
        )

        return clarification.question
```

### BAML Functions for Clarification

**File:** `baml_src/conversation.baml`

```baml
class ClarificationQuestion {
    question string
    suggested_responses string[]
    intent_options IntentOption[]
}

class IntentOption {
    intent string
    description string
    example_response string
}

function GenerateClarification(
    user_message: string,
    possible_intents: string,  // JSON
    conversation_context: string  // JSON
) -> ClarificationQuestion {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are a helpful assistant that asks clarifying questions when user input is ambiguous.
        Help the user communicate their intent clearly.

        {{ _.role("user") }}
        The user said: "{{ user_message }}"

        Possible intents (with confidence scores):
        {{ possible_intents }}

        Conversation context:
        {{ conversation_context }}

        Generate a clarifying question that helps determine what the user wants.
        Provide 2-3 suggested responses that correspond to likely intents.

        Be concise and friendly.
    "#
}

function GenerateResponse(
    user_message: string,
    intent: string,
    conversation_history: string,  // JSON
    action_result: string  // JSON with results from agent
) -> string {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are AI Co-Scientist, a helpful research assistant.
        Generate natural conversational responses based on user intent and action results.

        Guidelines:
        - Be concise and informative
        - Use scientific terminology appropriately
        - Acknowledge what action was taken
        - Provide relevant results clearly
        - Ask if user needs anything else

        {{ _.role("user") }}
        User said: "{{ user_message }}"
        Classified intent: {{ intent }}

        Conversation history:
        {{ conversation_history }}

        Action results:
        {{ action_result }}

        Generate a natural response to the user.
        Include key information from the action results.
    "#
}
```

## Tool Calling Integration (System Actions) - THE KILLER USE CASE

**Approach:** Hybrid - BAML handles conversation generation, tools handle system actions

**Dependencies:** Phase 7.5 (Tool Calling Infrastructure)

**Priority:** VERY HIGH - This is THE defining feature for natural language system control

### Why Tool Calling for Conversational AI?

This is **THE PERFECT USE CASE** and arguably **THE KILLER FEATURE** for tool calling:

1. **Natural Language → System Actions**: No command parsing, LLM directly executes functions
2. **Context-Aware Workflows**: LLM chains actions based on conversation history
3. **Error Handling**: LLM can retry failed actions or ask clarifying questions
4. **Multi-Step Workflows**: LLM naturally orchestrates complex sequences (start → generate → review → rank)

**Before (Intent Handlers):**
```
User: "Find treatments for liver fibrosis"
→ Intent classification (Python)
→ StartResearchHandler.handle() (Python)
→ Extract goal from message (Python regex)
→ Call SupervisorAgent.start_research() (Python)
→ Format response (BAML)
```

**After (Tool Calling):**
```
User: "Find treatments for liver fibrosis"
→ LLM directly calls start_research("liver fibrosis treatments", "medicine", [])
→ LLM formats response naturally
```

**Benefit**: 50% less code, more natural, LLM handles edge cases

### Core System Action Tools

**1. `start_research`**
```python
tool start_research(
    goal: string,
    domain: string,
    constraints: string[] = []
) -> string {  # Returns research_id
    description: "Start a new research project and return research_id"

    # Handler in src/chat/tool_handlers.py
    # Calls: SupervisorAgent.start_research(ResearchGoal(...))
}
```

**2. `get_research_status`**
```python
tool get_research_status(research_id: string) -> ResearchStatus {
    description: "Get current status of research project"

    # Returns: {
    #   research_id, goal, hypothesis_count,
    #   review_count, top_elo, status, created_at
    # }
}
```

**3. `generate_hypotheses`**
```python
tool generate_hypotheses(
    research_id: string,
    count: int = 10,
    method: string = "literature_based"  # or "first_principles", "analogical"
) -> string[] {  # Returns hypothesis_ids
    description: "Generate hypotheses using specified method, returns hypothesis IDs"

    # Calls: GenerationAgent.generate_batch(...)
}
```

**4. `review_hypothesis`**
```python
tool review_hypothesis(
    hypothesis_id: string,
    review_type: string = "full"  # "initial", "full", "deep_verification"
) -> Review {
    description: "Request critique of hypothesis and return review results"

    # Calls: ReflectionAgent.review_hypothesis(...)
}
```

**5. `rank_hypotheses`**
```python
tool rank_hypotheses(
    research_id: string,
    method: string = "tournament",
    min_matches: int = 50
) -> RankingResult {
    description: "Run tournament ranking and return top hypotheses by Elo"

    # Calls: RankingAgent.run_tournament(...)
}
```

**6. `get_top_hypotheses`**
```python
tool get_top_hypotheses(
    research_id: string,
    limit: int = 10,
    min_elo: float? = None
) -> Hypothesis[] {
    description: "Fetch top-ranked hypotheses, optionally filtered by minimum Elo rating"

    # Queries: ContextMemory for sorted hypotheses
}
```

**7. `evolve_hypothesis`**
```python
tool evolve_hypothesis(
    hypothesis_id: string,
    strategy: string  # "refine", "combine", "paradigm_shift", "simplify"
) -> string {  # Returns new_hypothesis_id
    description: "Evolve hypothesis using specified strategy, returns ID of evolved hypothesis"

    # Calls: EvolutionAgent.evolve(...)
}
```

**8. `get_hypothesis_details`**
```python
tool get_hypothesis_details(
    hypothesis_id: string,
    include_reviews: bool = False
) -> Hypothesis {
    description: "Get detailed information about a specific hypothesis"

    # Queries: ContextMemory.get_hypothesis(...)
}
```

### Tool-Enhanced Conversation Function

**File:** `baml_src/conversation.baml`

```baml
function HandleUserMessageWithTools(
    message: string,
    conversation_history: Message[],
    session_state: ConversationState
) -> string {
    client ProductionClient

    prompt #"
        {{ _.role("system") }}
        You are AI Co-Scientist, a helpful research assistant with access to system tools.

        Your task is to help users conduct scientific research through natural conversation.
        You can control the entire AI Co-Scientist system using the available tools.

        Available tools:
        - start_research: Begin new research on a topic
        - get_research_status: Check progress of active research
        - generate_hypotheses: Create new hypotheses (literature_based, first_principles, analogical)
        - review_hypothesis: Request detailed critique of a hypothesis
        - rank_hypotheses: Run tournament to compare and rank hypotheses
        - get_top_hypotheses: Fetch highest-ranked hypotheses by Elo
        - evolve_hypothesis: Improve hypothesis using refine/combine/paradigm_shift
        - get_hypothesis_details: Get full information about specific hypothesis

        {{ _.role("user") }}
        User message: {{ message }}

        Conversation History (last 5 messages):
        {% for msg in conversation_history[-5:] %}
        {{ msg.role }}: {{ msg.content }}
        {% endfor %}

        Current Session State:
        - Research ID: {{ session_state.research_id or "None (no active research)" }}
        - Active Hypotheses: {{ session_state.active_hypotheses | length }}
        - Last Hypothesis: {{ session_state.last_hypothesis_id or "None" }}
        - Top Ranked IDs: {{ session_state.top_ranked_ids | length }} hypotheses

        INSTRUCTIONS:
        1. Understand what the user wants based on their message and conversation history
        2. Use tools as needed to fulfill the request:
           - If user asks to start research: use start_research
           - If user asks about status: use get_research_status
           - If user asks for hypotheses: use generate_hypotheses
           - If user asks for reviews: use review_hypothesis
           - If user asks to compare/rank: use rank_hypotheses
           - If user asks about top ideas: use get_top_hypotheses
           - If user asks to improve: use evolve_hypothesis

        3. After using tools, explain what you did and present results clearly
        4. Be conversational and helpful - acknowledge actions taken
        5. Ask follow-up questions when appropriate
        6. Handle errors gracefully - if a tool fails, explain and suggest alternatives

        Respond naturally and use tools to help the user with their research.
    "#
}
```

### Example User Experience with Tools

**Conversation Flow:**

```
User: "Find treatments for liver fibrosis"

[LLM Process - Internal]
- Interprets: User wants to start new research
- Calls: start_research("liver fibrosis treatments", "medicine", [])
- Receives: research_id="res_abc123"

AI: "I've started research project res_abc123 on liver fibrosis treatments!
     Would you like me to:
     1. Generate hypotheses immediately
     2. Search literature first
     3. Configure specific constraints?"

---

User: "Yes, generate 10 hypotheses using literature"

[LLM Process - Internal]
- Remembers: research_id="res_abc123" from context
- Calls: generate_hypotheses("res_abc123", 10, "literature_based")
- Receives: ["hyp_001", "hyp_002", ..., "hyp_010"]
- Calls: get_hypothesis_details("hyp_001")  # Get top hypothesis
- Receives: {summary: "Target KDM4A histone demethylase...", elo: 1200}

AI: "Generated 10 literature-based hypotheses! The top hypothesis is:

     'Target KDM4A histone demethylase to reverse fibrosis progression'
     (Initial Elo: 1200)

     This hypothesis proposes targeting epigenetic modifications...
     Would you like me to review this hypothesis or see the others?"

---

User: "Give me a full review"

[LLM Process - Internal]
- Remembers: last_hypothesis_id="hyp_001"
- Calls: review_hypothesis("hyp_001", "full")
- Receives: Review{scores: {correctness: 0.85, novelty: 0.78, ...}, feedback: "..."}

AI: "Full review complete! Here are the results:

     Scores:
     - Scientific Correctness: 0.85/1.0
     - Novelty: 0.78/1.0
     - Feasibility: 0.82/1.0

     Key Strengths:
     - Strong experimental protocol
     - Well-grounded in literature (15 citations)
     - Addresses known epigenetic pathway

     Potential Concerns:
     - KDM4A inhibitors may have off-target effects
     - Limited human trial data for liver applications

     Would you like me to refine this hypothesis based on the review feedback?"

---

User: "Yes, refine it"

[LLM Process - Internal]
- Calls: evolve_hypothesis("hyp_001", "refine")
- Receives: new_hypothesis_id="hyp_011"
- Calls: get_hypothesis_details("hyp_011")

AI: "I've created a refined version (hyp_011) that addresses the concerns:

     'Target KDM4A histone demethylase with tissue-specific inhibitors
      to minimize off-target effects in liver fibrosis treatment'

     Changes made:
     - Added tissue-specificity constraint
     - Addressed off-target effect concern from review
     - Maintained core epigenetic approach

     Would you like me to run a tournament to compare all hypotheses?"

---

User: "Yes, rank them all"

[LLM Process - Internal]
- Calls: rank_hypotheses("res_abc123", "tournament", 50)
- Receives: RankingResult{top_ids: ["hyp_011", "hyp_003", "hyp_001"], match_count: 55}
- Calls: get_top_hypotheses("res_abc123", 3)

AI: "Tournament complete! Ran 55 matches across 11 hypotheses.

     Top 3 Hypotheses (by Elo rating):

     1. hyp_011 - Tissue-specific KDM4A inhibitors (Elo: 1405) ⭐
     2. hyp_003 - TGF-β pathway modulation (Elo: 1378)
     3. hyp_001 - KDM4A targeting (original) (Elo: 1342)

     The refined hypothesis won 73% of its matches!

     Would you like me to review the top hypothesis in-depth or
     generate more hypotheses to challenge the current leaders?"
```

### Benefits Over Intent Handler Approach

**Intent Handler (Current):**
1. Python code classifies intent via semantic routing
2. Python code extracts parameters via regex
3. Intent handler (Python class) processes request
4. Intent handler calls agent methods
5. Python code formats results
6. BAML generates natural language response

**Issues:**
- 6 steps, 3 different systems (routing, handlers, BAML)
- Parameter extraction is brittle (regex-based)
- Can't handle complex multi-step workflows
- Error handling requires custom Python code for each intent

**Tool Calling (New):**
1. LLM receives message + tools
2. LLM calls appropriate tools
3. LLM generates natural response with results

**Benefits:**
1. **Simpler Architecture**: One system (LLM + tools) vs three (router + handlers + BAML)
2. **Natural Parameter Extraction**: LLM understands intent and extracts params
3. **Multi-Step Workflows**: LLM chains tools naturally (start → generate → review → rank)
4. **Robust Error Handling**: LLM interprets tool errors and asks clarifying questions
5. **Context-Aware**: LLM uses conversation history to make intelligent tool calls
6. **Less Code**: ~50% reduction in Python code (no intent handlers needed)

### Tool Handler Implementation

**File:** `src/chat/tool_handlers.py`

```python
from typing import Dict, List, Any
from src.llm.tool_registry import ToolHandler
from src.agents.supervisor import SupervisorAgent
from src.agents.generation import GenerationAgent
from src.agents.reflection import ReflectionAgent
from src.agents.ranking import RankingAgent
from src.agents.evolution import EvolutionAgent
from src.context.memory import ContextMemory
from src.core.models import ResearchGoal


class StartResearchTool(ToolHandler):
    """Tool handler for starting research."""

    def __init__(self, supervisor: SupervisorAgent):
        self.supervisor = supervisor

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, str]:
        """Start new research project."""
        goal = parameters["goal"]
        domain = parameters.get("domain", "general")
        constraints = parameters.get("constraints", [])

        research_goal = ResearchGoal(
            description=goal,
            domain=domain,
            constraints=constraints
        )

        research_id = await self.supervisor.start_research(research_goal)

        return {
            "research_id": research_id,
            "goal": goal,
            "domain": domain
        }


class GenerateHypothesesTool(ToolHandler):
    """Tool handler for generating hypotheses."""

    def __init__(self, generation_agent: GenerationAgent):
        self.generation_agent = generation_agent

    async def execute(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Generate hypotheses for research."""
        research_id = parameters["research_id"]
        count = parameters.get("count", 10)
        method = parameters.get("method", "literature_based")

        # Get research goal
        research_goal = await self.generation_agent.context_memory.get_research_goal(research_id)

        # Generate hypotheses
        hypothesis_ids = []
        for _ in range(count):
            hypothesis = await self.generation_agent.generate_hypothesis(
                research_goal=research_goal,
                generation_method=method
            )
            hypothesis_ids.append(hypothesis.id)

        return {
            "hypothesis_ids": hypothesis_ids,
            "count": len(hypothesis_ids),
            "method": method
        }


class GetTopHypothesesTool(ToolHandler):
    """Tool handler for fetching top hypotheses."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def execute(self, parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get top-ranked hypotheses."""
        research_id = parameters["research_id"]
        limit = parameters.get("limit", 10)
        min_elo = parameters.get("min_elo")

        hypotheses = await self.context_memory.get_all_hypotheses(research_id)

        # Filter by Elo if specified
        if min_elo:
            hypotheses = [h for h in hypotheses if h.elo_rating >= min_elo]

        # Sort by Elo
        sorted_hypotheses = sorted(
            hypotheses,
            key=lambda h: h.elo_rating,
            reverse=True
        )[:limit]

        # Convert to dicts for LLM
        return [
            {
                "id": h.id,
                "summary": h.summary,
                "elo_rating": h.elo_rating,
                "category": h.category,
                "confidence_score": h.confidence_score
            }
            for h in sorted_hypotheses
        ]
```

### Integration with ConversationGraph

**Update:** `src/chat/conversation_graph.py`

```python
class ConversationGraph:
    """Tool-enhanced LangGraph conversation manager."""

    def __init__(
        self,
        supervisor: SupervisorAgent,
        generation_agent: GenerationAgent,
        reflection_agent: ReflectionAgent,
        ranking_agent: RankingAgent,
        evolution_agent: EvolutionAgent,
        context_memory: ContextMemory,
        tool_registry: ToolRegistry  # NEW
    ):
        # Initialize components
        self.supervisor = supervisor
        self.generation_agent = generation_agent
        self.reflection_agent = reflection_agent
        self.ranking_agent = ranking_agent
        self.evolution_agent = evolution_agent
        self.context_memory = context_memory
        self.tool_registry = tool_registry

        # Register system action tools
        self._register_system_tools()

        # Create simplified graph (no intent handlers needed!)
        self.graph = self._create_tool_enhanced_graph()

    def _register_system_tools(self):
        """Register all system action tools."""
        from src.chat.tool_handlers import (
            StartResearchTool,
            GenerateHypothesesTool,
            ReviewHypothesisTool,
            RankHypothesesTool,
            GetTopHypothesesTool,
            EvolveHypothesisTool,
            GetHypothesisDetailsTool,
            GetResearchStatusTool
        )

        # Register tools
        self.tool_registry.register("start_research", StartResearchTool(self.supervisor))
        self.tool_registry.register("generate_hypotheses", GenerateHypothesesTool(self.generation_agent))
        self.tool_registry.register("review_hypothesis", ReviewHypothesisTool(self.reflection_agent))
        self.tool_registry.register("rank_hypotheses", RankHypothesesTool(self.ranking_agent))
        self.tool_registry.register("get_top_hypotheses", GetTopHypothesesTool(self.context_memory))
        self.tool_registry.register("evolve_hypothesis", EvolveHypothesisTool(self.evolution_agent))
        self.tool_registry.register("get_hypothesis_details", GetHypothesisDetailsTool(self.context_memory))
        self.tool_registry.register("get_research_status", GetResearchStatusTool(self.context_memory))

    def _create_tool_enhanced_graph(self) -> StateGraph:
        """Create simplified graph using tool calling."""

        graph = StateGraph(ConversationState)

        # Single node: LLM with tools handles everything!
        graph.add_node("handle_with_tools", self._handle_message_with_tools_node)

        graph.set_entry_point("handle_with_tools")
        graph.set_finish_point("handle_with_tools")

        return graph.compile()

    async def _handle_message_with_tools_node(self, state: ConversationState) -> ConversationState:
        """Single node that handles message using tool calling."""
        from baml_client import b

        message = state["messages"][-1]["content"]

        # LLM handles everything - intent classification, tool calls, response generation
        response = await b.HandleUserMessageWithTools(
            message=message,
            conversation_history=state["messages"],
            session_state=state
        )

        # Add response to messages
        state["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now(),
            "metadata": {}
        })

        state["last_response"] = response
        state["last_activity"] = datetime.now()

        return state

    async def send_message(self, user_id: str, session_id: str, message: str) -> str:
        """Send message through tool-enhanced graph."""

        config = {
            "configurable": {
                "thread_id": f"chat_{user_id}_{session_id}"
            }
        }

        user_message = {
            "role": "user",
            "content": message,
            "timestamp": datetime.now(),
            "metadata": {}
        }

        result = await self.graph.ainvoke(
            {"messages": [user_message]},
            config=config
        )

        return result["messages"][-1]["content"]
```

### Testing Tool-Enhanced Conversation

**File:** `tests/integration/test_phase31_tool_calling.py`

```python
import pytest
from src.chat.conversation_graph import ConversationGraph


@pytest.mark.asyncio
async def test_tool_start_research():
    """Test start_research tool execution."""
    from src.chat.tool_handlers import StartResearchTool
    from src.agents.supervisor import SupervisorAgent

    tool = StartResearchTool(SupervisorAgent(...))

    result = await tool.execute({
        "goal": "Find treatments for liver fibrosis",
        "domain": "medicine",
        "constraints": []
    })

    assert "research_id" in result
    assert result["goal"] == "Find treatments for liver fibrosis"


@pytest.mark.real_llm
@pytest.mark.asyncio
async def test_natural_language_workflow_real():
    """Test complete natural language workflow with real LLM."""

    graph = ConversationGraph(
        supervisor=SupervisorAgent(...),
        generation_agent=GenerationAgent(...),
        reflection_agent=ReflectionAgent(...),
        ranking_agent=RankingAgent(...),
        evolution_agent=EvolutionAgent(...),
        context_memory=ContextMemory(),
        tool_registry=ToolRegistry()
    )

    user_id = "test_user"
    session_id = "test_session"

    # Turn 1: Start research (natural language)
    response1 = await graph.send_message(
        user_id, session_id,
        "Find treatments for liver fibrosis"
    )

    # LLM should call start_research tool
    assert "research" in response1.lower()
    assert "res_" in response1  # Research ID mentioned

    # Turn 2: Generate hypotheses (natural language)
    response2 = await graph.send_message(
        user_id, session_id,
        "Generate 5 hypotheses using literature"
    )

    # LLM should call generate_hypotheses tool
    assert "5" in response2 or "five" in response2.lower()
    assert "hypothesis" in response2.lower() or "hypotheses" in response2.lower()

    # Turn 3: Get status (natural language)
    response3 = await graph.send_message(
        user_id, session_id,
        "What's the status?"
    )

    # LLM should call get_research_status tool
    assert "liver fibrosis" in response3.lower()

    # Behavioral expectations
    assert len(response1) > 20, "Should provide substantive response"
    assert len(response2) > 20, "Should provide substantive response"
    assert len(response3) > 20, "Should provide substantive response"
```

### Migration Strategy

**Phase 1: Infrastructure** (Week 1)
1. Implement tool registry and handlers (Phase 7.5)
2. Create system action tool handlers
3. Test tools independently

**Phase 2: BAML Integration** (Week 2)
1. Create `HandleUserMessageWithTools` BAML function
2. Simplify ConversationGraph (remove intent handlers)
3. Test with mock tool responses

**Phase 3: Validation** (Week 3)
1. Real LLM tests for natural language workflows
2. Compare: Intent handlers vs tool calling (user experience)
3. Measure: Response naturalness, error recovery, code complexity

**Phase 4: Deployment** (Week 4)
1. Migrate from intent handlers to tool calling
2. Add comprehensive error handling
3. Monitor tool call patterns
4. Collect user feedback

### Success Metrics

- **Natural Language Success Rate**: >90% of user requests completed without clarification
- **Tool Call Accuracy**: >95% correct tool selection by LLM
- **Multi-Step Workflows**: LLM successfully chains 3+ tools in single conversation
- **Error Recovery**: LLM handles tool errors gracefully (suggests alternatives)
- **Code Reduction**: 50% reduction in Python code (no intent handlers)
- **User Satisfaction**: Conversational interaction feels natural, not robotic

## Intent Handlers

### Handler Interface

**File:** `src/chat/intent_handlers.py`

```python
from abc import ABC, abstractmethod
from typing import Any, Dict


class IntentHandler(ABC):
    """Base class for intent handlers."""

    @abstractmethod
    async def handle(
        self,
        message: str,
        context: ConversationState
    ) -> Dict[str, Any]:
        """
        Handle intent and return results.

        Returns:
            Dictionary with:
            - success: bool
            - data: Any (results from action)
            - next_state: ConversationState (updated state)
        """
        pass


class StartResearchHandler(IntentHandler):
    """Handles 'start_research' intent."""

    def __init__(self, supervisor: SupervisorAgent):
        self.supervisor = supervisor

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Start new research from user message."""

        # Extract research goal from message
        goal_text = self._extract_goal(message)

        # Create research goal
        research_goal = ResearchGoal(
            description=goal_text,
            domain=context.get("preferred_domain", "general"),
            constraints=[]
        )

        # Delegate to supervisor
        research_id = await self.supervisor.start_research(research_goal)

        # Update context
        context["research_id"] = research_id
        context["last_activity"] = datetime.now()

        return {
            "success": True,
            "data": {"research_id": research_id, "goal": goal_text},
            "next_state": context
        }

    def _extract_goal(self, message: str) -> str:
        """Extract research goal from natural language."""
        # Simple extraction (could use BAML function)
        # Remove common prefixes
        prefixes = ["find", "search for", "research", "investigate", "explore"]
        goal = message.lower()
        for prefix in prefixes:
            if goal.startswith(prefix):
                goal = goal[len(prefix):].strip()
        return goal


class GetStatusHandler(IntentHandler):
    """Handles 'get_status' intent."""

    def __init__(self, context_memory: ContextMemory):
        self.context_memory = context_memory

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Get current research status."""

        research_id = context.get("research_id")

        if not research_id:
            return {
                "success": False,
                "data": {"error": "No active research. Start one first!"},
                "next_state": context
            }

        # Get status from context memory
        status = await self.context_memory.get_research_status(research_id)

        return {
            "success": True,
            "data": status,
            "next_state": context
        }


class AskQuestionHandler(IntentHandler):
    """Handles 'ask_question' intent."""

    def __init__(self, llm_provider: LLMProvider):
        self.llm_provider = llm_provider

    async def handle(self, message: str, context: ConversationState) -> dict:
        """Answer user's question."""

        # Use BAML to generate answer
        from baml_client import b

        # Include research context if available
        research_context = ""
        if context.get("research_id"):
            research_context = await self._get_research_context(
                context["research_id"]
            )

        answer = await b.AnswerQuestion(
            question=message,
            research_context=research_context,
            conversation_history=json.dumps(context.get("messages", [])[-5:])
        )

        return {
            "success": True,
            "data": {"answer": answer},
            "next_state": context
        }

    async def _get_research_context(self, research_id: str) -> str:
        """Get relevant research context for question."""
        # Retrieve top hypotheses, recent reviews, etc.
        # Format as context string
        pass
```

### LangGraph Integration

**File:** `src/chat/conversation_graph.py`

```python
from langgraph.graph import StateGraph
from langgraph.checkpoint.redis import RedisSaver
from src.chat.conversation_state import ConversationState
from src.chat.intent_router import IntentRouter, ClarificationHandler
from src.chat.intent_handlers import *


class ConversationGraph:
    """LangGraph-based conversation manager."""

    def __init__(
        self,
        redis_url: str = "redis://localhost:6379",
        supervisor: SupervisorAgent = None,
        context_memory: ContextMemory = None,
        llm_provider: LLMProvider = None
    ):
        self.redis_url = redis_url
        self.checkpointer = RedisSaver.from_conn_string(redis_url)

        # Initialize components
        self.intent_router = IntentRouter()
        self.clarification_handler = ClarificationHandler()

        # Initialize intent handlers
        self.handlers = {
            "start_research": StartResearchHandler(supervisor),
            "generate_hypotheses": GenerateHypothesesHandler(context_memory),
            "review_hypothesis": ReviewHypothesisHandler(context_memory),
            "rank_hypotheses": RankHypothesesHandler(context_memory),
            "get_status": GetStatusHandler(context_memory),
            "ask_question": AskQuestionHandler(llm_provider)
        }

        # Create graph
        self.graph = self._create_graph()

    def _create_graph(self) -> StateGraph:
        """Create LangGraph for conversation flow."""

        # Define graph
        graph = StateGraph(ConversationState)

        # Add nodes
        graph.add_node("classify_intent", self._classify_intent_node)
        graph.add_node("handle_clarification", self._handle_clarification_node)

        # Add handler nodes
        for intent_name in self.handlers.keys():
            graph.add_node(intent_name, self._create_handler_node(intent_name))

        graph.add_node("generate_response", self._generate_response_node)

        # Add edges
        graph.set_entry_point("classify_intent")

        # Conditional routing from classification
        graph.add_conditional_edges(
            "classify_intent",
            self._route_by_intent,
            {
                "clarify": "handle_clarification",
                **{intent: intent for intent in self.handlers.keys()}
            }
        )

        # All handlers → response generation
        for intent in self.handlers.keys():
            graph.add_edge(intent, "generate_response")

        graph.add_edge("handle_clarification", "generate_response")

        # Response generation → END
        graph.set_finish_point("generate_response")

        # Compile with checkpointer
        return graph.compile(checkpointer=self.checkpointer)

    async def _classify_intent_node(self, state: ConversationState) -> ConversationState:
        """Node: Classify user intent."""

        message = state["messages"][-1]["content"]

        intent, confidence, needs_clarification = await self.intent_router.classify(
            message=message,
            context=state
        )

        state["current_intent"] = intent
        state["clarification_needed"] = needs_clarification

        return state

    def _route_by_intent(self, state: ConversationState) -> str:
        """Route to appropriate handler based on intent."""
        if state["clarification_needed"]:
            return "clarify"
        return state["current_intent"]

    async def _handle_clarification_node(self, state: ConversationState) -> ConversationState:
        """Node: Handle ambiguous input."""

        message = state["messages"][-1]["content"]

        clarification = await self.clarification_handler.handle_clarification(
            message=message,
            top_intents=[],  # Would get from router
            context=state
        )

        state["pending_action"] = {"type": "clarification", "question": clarification}

        return state

    def _create_handler_node(self, intent_name: str):
        """Create handler node for specific intent."""

        async def handler_node(state: ConversationState) -> ConversationState:
            handler = self.handlers[intent_name]

            message = state["messages"][-1]["content"]

            result = await handler.handle(message, state)

            # Update state with results
            state = result["next_state"]
            state["pending_action"] = {"type": intent_name, "data": result["data"]}

            return state

        return handler_node

    async def _generate_response_node(self, state: ConversationState) -> ConversationState:
        """Node: Generate natural language response."""

        from baml_client import b

        # Get action results
        action = state.get("pending_action", {})

        # Generate response
        response = await b.GenerateResponse(
            user_message=state["messages"][-1]["content"],
            intent=state["current_intent"],
            conversation_history=json.dumps(state["messages"][-5:]),
            action_result=json.dumps(action)
        )

        # Add to messages
        state["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now(),
            "metadata": {"intent": state["current_intent"]}
        })

        state["last_response"] = response
        state["last_activity"] = datetime.now()

        return state

    async def send_message(
        self,
        user_id: str,
        session_id: str,
        message: str
    ) -> str:
        """
        Send message through conversation graph.

        Returns:
            AI response
        """

        # Configuration for session
        config = {
            "configurable": {
                "thread_id": f"chat_{user_id}_{session_id}"
            }
        }

        # Add user message to state
        user_message = {
            "role": "user",
            "content": message,
            "timestamp": datetime.now(),
            "metadata": {}
        }

        # Invoke graph
        result = await self.graph.ainvoke(
            {"messages": [user_message]},
            config=config
        )

        # Return AI response
        return result["messages"][-1]["content"]
```

## Multi-Turn Clarification

### Clarification Flow Example

```
User: "Research it"
AI: I'd be happy to help! What would you like me to research?
    Please provide a topic or research question.

User: "Liver disease"
AI: Got it! I can research liver disease in several ways:
    1. General overview of liver disease
    2. Treatments for liver disease
    3. Causes and risk factors
    4. Specific type of liver disease (e.g., fibrosis, hepatitis)

    Which would you prefer?

User: "Treatments"
AI: Perfect! Starting research on liver disease treatments...
    [Research res_abc123 created]
```

**Implementation:**
```python
# Turn 1: Ambiguous input
message = "Research it"
intent, confidence, needs_clarification = classify(message, context={})
# → intent="clarify", confidence=0.3, needs_clarification=True

# Generate clarification
clarification = generate_clarification(message, context={})
# → "What would you like me to research?"

# Turn 2: Still vague
message = "Liver disease"
context = {"pending_action": {"type": "start_research", "partial_goal": "liver disease"}}
intent, confidence, needs_clarification = classify(message, context)
# → intent="clarify", confidence=0.5, needs_clarification=True
# → Offer options for specificity

# Turn 3: Clear intent
message = "Treatments"
context = {"pending_action": {"type": "start_research", "partial_goal": "liver disease"}}
intent, confidence, needs_clarification = classify(message, context)
# → intent="start_research", confidence=0.9, needs_clarification=False
# → Complete: "liver disease treatments"
```

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_intent_router.py`

```python
import pytest
from src.chat.intent_router import IntentRouter


@pytest.mark.asyncio
async def test_intent_classification():
    """Test intent classification for various messages."""
    router = IntentRouter()

    # Test start_research
    intent, conf, clarify = await router.classify(
        "Find treatments for liver fibrosis",
        context={}
    )
    assert intent == "start_research"
    assert conf > 0.7
    assert not clarify

    # Test get_status
    intent, conf, clarify = await router.classify(
        "What's the status?",
        context={"research_id": "res_123"}
    )
    assert intent == "get_status"
    assert conf > 0.7

    # Test ambiguous
    intent, conf, clarify = await router.classify(
        "Do it",
        context={}
    )
    assert intent == "clarify"
    assert clarify
```

### Integration Tests

**File:** `tests/integration/test_conversation_graph.py`

```python
import pytest
from src.chat.conversation_graph import ConversationGraph


@pytest.mark.asyncio
async def test_full_conversation_flow():
    """Test complete conversation through graph."""

    graph = ConversationGraph(
        supervisor=SupervisorAgent(...),
        context_memory=ContextMemory(),
        llm_provider=ArgoLLMProvider()
    )

    user_id = "test_user"
    session_id = "test_session"

    # Turn 1: Start research
    response1 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="Find treatments for liver fibrosis"
    )

    assert "research" in response1.lower()
    assert "res_" in response1  # Research ID mentioned

    # Turn 2: Get status (context-aware)
    response2 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="What's the status?"
    )

    assert "liver fibrosis" in response2.lower() or "research" in response2.lower()

    # Turn 3: Ask question
    response3 = await graph.send_message(
        user_id=user_id,
        session_id=session_id,
        message="What causes liver fibrosis?"
    )

    assert len(response3) > 50  # Substantial answer
```

## Implementation Phases

### Phase 1: Core Conversation (2 weeks)

Tasks:
1. Implement ConversationState schema
2. Setup LangGraph with Redis checkpointer
3. Implement basic intent handlers
4. Create ConversationGraph
5. Write unit tests for intent routing
6. Write integration tests for conversation flow

### Phase 2: Intent Classification (1 week)

Tasks:
1. Implement IntentRouter with semantic similarity
2. Add BAML functions for clarification
3. Implement ClarificationHandler
4. Add multi-turn clarification support
5. Test ambiguous inputs

### Phase 3: Session Management (1 week)

Tasks:
1. Implement cross-thread preference storage
2. Add session resume functionality
3. Add conversation history retrieval
4. Test session persistence
5. Test multi-user scenarios

## Success Criteria

1. **Intent Accuracy:** >85% correct intent classification
2. **Clarification:** Ambiguous inputs (confidence <0.7) trigger clarification
3. **Context Awareness:** System remembers previous exchanges (100% recall)
4. **Persistence:** Conversations resume correctly across sessions
5. **Natural Responses:** Responses feel conversational, not robotic
6. **Tested:** >80% test coverage for conversation components

## References

- LangGraph Documentation: https://langchain-ai.github.io/langgraph/
- LangGraph Session Management: `specs-source/references/langgraph-session-management.md`
- Research findings: `specs-source/references/RESEARCH_SUMMARY.md` (Section 4)
- Chat Interface spec: `specs/017d-chat-interface-implementation.md`
