# Specification 017d: Chat Interface Implementation

**Status:** Draft
**Version:** 1.0
**Last Updated:** 2025-10-21
**Dependencies:** 017-natural-language-interface.md, 031-conversational-ai-architecture.md

## Overview

This specification defines the implementation of an interactive chat interface for AI Co-Scientist using the Textual framework. The interface provides a split-screen design with conversational chat on the left and transparent agent activity logs on the right, enabling natural scientist-AI interaction while maintaining full transparency into agent reasoning.

## Motivation

**Current Limitation:** AI Co-Scientist requires CLI commands and structured flags for interaction:
```bash
aicoscientist research start "liver fibrosis" --hypotheses 10
aicoscientist hypothesis review hyp_abc123
aicoscientist research status res_456
```

This creates barriers for scientists unfamiliar with command-line interfaces.

**Solution:** Natural language chat interface:
```
User: Find treatments for liver fibrosis
AI: I've started research res_abc123! Generating hypotheses...

User: What's the status?
AI: Your research has 47 hypotheses. Top ranked: "Target KDM4A..."

User: Tell me more about KDM4A
AI: KDM4A is a histone demethylase implicated in...
```

**Transparency Requirement:** Scientists need to see what agents are doing behind the scenes to build trust. Split-screen design addresses this:
- Left pane: Clean chat with final answers
- Right pane: Collapsible agent activity logs showing reasoning

## Architecture

### Dual-Mode Interface

**Terminal Mode (Primary):**
- Rich TUI using Textual framework
- Split-screen layout
- Real-time updates
- Keyboard shortcuts
- Works in SSH sessions

**Web Mode (Optional):**
- Same Textual app served via browser (`textual serve`)
- Accessible via http://localhost:8000
- No separate web framework needed
- Fallback for limited terminal environments

### Technology Stack

**Framework:** Textual v0.41+
- **Why Textual:**
  - Pure Python (no JavaScript)
  - Dual mode: terminal + browser
  - Rich widgets (split panes, scrolling, input)
  - Real-time updates with reactive bindings
  - Excellent documentation and examples

**Communication:** Server-Sent Events (SSE)
- Real-time agent activity streaming
- Unidirectional server → client push
- Native browser EventSource support
- Lightweight compared to WebSockets

**Session Management:** LangGraph + Redis
- Persistent conversation context
- User-specific thread IDs
- Cross-session memory
- See: spec 031-conversational-ai-architecture.md

## User Interface Design

### Split-Screen Layout

```
┌─────────────────────────────────────────────────────────────────┐
│  AI Co-Scientist - Chat Interface          [Terminal] [Web] [?] │
├──────────────────────────────┬──────────────────────────────────┤
│  Chat: Conversation          │  Agent Activity (Transparency)   │
│  (60% width)                 │  (40% width, collapsible)        │
├──────────────────────────────┼──────────────────────────────────┤
│                              │                                  │
│  > Find treatments for       │  ▼ GenerationAgent               │
│    liver fibrosis            │    [10:23:45] Searching          │
│                              │    literature...                 │
│  I've started research       │    [10:23:47] Found 47 papers    │
│  res_abc123! Generating      │    [10:23:50] Creating           │
│  hypotheses now...           │    hypothesis #1                 │
│                              │    [10:23:52] Hypothesis         │
│  ─────────────────────       │    created: hyp_def456           │
│                              │                                  │
│  > What's the top            │  ▼ RankingAgent                  │
│    hypothesis?               │    [10:24:10] Running            │
│                              │    tournament...                 │
│  The top hypothesis is       │    [10:24:12] Match 1/10         │
│  "Target KDM4A histone       │    [10:24:14] Winner: hyp_def456 │
│  demethylase..."             │    [10:24:15] Elo: 1432          │
│  (Elo: 1432)                 │                                  │
│                              │  ─ Collapsed Agents ─            │
│  > Tell me more              │  ▶ ReflectionAgent (3 reviews)   │
│                              │  ▶ EvolutionAgent (idle)         │
│  KDM4A is a JmjC-domain      │  ▶ ProximityAgent (idle)         │
│  containing histone          │                                  │
│  demethylase that removes    │                                  │
│  methyl groups from H3K9me3  │                                  │
│  and H3K36me3...             │                                  │
│                              │                                  │
├──────────────────────────────┴──────────────────────────────────┤
│  > Type your message... [Ctrl+C: Quit] [Ctrl+T: Toggle Debug]   │
└──────────────────────────────────────────────────────────────────┘
```

