---
title: "LangGraph Session Management with Redis"
date: 2025-10-20
authors: ["Research Sub-Agent"]
tags: ["langgraph", "session-management", "redis", "conversational-ai"]
---

# LangGraph Session Management with Redis - Explained

## What Is LangGraph?

**LangGraph** is a framework for building stateful, multi-actor applications with LLMs. It extends LangChain with:
- **Graph-based workflow orchestration**
- **Built-in state persistence** (checkpointers)
- **Cyclical graph support** (agents can loop back)
- **Human-in-the-loop** integration
- **Sub-graph composition** for complex workflows

**GitHub**: https://github.com/langchain-ai/langgraph
**Docs**: https://langchain-ai.github.io/langgraph/

## What Is Session Management?

**Session management** = maintaining conversation state across multiple user interactions.

**Without session management:**
```
User: "What's the weather?"
AI: "The weather is sunny."

User: "How about tomorrow?"
AI: "I don't know what you're referring to." ❌
```

**With session management:**
```
User: "What's the weather?"
AI: "The weather is sunny."

User: "How about tomorrow?"
AI: "Tomorrow will be partly cloudy." ✅ (remembers context)
```

## How LangGraph + Redis Provides Session Management

### Core Concept: Checkpointers

**Checkpointer** = Persistent storage backend for conversation state.

LangGraph supports multiple checkpointers:
- **MemorySaver**: In-memory (lost on restart)
- **SqliteSaver**: SQLite database (local files)
- **PostgresSaver**: PostgreSQL database
- **RedisSaver**: Redis database (recommended for production)

### Why Redis?

**Redis advantages:**
1. **Fast**: In-memory data store (<1ms reads/writes)
2. **Scalable**: Handles millions of sessions
3. **Distributed**: Multiple servers can share sessions
4. **Expiration**: Auto-delete old sessions (TTL)
5. **Persistent**: Optional disk persistence
6. **Cloud-ready**: Available in all major clouds

## How It Works

### 1. Setup Redis Connection

```python
from langgraph.checkpoint.redis import RedisSaver

# Connect to Redis
checkpointer = RedisSaver.from_conn_string("redis://localhost:6379")

# Or with authentication
checkpointer = RedisSaver.from_conn_string(
    "redis://:password@redis.example.com:6379/0"
)
```

### 2. Create LangGraph with Checkpointer

```python
from langgraph.graph import StateGraph
from typing import TypedDict

# Define conversation state
class ConversationState(TypedDict):
    messages: list[str]
    research_id: str | None
    last_hypothesis_id: str | None
    user_preferences: dict

# Create graph
graph = StateGraph(ConversationState)

# Add nodes (conversation handlers)
graph.add_node("start_research", start_research_handler)
graph.add_node("answer_question", answer_question_handler)

# Compile with checkpointer
app = graph.compile(checkpointer=checkpointer)
```

### 3. Use Sessions in Conversations

```python
async def chat(user_id: str, message: str):
    """Chat with session persistence."""

    # Configuration identifies the session
    config = {
        "configurable": {
            "thread_id": user_id  # Each user gets unique thread
        }
    }

    # Invoke graph - state automatically loaded from Redis
    result = await app.ainvoke(
        {"messages": [message]},
        config=config
    )

    # State automatically saved to Redis after execution
    return result
```

**What happens behind the scenes:**

1. **First message** (`user_id="alice"`):
   ```python
   # Redis key: langgraph:checkpoint:alice
   # Value: {"messages": ["What's the weather?"], "research_id": null, ...}
   ```

2. **Second message** (same user):
   ```python
   # LangGraph loads previous state from Redis
   previous_state = redis.get("langgraph:checkpoint:alice")
   # previous_state = {"messages": ["What's the weather?"], ...}

   # New message appended
   new_state = {
       "messages": ["What's the weather?", "How about tomorrow?"],
       ...
   }

   # Saved back to Redis
   redis.set("langgraph:checkpoint:alice", new_state)
   ```

## Real-World Example: AI Co-Scientist Chat

### State Definition

```python
class ResearchConversationState(TypedDict):
    # Short-term memory (current conversation)
    messages: list[str]
    current_intent: str | None

    # Long-term memory (research context)
    research_id: str | None
    active_hypotheses: list[str]
    last_hypothesis_id: str | None

    # User preferences (persist across sessions)
    preferred_domain: str | None
    preferred_models: list[str]
    notification_settings: dict
```

### Graph Setup

```python
from langgraph.graph import StateGraph
from langgraph.checkpoint.redis import RedisSaver

# Initialize Redis checkpointer
redis_checkpointer = RedisSaver.from_conn_string(
    "redis://localhost:6379",
    ttl=86400  # Sessions expire after 24 hours
)

# Create graph
graph = StateGraph(ResearchConversationState)

# Add conversation handlers
graph.add_node("start_research", handle_start_research)
graph.add_node("get_status", handle_get_status)
graph.add_node("answer_question", handle_answer_question)
graph.add_node("generate_hypotheses", handle_generate_hypotheses)

# Add edges (routing)
graph.add_conditional_edges(
    "route_intent",
    route_by_intent,  # Function that routes based on user intent
    {
        "start_research": "start_research",
        "get_status": "get_status",
        "answer_question": "answer_question",
        "generate_hypotheses": "generate_hypotheses"
    }
)

# Compile with checkpointer
app = graph.compile(checkpointer=redis_checkpointer)
```

### Usage in Chat Interface

```python
async def process_user_message(user_id: str, message: str):
    """Process message with full session context."""

    # Session configuration
    config = {
        "configurable": {
            "thread_id": user_id,
            "checkpoint_ns": "chat"  # Namespace for organization
        }
    }

    # LangGraph automatically:
    # 1. Loads previous state from Redis (key: langgraph:checkpoint:chat:{user_id})
    # 2. Processes message with full context
    # 3. Saves updated state back to Redis

    result = await app.ainvoke(
        {"messages": [message]},
        config=config
    )

    return result["messages"][-1]  # Return AI's response
```

### Example Conversation Flow

**Conversation 1:**
```python
# User Alice starts research
await process_user_message("alice", "Start research on liver fibrosis")
# Redis: langgraph:checkpoint:chat:alice = {
#   "messages": ["Start research on liver fibrosis", "Started res_123!"],
#   "research_id": "res_123",
#   "active_hypotheses": [],
#   ...
# }

await process_user_message("alice", "Generate 10 hypotheses")
# Redis: langgraph:checkpoint:chat:alice = {
#   "messages": [..., "Generate 10 hypotheses", "Generated 10 hypotheses!"],
#   "research_id": "res_123",  # ✅ Remembered from previous
#   "active_hypotheses": ["hyp_1", "hyp_2", ...],
#   ...
# }
```

**Conversation 2 (hours later):**
```python
# Alice returns
await process_user_message("alice", "What's the status?")
# LangGraph loads state from Redis - remembers research_id="res_123"
# Response: "Your research res_123 has 10 hypotheses, top Elo: 1432"
```

## Key Features

### 1. Thread-Scoped Memory (Short-Term)

**Within a conversation thread:**
```python
config = {"configurable": {"thread_id": "alice_conversation_1"}}

# All messages share state
await app.ainvoke({"messages": ["Message 1"]}, config)  # Saves state
await app.ainvoke({"messages": ["Message 2"]}, config)  # Loads + updates state
```

### 2. Cross-Thread Memory (Long-Term)

**Across multiple conversations:**

```python
from langgraph.store.redis import RedisStore

# Long-term memory store (separate from checkpointer)
long_term_store = RedisStore(conn=redis_client)

# Save user preference (persists across all threads)
await long_term_store.put(
    namespace=("users", "alice"),
    key="preferences",
    value={
        "preferred_domain": "biology",
        "preferred_models": ["o3", "claude-opus-4"]
    }
)

# Retrieve in any conversation
preferences = await long_term_store.get(
    namespace=("users", "alice"),
    key="preferences"
)
```

### 3. Session Expiration

```python
# Auto-delete old sessions
checkpointer = RedisSaver.from_conn_string(
    "redis://localhost:6379",
    ttl=86400  # 24 hours
)

# After 24 hours of inactivity, session deleted
```

### 4. Session History & Time Travel

```python
# Get all checkpoints for a session
history = app.get_state_history(
    config={"configurable": {"thread_id": "alice"}}
)

# Replay conversation
async for state in history:
    print(f"Checkpoint {state.metadata['step']}: {state.values}")

# Resume from specific checkpoint
result = await app.ainvoke(
    {"messages": ["New message"]},
    config={
        "configurable": {
            "thread_id": "alice",
            "checkpoint_id": "checkpoint_123"  # Resume from this point
        }
    }
)
```

## Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│                   Chat Interface                    │
│  (Terminal/Web UI receives user messages)          │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │   LangGraph App      │
           │  (Compiled Graph)    │
           └──────────┬───────────┘
                      │
        ┌─────────────┼─────────────┐
        │                           │
        ▼                           ▼