### Layout Specifications

**Header (Fixed):**
- Application title
- Mode indicator (Terminal/Web)
- Help button
- Exit button

**Chat Pane (Left, 60%):**
- Scrollable message history
- User messages styled distinctly
- AI responses with markdown rendering
- Timestamp indicators
- Loading indicators for in-progress responses

**Agent Activity Pane (Right, 40%):**
- Collapsible by agent
- Real-time activity log
- Color-coded by agent type
- Timestamps on each log entry
- Filterable by agent or log level
- Toggle visibility (Ctrl+T)

**Input Bar (Fixed Bottom):**
- Text input with autocomplete
- Send button
- Keyboard shortcuts shown
- Character count (optional)

### Color Scheme

**Chat Pane:**
- User messages: Light blue background (#E3F2FD)
- AI messages: White/light gray background
- System messages: Yellow tint (#FFF9C4)
- Error messages: Red tint (#FFEBEE)

**Agent Activity Pane:**
- GenerationAgent: Green (#4CAF50)
- ReflectionAgent: Blue (#2196F3)
- RankingAgent: Purple (#9C27B0)
- EvolutionAgent: Orange (#FF9800)
- ProximityAgent: Teal (#009688)
- MetaReviewAgent: Indigo (#3F51B5)
- SupervisorAgent: Red (#F44336)

## Component Architecture

### Main Application Structure

**File:** `src/chat/app.py`

```python
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.widgets import Header, Footer, Input, Static, Label
from textual.binding import Binding
from textual.reactive import reactive

from src.chat.widgets import ChatMessages, AgentActivityLog
from src.chat.session import ChatSession
from src.chat.agent_stream import AgentActivityStream


class AICoscientistChat(App):
    """Main chat interface for AI Co-Scientist."""

    CSS_PATH = "chat.css"
    BINDINGS = [
        Binding("ctrl+c", "quit", "Quit"),
        Binding("ctrl+t", "toggle_debug", "Toggle Debug"),
        Binding("ctrl+l", "clear_chat", "Clear Chat"),
        ("ctrl+n", "new_session", "New Session"),
    ]

    # Reactive state
    show_debug = reactive(True)
    user_id = reactive("")
    current_session_id = reactive("")

    def __init__(self, user_id: str):
        super().__init__()
        self.user_id = user_id
        self.session = None
        self.activity_stream = None

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()

        # Main split-screen layout
        with Horizontal(id="main-container"):
            # Left: Chat pane (60%)
            with VerticalScroll(id="chat-pane", classes="pane"):
                yield ChatMessages(id="chat-messages")

            # Right: Agent activity pane (40%)
            with VerticalScroll(id="debug-pane", classes="pane"):
                yield AgentActivityLog(id="agent-activity")

        # Bottom: Input bar
        with Horizontal(id="input-container"):
            yield Input(
                placeholder="Type your message...",
                id="message-input"
            )

        yield Footer()

    async def on_mount(self) -> None:
        """Initialize session when app starts."""
        # Initialize chat session with LangGraph
        self.session = ChatSession(user_id=self.user_id)
        await self.session.initialize()

        # Start agent activity stream
        self.activity_stream = AgentActivityStream(
            user_id=self.user_id,
            callback=self.on_agent_activity
        )
        await self.activity_stream.start()

        # Load conversation history
        await self.load_history()

        # Focus input
        self.query_one("#message-input").focus()

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle user message submission."""
        message = event.value.strip()
        if not message:
            return

        # Clear input
        event.input.value = ""

        # Add user message to chat
        chat_widget = self.query_one("#chat-messages", ChatMessages)
        await chat_widget.add_user_message(message)

        # Show loading indicator
        await chat_widget.add_loading_indicator()

        # Process message through session
        try:
            response = await self.session.send_message(message)

            # Remove loading indicator
            await chat_widget.remove_loading_indicator()

            # Add AI response
            await chat_widget.add_ai_message(response)

        except Exception as e:
            await chat_widget.remove_loading_indicator()
            await chat_widget.add_error_message(f"Error: {str(e)}")

    def on_agent_activity(self, activity: dict) -> None:
        """Handle agent activity event from stream."""
        activity_widget = self.query_one("#agent-activity", AgentActivityLog)
        activity_widget.add_activity(
            agent=activity["agent"],
            message=activity["message"],
            timestamp=activity["timestamp"],
            level=activity.get("level", "info")
        )

    def action_toggle_debug(self) -> None:
        """Toggle agent activity pane visibility."""
        self.show_debug = not self.show_debug
        debug_pane = self.query_one("#debug-pane")
        debug_pane.display = self.show_debug

    def action_clear_chat(self) -> None:
        """Clear chat history."""
        chat_widget = self.query_one("#chat-messages", ChatMessages)
        chat_widget.clear()

    async def action_new_session(self) -> None:
        """Start new conversation session."""
        # End current session
        await self.session.end()

        # Create new session
        self.session = ChatSession(user_id=self.user_id)
        await self.session.initialize()

        # Clear chat
        self.action_clear_chat()

        # Notify user
        chat_widget = self.query_one("#chat-messages", ChatMessages)
        await chat_widget.add_system_message("New session started")

    async def load_history(self) -> None:
        """Load conversation history from session."""
        history = await self.session.get_history()

        chat_widget = self.query_one("#chat-messages", ChatMessages)
        for entry in history:
            if entry["role"] == "user":
                await chat_widget.add_user_message(entry["content"])
            elif entry["role"] == "assistant":
                await chat_widget.add_ai_message(entry["content"])
            elif entry["role"] == "system":
                await chat_widget.add_system_message(entry["content"])
```

### Chat Messages Widget

**File:** `src/chat/widgets/chat_messages.py`

```python
from textual.widgets import Static
from textual.containers import VerticalScroll
from rich.markdown import Markdown
from datetime import datetime


class ChatMessage(Static):
    """Individual chat message widget."""

    def __init__(self, content: str, role: str, timestamp: datetime = None):
        super().__init__()
        self.content = content
        self.role = role
        self.timestamp = timestamp or datetime.now()

    def render(self) -> Markdown | str:
        """Render message with markdown support."""
        if self.role == "assistant":
            # Render AI messages as markdown
            return Markdown(self.content)
        else:
            # Plain text for user messages
            return self.content


class ChatMessages(VerticalScroll):
    """Container for chat message history."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.messages = []

    async def add_user_message(self, content: str) -> None:
        """Add user message to chat."""
        msg = ChatMessage(content=content, role="user")
        msg.add_class("user-message")
        await self.mount(msg)
        self.messages.append(msg)
        self.scroll_end(animate=True)

    async def add_ai_message(self, content: str) -> None:
        """Add AI response to chat."""
        msg = ChatMessage(content=content, role="assistant")
        msg.add_class("ai-message")
        await self.mount(msg)
        self.messages.append(msg)
        self.scroll_end(animate=True)

    async def add_system_message(self, content: str) -> None:
        """Add system message to chat."""
        msg = ChatMessage(content=content, role="system")
        msg.add_class("system-message")
        await self.mount(msg)
        self.messages.append(msg)
        self.scroll_end(animate=True)

    async def add_error_message(self, content: str) -> None:
        """Add error message to chat."""
        msg = ChatMessage(content=content, role="error")
        msg.add_class("error-message")
        await self.mount(msg)
        self.messages.append(msg)
        self.scroll_end(animate=True)

    async def add_loading_indicator(self) -> None:
        """Show loading indicator."""
        loading = Static("Thinking...", id="loading-indicator")
        loading.add_class("loading")
        await self.mount(loading)
        self.scroll_end(animate=True)

    async def remove_loading_indicator(self) -> None:
        """Remove loading indicator."""
        try:
            loading = self.query_one("#loading-indicator")
            await loading.remove()
        except:
            pass

    def clear(self) -> None:
        """Clear all messages."""
        for msg in self.messages:
            msg.remove()
        self.messages = []
```

### Agent Activity Log Widget

**File:** `src/chat/widgets/agent_activity.py`

```python
from textual.widgets import Static, Collapsible
from textual.containers import Vertical
from datetime import datetime


class AgentSection(Collapsible):
    """Collapsible section for individual agent activity."""

    def __init__(self, agent_name: str, agent_color: str):
        super().__init__(title=agent_name, collapsed=False)
        self.agent_name = agent_name
        self.agent_color = agent_color
        self.activity_count = 0

    async def add_activity(self, message: str, timestamp: datetime, level: str = "info"):
        """Add activity log entry."""
        self.activity_count += 1

        # Format timestamp
        time_str = timestamp.strftime("%H:%M:%S")

        # Create log entry
        entry = Static(f"[{time_str}] {message}")
        entry.add_class(f"log-{level}")

        await self.mount(entry)

        # Update title with count
        self.title = f"{self.agent_name} ({self.activity_count} activities)"


class AgentActivityLog(Vertical):
    """Container for agent activity logs."""

    AGENT_COLORS = {
        "GenerationAgent": "green",
        "ReflectionAgent": "blue",
        "RankingAgent": "purple",
        "EvolutionAgent": "orange",
        "ProximityAgent": "teal",
        "MetaReviewAgent": "indigo",
        "SupervisorAgent": "red"
    }

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.agent_sections = {}

    def add_activity(
        self,
        agent: str,
        message: str,
        timestamp: datetime,
        level: str = "info"
    ) -> None:
        """Add activity log for specific agent."""

        # Create agent section if doesn't exist
        if agent not in self.agent_sections:
            color = self.AGENT_COLORS.get(agent, "white")
            section = AgentSection(agent_name=agent, agent_color=color)
            self.agent_sections[agent] = section
            self.mount(section)

        # Add activity to agent section
        section = self.agent_sections[agent]
        section.add_activity(message=message, timestamp=timestamp, level=level)

    def clear(self) -> None:
        """Clear all activity logs."""
        for section in self.agent_sections.values():
            section.remove()
        self.agent_sections = {}
```

### Chat Session (LangGraph Integration)

**File:** `src/chat/session.py`

```python
from typing import List, Dict, Any
from langgraph.graph import StateGraph
from langgraph.checkpoint.redis import RedisSaver
from src.chat.intent_router import IntentRouter
from src.agents.supervisor import SupervisorAgent


class ChatSession:
    """Manages conversation session with LangGraph."""

    def __init__(self, user_id: str, redis_url: str = "redis://localhost:6379"):
        self.user_id = user_id
        self.thread_id = f"chat_{user_id}"
        self.redis_url = redis_url

        self.checkpointer = None
        self.graph = None
        self.intent_router = None

    async def initialize(self) -> None:
        """Initialize LangGraph session with Redis."""

        # Create Redis checkpointer
        self.checkpointer = RedisSaver.from_conn_string(self.redis_url)

        # Create intent router
        self.intent_router = IntentRouter()

        # Create conversational graph
        self.graph = self._create_graph()

    def _create_graph(self) -> StateGraph:
        """Create LangGraph for conversation routing."""

        from typing import TypedDict

        # Define conversation state
        class ConversationState(TypedDict):
            messages: List[str]
            research_id: str | None
            current_intent: str | None
            last_hypothesis_id: str | None

        # Create graph
        graph = StateGraph(ConversationState)

        # Add nodes for different intents
        graph.add_node("start_research", self._handle_start_research)
        graph.add_node("get_status", self._handle_get_status)
        graph.add_node("review_hypothesis", self._handle_review_hypothesis)
        graph.add_node("generate_hypotheses", self._handle_generate_hypotheses)
        graph.add_node("ask_question", self._handle_ask_question)

        # Add conditional routing based on intent
        graph.add_conditional_edges(
            "route_intent",
            self._route_by_intent,
            {
                "start_research": "start_research",
                "get_status": "get_status",
                "review_hypothesis": "review_hypothesis",
                "generate_hypotheses": "generate_hypotheses",
                "ask_question": "ask_question"
            }
        )

        # Compile with checkpointer
        return graph.compile(checkpointer=self.checkpointer)

    async def send_message(self, message: str) -> str:
        """
        Send user message and get AI response.

        Process:
        1. Classify intent
        2. Route to appropriate handler
        3. Execute via LangGraph
        4. Return response
        """

        # Configuration for session
        config = {
            "configurable": {
                "thread_id": self.thread_id,
                "checkpoint_ns": "chat"
            }
        }

        # Invoke graph with message
        result = await self.graph.ainvoke(
            {"messages": [message]},
            config=config
        )

        # Return last message (AI response)
        return result["messages"][-1]

    async def _route_by_intent(self, state: dict) -> str:
        """Route message to appropriate handler based on intent."""
        message = state["messages"][-1]

        # Classify intent
        intent = await self.intent_router.classify(
            message=message,
            context=state
        )

        return intent

    async def _handle_start_research(self, state: dict) -> dict:
        """Handle starting new research."""
        # Implementation delegates to SupervisorAgent
        pass

    async def _handle_get_status(self, state: dict) -> dict:
        """Handle status query."""
        # Implementation retrieves from ContextMemory
        pass

    async def _handle_review_hypothesis(self, state: dict) -> dict:
        """Handle hypothesis review request."""
        # Implementation delegates to ReflectionAgent
        pass

    async def _handle_generate_hypotheses(self, state: dict) -> dict:
        """Handle hypothesis generation request."""
        # Implementation delegates to GenerationAgent
        pass

    async def _handle_ask_question(self, state: dict) -> dict:
        """Handle general question."""
        # Implementation uses QA agent
        pass

    async def get_history(self) -> List[Dict[str, Any]]:
        """Retrieve conversation history from Redis."""
        config = {
            "configurable": {
                "thread_id": self.thread_id,
                "checkpoint_ns": "chat"
            }
        }

        # Get state history
        history = self.graph.get_state_history(config=config)

        messages = []
        async for state in history:
            for msg in state.values.get("messages", []):
                messages.append(msg)

        return messages

    async def end(self) -> None:
        """End session and cleanup."""
        if self.checkpointer:
            await self.checkpointer.close()
```

### Agent Activity Stream

**File:** `src/chat/agent_stream.py`

```python
import asyncio
from typing import Callable, Dict, Any
from datetime import datetime
from src.core.context_memory import ContextMemory


class AgentActivityStream:
    """Streams agent activity in real-time for chat interface."""

    def __init__(self, user_id: str, callback: Callable):
        self.user_id = user_id
        self.callback = callback
        self.context_memory = ContextMemory()
        self.running = False
        self.last_check = datetime.now()

    async def start(self) -> None:
        """Start streaming agent activity."""
        self.running = True
        asyncio.create_task(self._poll_activity())

    async def stop(self) -> None:
        """Stop streaming."""
        self.running = False

    async def _poll_activity(self) -> None:
        """Poll for new agent activity."""
        while self.running:
            # Check for new activity since last check
            activities = await self.context_memory.get_agent_activities(
                user_id=self.user_id,
                since=self.last_check
            )

            # Send each activity to callback
            for activity in activities:
                self.callback(activity)

            # Update last check time
            self.last_check = datetime.now()

            # Wait before next poll
            await asyncio.sleep(0.5)  # Poll every 500ms
```

## Styling (CSS)

**File:** `src/chat/chat.css`

```css
#main-container {
    height: 1fr;
}

#chat-pane {
    width: 60%;
    border-right: solid $accent;
    padding: 1;
}

#debug-pane {
    width: 40%;
    padding: 1;
    background: $surface;
}

#input-container {
    height: 3;
    background: $panel;
    padding: 1;
}

#message-input {
    width: 1fr;
}

/* Chat message styling */
.user-message {
    background: $primary;
    color: $text;
    padding: 1;
    margin: 1;
    border-radius: 5;
}

.ai-message {
    background: $surface;
    padding: 1;
    margin: 1;
    border-radius: 5;
}

.system-message {
    background: $warning;
    padding: 1;
    margin: 1;
    border-radius: 5;
}

.error-message {
    background: $error;
    color: white;
    padding: 1;
    margin: 1;
    border-radius: 5;
}

.loading {
    color: $accent;
    text-style: italic;
}

/* Agent activity styling */
.log-info {
    color: $text;
}

.log-warning {
    color: $warning;
}

.log-error {
    color: $error;
}

.log-success {
    color: $success;
}
```

## CLI Integration

**File:** `src/cli.py`

Add chat command:

```python
@cli.command()
@click.option("--user-id", default="default", help="User identifier for session")
@click.option("--web", is_flag=True, help="Launch in web mode")
def chat(user_id: str, web: bool):
    """Start interactive chat interface."""

    if web:
        # Launch in web mode
        from textual.pilot import Pilot
        from src.chat.app import AICoscientistChat

        app = AICoscientistChat(user_id=user_id)
        print(f"Starting web interface at http://localhost:8000")
        print(f"User session: {user_id}")

        # Serve via Textual's built-in server
        app.run_web(port=8000)
    else:
        # Launch in terminal mode
        from src.chat.app import AICoscientistChat

        app = AICoscientistChat(user_id=user_id)
        app.run()
```

**Usage:**
```bash
# Terminal mode
aicoscientist chat

# Web mode
aicoscientist chat --web

# With specific user
aicoscientist chat --user-id alice
```

## Testing Requirements

### Unit Tests

**File:** `tests/unit/test_chat_widgets.py`

```python
import pytest
from src.chat.widgets.chat_messages import ChatMessages, ChatMessage
from src.chat.widgets.agent_activity import AgentActivityLog


@pytest.mark.asyncio
async def test_chat_messages_add_user():
    """Test adding user message."""
    widget = ChatMessages()

    await widget.add_user_message("Hello!")

    assert len(widget.messages) == 1
    assert widget.messages[0].role == "user"
    assert widget.messages[0].content == "Hello!"


@pytest.mark.asyncio
async def test_chat_messages_add_ai():
    """Test adding AI message."""
    widget = ChatMessages()

    await widget.add_ai_message("Hi there!")

    assert len(widget.messages) == 1
    assert widget.messages[0].role == "assistant"


@pytest.mark.asyncio
async def test_agent_activity_log():
    """Test agent activity logging."""
    widget = AgentActivityLog()

    widget.add_activity(
        agent="GenerationAgent",
        message="Creating hypothesis",
        timestamp=datetime.now(),
        level="info"
    )

    assert "GenerationAgent" in widget.agent_sections
    assert widget.agent_sections["GenerationAgent"].activity_count == 1
```

### Integration Tests

**File:** `tests/integration/test_chat_interface.py`

```python
import pytest
from src.chat.app import AICoscientistChat
from src.chat.session import ChatSession


@pytest.mark.asyncio
async def test_chat_session_initialization():
    """Test chat session initializes properly."""
    session = ChatSession(user_id="test_user")
    await session.initialize()

    assert session.checkpointer is not None
    assert session.graph is not None
    assert session.intent_router is not None


@pytest.mark.asyncio
async def test_send_message_and_route():
    """Test message routing through session."""
    session = ChatSession(user_id="test_user")
    await session.initialize()

    response = await session.send_message("Start research on liver fibrosis")

    assert response
    assert "research" in response.lower() or "started" in response.lower()


@pytest.mark.asyncio
async def test_conversation_persistence():
    """Test conversation is persisted across sessions."""

    # Session 1: Send message
    session1 = ChatSession(user_id="test_user")
    await session1.initialize()
    await session1.send_message("Start research on aging")
    await session1.end()

    # Session 2: Resume and check context
    session2 = ChatSession(user_id="test_user")
    await session2.initialize()

    history = await session2.get_history()

    assert len(history) > 0
    assert any("aging" in msg.get("content", "").lower() for msg in history)
```

## Implementation Phases

### Phase 1: Core Interface (3 weeks)

Tasks:
1. Setup Textual project structure
2. Implement basic split-screen layout
3. Create ChatMessages widget with markdown support
4. Create AgentActivityLog widget with collapsible sections
5. Implement input handling and message display
6. Add keyboard shortcuts and bindings
7. Write unit tests for widgets
8. Test in terminal mode

### Phase 2: Session Management (2 weeks)

Tasks:
1. Implement ChatSession with LangGraph integration
2. Setup Redis checkpointer for persistence
3. Implement conversation history loading
4. Add session management (new/end/resume)
5. Write tests for session persistence
6. Test multi-user scenarios

### Phase 3: Agent Streaming (1 week)

Tasks:
1. Implement AgentActivityStream
2. Connect to ContextMemory for activity logs
3. Add real-time updates to UI
4. Implement filtering and log levels
5. Add toggle for debug pane visibility
6. Test streaming performance

### Phase 4: Polish & Web Mode (1 week)

Tasks:
1. Refine CSS styling
2. Add loading indicators and animations
3. Implement web mode via `textual serve`
4. Add error handling and recovery
5. Write integration tests
6. Create user documentation

## Success Criteria

1. **Usability:** Scientists can interact naturally without CLI knowledge
2. **Transparency:** Agent activity visible in real-time on right pane
3. **Performance:** <100ms latency for message display
4. **Persistence:** Conversations resume correctly across sessions
5. **Dual Mode:** Works in both terminal and browser
6. **Responsive:** UI updates in real-time as agents work
7. **Tested:** >80% test coverage for chat components

## Settings and Configuration UI

### Model Selection Interface

**Requirement:** Enable users to select AI models for research through the chat interface settings.

**Location:** Settings panel accessible via keyboard shortcut (Ctrl+S) or command (":settings").

**UI Components:**

1. **Global Model Selector**
   - Dropdown showing all available models from Argo Gateway
   - Displays: model name, series, context window, capabilities
   - Default: gpt5 (matches backend default)
   - Persists to CLI configuration file

2. **Agent-Specific Model Overrides** (Advanced Section)
   - Expandable table showing all agents
   - Per-agent model dropdown
   - "Use Global" option to clear override
   - Visual indicator when agent uses override

3. **Model Information Panel**
   - When model selected, shows:
     - Full model name and series
     - Context window size
     - Capabilities (reasoning, creativity, speed)
     - Estimated cost per 1K tokens
     - Recommended use cases

**Implementation:**

```python
class SettingsPanel(Static):
    """Settings panel with model selection."""

    def __init__(self):
        super().__init__()
        self.config = CLIConfig.load()
        self.model_config = ModelConfig()
        self.available_models = []

    async def on_mount(self):
        """Load available models from Argo Gateway."""
        discovery = ModelDiscovery()
        self.available_models = await discovery.list_models()

    def compose(self) -> ComposeResult:
        """Create settings UI."""
        yield Label("⚙ Settings", classes="header")

        # Global model section
        with Container(classes="section"):
            yield Label("Global Model", classes="label")
            yield Select(
                options=[(m.name, m.id) for m in self.available_models],
                value=self.config.llm.default_model,
                id="global-model"
            )
            yield Static(id="model-info")  # Shows details

        # Agent overrides section (collapsible)
        with Collapsible("Agent-Specific Models (Advanced)", collapsed=True):
            for agent in ["supervisor", "generation", "reflection",
                         "ranking", "evolution", "proximity", "meta_review"]:
                with Horizontal(classes="agent-row"):
                    yield Label(f"{agent.title()}Agent", classes="agent-name")
                    yield Select(
                        options=[("Use Global", None)] +
                               [(m.name, m.id) for m in self.available_models],
                        value=self.model_config.get_model_for_agent(agent),
                        id=f"agent-model-{agent}"
                    )

        # Action buttons
        with Horizontal(classes="actions"):
            yield Button("Save", variant="primary", id="save-settings")
            yield Button("Cancel", id="cancel-settings")

    async def on_select_changed(self, event: Select.Changed):
        """Handle model selection change."""
        if event.select.id == "global-model":
            # Update info panel
            model_id = event.value
            model = next(m for m in self.available_models if m.id == model_id)
            info = self.query_one("#model-info")
            info.update(self._format_model_info(model))

    async def on_button_pressed(self, event: Button.Pressed):
        """Handle save/cancel."""
        if event.button.id == "save-settings":
            await self._save_settings()
            self.app.pop_screen()
        elif event.button.id == "cancel-settings":
            self.app.pop_screen()

    async def _save_settings(self):
        """Save model configuration to .env and config.yaml."""
        # Update global model
        global_select = self.query_one("#global-model")
        self.config.llm.default_model = global_select.value
        self.config.save()

        # Update .env for agent overrides
        env_updates = {}
        for agent in ["supervisor", "generation", "reflection",
                     "ranking", "evolution", "proximity", "meta_review"]:
            agent_select = self.query_one(f"#agent-model-{agent}")
            if agent_select.value:
                env_updates[f"{agent.upper()}_MODEL"] = agent_select.value

        # Write to .env
        update_env_file(env_updates)

        # Show confirmation
        self.app.notify("Settings saved successfully", severity="information")
```

**Keyboard Bindings:**

```python
# In AICoscientistChat class
BINDINGS = [
    # ... existing bindings ...
    Binding("ctrl+s", "show_settings", "Settings"),
]

def action_show_settings(self) -> None:
    """Show settings panel."""
    self.push_screen(SettingsPanel())
```

**Integration with Phase 16b Model Commands:**

The settings UI uses the same backend infrastructure as CLI model commands:
- `ModelDiscovery` class for fetching available models
- `ModelConfig` for current configuration
- `.env` file updates for agent overrides
- `CLIConfig` for global default persistence

**User Flow:**

1. User presses Ctrl+S or types ":settings" in chat
2. Settings panel slides in from right
3. User sees current global model (e.g., "gpt5")
4. User clicks dropdown, sees all models with descriptions
5. User selects new model (e.g., "claudeopus4")
6. Info panel updates showing Claude's capabilities
7. (Optional) User expands "Advanced" section
8. (Optional) User overrides specific agents (e.g., "ranking → gpto3mini")
9. User clicks "Save"
10. Settings persist to config.yaml and .env
11. Panel closes, chat resumes with new model selection
12. Future research uses new model configuration

**Visual Design:**

```
┌─────────────────────────────────────────────────────┐
│  ⚙ Settings                                    [X]  │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Global Model                                       │
│  ┌─────────────────────────────────────────────┐   │
│  │ gpt5                                       ▼│   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  ╔═══════════════════════════════════════════╗     │
│  ║ GPT-5 (OpenAI)                            ║     │
│  ║ Context: 200K tokens                      ║     │
│  ║ Capabilities: Advanced reasoning, coding  ║     │
│  ║ Cost: ~$10/1M tokens                      ║     │
│  ║ Best for: Complex scientific reasoning    ║     │
│  ╚═══════════════════════════════════════════╝     │
│                                                     │
│  ▶ Agent-Specific Models (Advanced)                │
│                                                     │
│  ┌────────────────────────────────────────────┐    │
│  │ [Save]                         [Cancel]    │    │
│  └────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

**Testing Requirements:**

```python
# tests/unit/test_chat_settings.py
@pytest.mark.asyncio
async def test_settings_panel_displays_models():
    """Test settings panel shows available models."""
    panel = SettingsPanel()
    await panel.on_mount()

    assert len(panel.available_models) > 0
    assert any(m.id == "gpt5" for m in panel.available_models)

@pytest.mark.asyncio
async def test_settings_save_updates_config():
    """Test saving settings updates configuration files."""
    panel = SettingsPanel()
    await panel.on_mount()

    # Change global model
    global_select = panel.query_one("#global-model")
    global_select.value = "claudeopus4"

    # Save
    await panel._save_settings()

    # Verify config updated
    config = CLIConfig.load()
    assert config.llm.default_model == "claudeopus4"

@pytest.mark.asyncio
async def test_agent_override_persists_to_env():
    """Test agent-specific model saves to .env."""
    panel = SettingsPanel()
    await panel.on_mount()

    # Set ranking agent override
    ranking_select = panel.query_one("#agent-model-ranking")
    ranking_select.value = "gpto3mini"

    # Save
    await panel._save_settings()

    # Verify .env updated
    env = load_env_file()
    assert env["RANKING_MODEL"] == "gpto3mini"
```

**Phase 22 Enhancement Tasks:**

Add to Phase 22 implementation plan:
- [ ] Create src/chat/widgets/settings_panel.py
- [ ] Implement SettingsPanel widget with model selection
- [ ] Add Ctrl+S keyboard binding for settings
- [ ] Integrate ModelDiscovery for dynamic model list
- [ ] Implement model info panel with rich formatting
- [ ] Add agent-specific model override UI
- [ ] Implement settings persistence (config.yaml + .env)
- [ ] Write tests for settings panel functionality
- [ ] Add settings command to chat interface (":settings")

## Open Questions

1. Should we implement voice input for accessibility?
2. How to handle very long agent activity logs (memory limits)?
3. Should chat history have export functionality?
4. How to show progress for long-running operations (multi-hour research)?
5. Should we support multiple concurrent chats in tab UI?
6. Should model selection be per-research-project or global?
7. Should we show real-time cost estimates based on selected models?

## References

- Textual Documentation: https://textual.textualize.io/
- Textual Examples: https://github.com/Textualize/textual/tree/main/examples
- Elia (ChatGPT TUI): https://github.com/darrenburns/elia
- oterm (Ollama TUI): https://github.com/ggozad/oterm
- LangGraph Session Management: `specs-source/references/langgraph-session-management.md`
- Research findings: `specs-source/references/RESEARCH_SUMMARY.md` (Section 2)