┌───────────────┐           ┌──────────────┐
│   Graph Nodes │           │ Checkpointer │
│  (Handlers)   │           │  (RedisSaver)│
└───────────────┘           └──────┬───────┘
                                   │
                                   ▼
                            ┌──────────────┐
                            │    Redis     │
                            │   Database   │
                            └──────────────┘

Storage Structure:
┌─────────────────────────────────────┐
│ Redis Key: langgraph:checkpoint:... │
│                                     │
│ Value (JSON):                       │
│ {                                   │
│   "messages": [...],                │
│   "research_id": "res_123",         │
│   "active_hypotheses": [...],       │
│   "user_preferences": {...}         │
│ }                                   │
└─────────────────────────────────────┘
```

## Benefits for AI Co-Scientist

**1. Context Continuity:**
```
User: "Start research on AML treatments"
AI: "Started res_456!"

[Hours later]

User: "What's the status?"
AI: "Your AML research (res_456) has 23 hypotheses..." ✅ Remembers!
```

**2. Multi-Turn Workflows:**
```
User: "Generate hypotheses"
AI: "Generated 20 hypotheses!"

User: "Review the top 5"
AI: "Reviewing hyp_1, hyp_2, hyp_3, hyp_4, hyp_5..." ✅ Knows which ones
```

**3. User Preferences:**
```
User: "I prefer biology domain"
[Saved to Redis]

[New session]

User: "Start research"
AI: "What domain?"
User: "Use my preference"
AI: "Using biology domain..." ✅ Remembered from previous session
```

**4. Concurrent Users:**
```
Alice's session: Redis key langgraph:checkpoint:alice
Bob's session: Redis key langgraph:checkpoint:bob

Isolated - no cross-contamination
```

## Comparison: With vs Without Session Management

### Without Redis (Stateless):

```python
# Every message is isolated
def chat(message: str):
    # No memory of previous messages
    response = llm.invoke(message)
    return response

# Problem:
chat("Start research on X")  # → res_123 created
chat("What's the status?")   # → "Status of what?" ❌
```

### With Redis (Stateful):

```python
# State preserved across messages
async def chat(user_id: str, message: str):
    config = {"configurable": {"thread_id": user_id}}

    # Automatically loads previous state
    result = await app.ainvoke({"messages": [message]}, config)
    # Automatically saves updated state

    return result

# Works:
await chat("alice", "Start research on X")  # → res_123 saved
await chat("alice", "What's the status?")   # → Loads res_123 from Redis ✅
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install langgraph langchain-redis
```

### 2. Start Redis (Local Development)

```bash
# Docker
docker run -d -p 6379:6379 redis:latest

# Or macOS
brew install redis
brew services start redis

# Or Linux
sudo apt install redis-server
sudo systemctl start redis
```

### 3. Configure Redis Connection

```python
import os
from langgraph.checkpoint.redis import RedisSaver

# Local development
REDIS_URL = "redis://localhost:6379"

# Production (with auth)
REDIS_URL = os.getenv("REDIS_URL", "redis://:password@prod-redis:6379/0")

checkpointer = RedisSaver.from_conn_string(REDIS_URL)
```

### 4. Create Graph with Checkpointer

```python
from langgraph.graph import StateGraph

graph = StateGraph(MyState)
# ... add nodes and edges ...

# Compile with Redis checkpointer
app = graph.compile(checkpointer=checkpointer)
```

### 5. Use in Application

```python
async def handle_message(user_id: str, message: str):
    config = {"configurable": {"thread_id": user_id}}
    result = await app.ainvoke({"messages": [message]}, config)
    return result
```

## Summary

**"LangGraph session management with Redis"** means:

1. **LangGraph** = Framework for building stateful AI applications
2. **Session management** = Remembering conversation context across messages
3. **Redis** = Fast, persistent storage for session state
4. **RedisSaver** = LangGraph checkpointer that saves state to Redis

**Key benefit:** Users can have natural, continuous conversations without repeating context.

**Real example:**
```
Without Redis:
User: "Start research"
AI: "Started!"
User: "Add 10 hypotheses"
AI: "Add to what research?" ❌

With Redis:
User: "Start research"
AI: "Started res_123!"
User: "Add 10 hypotheses"
AI: "Adding to res_123..." ✅ Remembers context
```

**For AI Co-Scientist:** Enables users to have multi-turn conversations about their research without constantly re-specifying research IDs, hypotheses, preferences, etc.

## Resources

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [LangGraph Redis](https://langchain-ai.github.io/langgraph/how-tos/persistence_redis/)
- [Redis Quick Start](https://redis.io/docs/getting-started/)
- [Session Management Guide](https://langchain-ai.github.io/langgraph/concepts/memory/)
