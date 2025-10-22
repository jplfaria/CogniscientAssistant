---
title: "Gap Research Summary: Implementation References and Recommendations"
date: 2025-10-20
authors: ["Claude (Sonnet 4.5) - 4 parallel research agents"]
tags: ["research-summary", "implementation-references", "gap-analysis"]
status: "completed"
confidence: "high"
---

# Gap Research Summary: Implementation References and Recommendations

This document consolidates findings from 4 parallel research agents investigating missing features in the AI Co-Scientist implementation.

---

## 1. Scientific Web Search Integration 🔍

### Primary Recommendation: **Semantic Scholar API**

**Why Semantic Scholar:**
- **AI-powered relevance ranking** built-in
- **Free tier: 5,000 requests/5 minutes** (sufficient for research use)
- **Rich metadata**: citations, influential papers, TL;DR summaries
- **GraphQL API** for precise queries
- **No authentication required** for basic use

**API Endpoint:**
```python
https://api.semanticscholar.org/graph/v1/paper/search
```

**Example Integration:**
```python
import httpx

async def search_papers(query: str, limit: int = 10):
    """Search Semantic Scholar for relevant papers."""
    params = {
        "query": query,
        "limit": limit,
        "fields": "title,authors,abstract,year,citationCount,influentialCitationCount,tldr"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.semanticscholar.org/graph/v1/paper/search",
            params=params
        )
        return response.json()["data"]
```

### Secondary APIs for Multi-Source Search:

**arXiv API** (for preprints, especially CS/ML):
- Base URL: `http://export.arxiv.org/api/query`
- No rate limits (but be respectful)
- XML response format (easy to parse)
- Great for cutting-edge research

**PubMed E-utilities** (for biomedical):
- Base URL: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`
- Free, no API key for < 3 requests/second
- Comprehensive biomedical coverage
- MeSH terms for precise queries

### Reference Implementation: PaperQA2

**GitHub:** https://github.com/Future-House/paper-qa
**What it does:** RAG for scientific papers with citations
**Key patterns:**
```python
# 1. Search multiple sources
papers = await search_semantic_scholar(query)
papers += await search_arxiv(query)

# 2. Rank by relevance (hybrid scoring)
ranked = rank_papers(papers, query,
    weights={"citations": 0.3, "recency": 0.2, "relevance": 0.5})

# 3. Extract citations and validate
for paper in ranked[:10]:
    citation = format_citation(paper)  # BibTeX format
    validate_doi(paper.doi)  # Ensure paper exists
```

### Integration into GenerationAgent:

**Update BAML function:**
```baml
function GenerateHypothesis(
  research_goal: ResearchGoal,
  focus_area: FocusArea,
  literature_search_results: List<Paper>  // NEW: from Semantic Scholar
) -> Hypothesis {
  client ProductionClient

  prompt #"
    {{ _.role("system") }}
    You are an expert scientific researcher generating novel hypotheses.

    {{ _.role("user") }}
    Research Goal: {{ research_goal.description }}
    Focus Area: {{ focus_area.description }}

    Relevant Literature (from Semantic Scholar):
    {% for paper in literature_search_results %}
    - {{ paper.title }} ({{ paper.year }})
      Authors: {{ paper.authors }}
      Citations: {{ paper.citationCount }}
      Summary: {{ paper.tldr }}
    {% endfor %}

    Generate a novel hypothesis that:
    1. Builds on the literature above
    2. Identifies gaps or opportunities
    3. Proposes testable predictions
    4. Cites specific papers as evidence
  "#
}
```

### Cost & Rate Limits:

| API | Free Tier | Rate Limit | Best For |
|-----|-----------|------------|----------|
| Semantic Scholar | 5,000 req/5min | Very generous | General science |
| arXiv | Unlimited | Respectful use | CS/ML preprints |
| PubMed | Unlimited | 3 req/sec | Biomedical |
| CrossRef | Unlimited | Polite pool | DOI metadata |

**Recommendation:** Start with Semantic Scholar only, add arXiv later for CS/ML domains.

---

## 2. Chat Interface UI Patterns 🎨

### Primary Recommendation: **Textual Framework**

**Why Textual:**
1. **Terminal-native** - fits CLI-first approach
2. **Dual mode** - runs in terminal OR browser (`textual serve`)
3. **Python-only** - no JavaScript required
4. **Split-pane support** - built-in Horizontal/Vertical containers
5. **Rich integration** - same team, seamless formatting
6. **Low overhead** - critical for research compute
7. **Rapid development** - similar ease to Gradio

**GitHub:** https://github.com/Textualize/textual
**Docs:** https://textual.textualize.io/

### Your Split-Screen Design Implementation:

```python
from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.widgets import Input, Static, Markdown, Collapsible

class CoScientistChat(App):
    """AI Co-Scientist split-screen chat interface."""

    CSS = """
    #chat-panel {
        width: 65%;
        border-right: solid $accent;
    }

    #transparency-panel {
        width: 35%;
    }

    .agent-trace {
        background: $panel;
        margin: 1;
        padding: 1;
    }
    """

    def compose(self) -> ComposeResult:
        """Create layout with split screen."""
        with Horizontal():
            # LEFT: Chat with final answers
            with VerticalScroll(id="chat-panel"):
                yield Static("Chat: Final Answers", classes="panel-header")
                yield VerticalScroll(id="chat-messages")
                yield Input(placeholder="Ask a question...", id="user-input")

            # RIGHT: Agent transparency
            with VerticalScroll(id="transparency-panel"):
                yield Static("Agent Activity", classes="panel-header")

                # Collapsible agent traces
                with Collapsible(title="🧠 GenerationAgent"):
                    yield Markdown("Searching literature...")
                    yield Static("Found 47 papers", classes="agent-trace")

                with Collapsible(title="🔍 ReflectionAgent"):
                    yield Markdown("Reviewing hypothesis...")
                    yield Static("Novelty score: 0.85", classes="agent-trace")

                # Stats panel
                yield Static("📊 Research Statistics")
                yield Markdown("**Hypotheses:** 23\n**Avg Elo:** 1342")

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle user message."""
        message = event.value

        # Add to chat
        chat_area = self.query_one("#chat-messages")
        chat_area.mount(Markdown(f"**You:** {message}"))

        # Stream agent activity to transparency panel
        async for agent_event in self.process_message(message):
            self.update_transparency(agent_event)

        # Add final answer to chat
        chat_area.mount(Markdown(f"**AI:** {agent_event.final_answer}"))
```

**Run in terminal:**
```bash
python -m textual run chat_interface.py
```

**Run in browser:**
```bash
python -m textual serve chat_interface.py --host 0.0.0.0 --port 8000
# Access at http://localhost:8000
```

### Reference Implementation: oterm (Ollama Terminal Client)

**GitHub:** https://github.com/ggozad/oterm
**What it does:** Beautiful terminal chat with Ollama
**Key patterns:**
- Split-pane layout (chat + model info)
- Streaming LLM responses with markdown rendering
- Collapsible system messages
- Keyboard shortcuts for common actions
- Theme customization

**Steal these patterns:**
```python
# 1. Streaming responses with Rich/Textual
async for chunk in llm_stream(prompt):
    chat_widget.update(chunk)

# 2. Collapsible agent reasoning
with Collapsible(title="🧠 Agent Thoughts", collapsed=True):
    yield AgentTrace(reasoning_steps)

# 3. Keyboard shortcuts
BINDINGS = [
    ("ctrl+n", "new_chat", "New Research"),
    ("ctrl+t", "toggle_transparency", "Toggle Debug"),
    ("ctrl+e", "export", "Export Results"),
]
```

### Alternative: Gradio (If Web-First)

**If you prefer web UI over terminal:**

```python
import gradio as gr

def chat_with_transparency(message, history):
    """Chat function with agent transparency."""
    # Process message
    response, agent_logs = process_message(message)

    # Return for both panels
    return response, format_agent_logs(agent_logs)

# Create split-screen interface
with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column(scale=2):
            chatbot = gr.Chatbot(label="Chat: Final Answers")
            msg = gr.Textbox(placeholder="Ask a question...")

        with gr.Column(scale=1):
            agent_display = gr.Markdown(label="Agent Activity")
            stats = gr.JSON(label="Statistics")

    msg.submit(chat_with_transparency, [msg, chatbot], [chatbot, agent_display])

demo.launch()
```

**Gradio Pros:**
- Fastest development (5-10 lines)
- Native ChatMessage metadata support
- Easy deployment (Hugging Face Spaces)
- Great for demos

**Gradio Cons:**
- Requires browser
- Higher resource usage
- Less customizable than Textual

### Transparency Levels:

**Recommendation: Implement 3 modes**

1. **Clean Mode** (default):
   - Only final answers shown
   - Agent reasoning hidden
   - For non-technical users

2. **Debug Mode** (toggle with Ctrl+T):
   - Split-screen with agent logs
   - Show reasoning steps
   - For researchers and developers

3. **Export Mode**:
   - Full trace saved to file
   - For reproducibility
   - JSON format with all agent interactions

---

## 3. Workflow Orchestration Patterns ⚙️

### Primary Recommendation: **Prefect + Custom Loop**

**Why Prefect:**
- **Native Python** control flow (while loops work naturally)
- **Event-driven** architecture (for pause/resume)
- **Task mapping** for parallel agent execution
- **Built-in retries** and error handling
- **Dashboard** for monitoring
- **Lightweight** compared to Temporal/Airflow

**GitHub:** https://github.com/PrefectHQ/prefect
**Docs:** https://docs.prefect.io/

### Automated Research Loop Implementation:

```python
from prefect import flow, task
from prefect.blocks.system import JSON
import asyncio

@task
async def generate_hypotheses(research_id: str, count: int = 20):
    """Generate hypotheses via GenerationAgent."""
    agent = GenerationAgent(...)
    return await agent.generate_batch(research_id, count)

@task
async def review_hypotheses(research_id: str):
    """Review all hypotheses via ReflectionAgent."""
    agent = ReflectionAgent(...)
    hypotheses = await get_pending_hypotheses(research_id)
    return await agent.review_batch(hypotheses)

@task
async def rank_hypotheses(research_id: str):
    """Run tournament ranking."""
    agent = RankingAgent(...)
    return await agent.tournament(research_id)

@task
async def evolve_top_hypotheses(research_id: str, top_n: int = 20):
    """Evolve top-ranked hypotheses."""
    agent = EvolutionAgent(...)
    top = await get_top_hypotheses(research_id, top_n)
    return await agent.evolve_batch(top)

@task
async def meta_review_synthesis(research_id: str):
    """Synthesize patterns and generate feedback."""
    agent = MetaReviewAgent(...)
    return await agent.synthesize(research_id)

@task
def check_convergence(research_id: str, config: ConvergenceConfig):
    """Check if research has converged."""
    # 1. Elo stability
    elo_stable = check_elo_convergence(research_id,
        threshold=10.0, window=5)

    # 2. No improvement
    no_improvement = check_stagnation(research_id,
        patience=3)

    # 3. Iteration limit
    max_iterations = get_iteration_count(research_id) >= config.max_iterations

    # 4. User satisfaction (manual stop)
    user_stopped = check_user_stop_signal(research_id)

    return any([elo_stable, no_improvement, max_iterations, user_stopped])

@flow(name="automated-research-loop")
async def research_loop(
    research_id: str,
    convergence_config: ConvergenceConfig
):
    """Run automated Generate → Review → Rank → Evolve → Synthesize loop."""

    iteration = 0

    while True:
        iteration += 1
        print(f"🔄 Starting iteration {iteration}")

        # Stage 1: Generate
        await generate_hypotheses(research_id, count=20)

        # Stage 2: Review
        await review_hypotheses(research_id)

        # Stage 3: Rank
        await rank_hypotheses(research_id)

        # Stage 4: Evolve top candidates
        await evolve_top_hypotheses(research_id, top_n=20)

        # Stage 5: Meta-review and synthesize
        feedback = await meta_review_synthesis(research_id)

        # Check convergence
        if check_convergence(research_id, convergence_config):
            print(f"✅ Research converged after {iteration} iterations")
            break

        # Optional: Pause point for human intervention
        if await check_pause_signal(research_id):
            print("⏸️ Research paused by user")
            await wait_for_resume(research_id)

    # Export final results
    return await export_results(research_id)

# Run the flow
if __name__ == "__main__":
    asyncio.run(research_loop(
        research_id="res_abc123",
        convergence_config=ConvergenceConfig(
            max_iterations=25,
            elo_threshold=10.0,
            patience=3
        )
    ))
```

### Convergence Detection Algorithm:

**Multi-Criteria Approach:**

```python
class ConvergenceDetector:
    """Detect when iterative research should stop."""

    def __init__(self, config: ConvergenceConfig):
        self.config = config
        self.elo_history = []
        self.quality_history = []
        self.iteration_count = 0

    def check_convergence(self, research_state: ResearchState) -> bool:
        """Check if research has converged."""

        # Criterion 1: Elo Stability (most reliable)
        top_elo = research_state.top_hypothesis_elo
        self.elo_history.append(top_elo)

        if len(self.elo_history) >= self.config.window_size:
            recent = self.elo_history[-self.config.window_size:]
            elo_variance = np.var(recent)

            if elo_variance < self.config.elo_variance_threshold:
                print(f"✅ Elo stable: variance={elo_variance:.2f}")
                return True

        # Criterion 2: No Improvement (stagnation)
        if len(self.elo_history) >= self.config.patience:
            recent_max = max(self.elo_history[-self.config.patience:])
            historical_max = max(self.elo_history[:-self.config.patience] or [0])

            improvement = recent_max - historical_max
            if improvement < self.config.min_improvement:
                print(f"✅ No improvement: Δ={improvement:.2f}")
                return True

        # Criterion 3: Iteration Limit
        self.iteration_count += 1
        if self.iteration_count >= self.config.max_iterations:
            print(f"✅ Max iterations reached: {self.iteration_count}")
            return True

        # Criterion 4: Quality Threshold
        if top_elo >= self.config.target_elo:
            print(f"✅ Target quality reached: {top_elo:.0f}")
            return True

        return False

# Usage in flow
detector = ConvergenceDetector(config)
if detector.check_convergence(research_state):
    break  # Stop iterating
```

### Progress Streaming with Server-Sent Events:

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio

app = FastAPI()

@app.get("/research/{research_id}/stream")
async def stream_progress(research_id: str):
    """Stream real-time research progress via SSE."""

    async def event_generator():
        """Generate SSE events."""
        while True:
            # Get current state from Context Memory
            state = await get_research_state(research_id)

            # Format as SSE
            data = {
                "iteration": state.iteration,
                "progress": state.progress,
                "current_stage": state.current_stage,
                "hypotheses_count": state.hypotheses_generated,
                "top_elo": state.top_hypothesis_elo,
                "status": state.status
            }

            yield f"data: {json.dumps(data)}\n\n"

            # Check if complete
            if state.status == "completed":
                yield f"data: {json.dumps({'done': True})}\n\n"
                break

            await asyncio.sleep(2)  # Update every 2 seconds

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"
    )

# Client-side (terminal):
import httpx

async def monitor_research(research_id: str):
    """Monitor research progress in real-time."""
    async with httpx.AsyncClient() as client:
        async with client.stream(
            "GET",
            f"http://localhost:8000/research/{research_id}/stream"
        ) as response:
            async for line in response.aiter_lines():
                if line.startswith("data: "):
                    data = json.loads(line[6:])

                    if data.get("done"):
                        print("✅ Research complete!")
                        break

                    # Update progress bar
                    print(f"Progress: {data['progress']:.0%} | "
                          f"Stage: {data['current_stage']} | "
                          f"Top Elo: {data['top_elo']:.0f}")
```

### Pause/Resume Implementation:

```python
# Store pause signal in Context Memory
@task
async def pause_research(research_id: str):
    """Pause ongoing research."""
    await context_memory.set(f"research:{research_id}:paused", True)
    print(f"⏸️ Research {research_id} paused")

@task
async def resume_research(research_id: str):
    """Resume paused research."""
    await context_memory.set(f"research:{research_id}:paused", False)
    print(f"▶️ Research {research_id} resumed")

# Check in loop
async def check_pause_signal(research_id: str) -> bool:
    """Check if research should pause."""
    return await context_memory.get(f"research:{research_id}:paused", False)

async def wait_for_resume(research_id: str):
    """Wait until research is resumed."""
    while await check_pause_signal(research_id):
        await asyncio.sleep(1)
    print("▶️ Resuming research...")
```

---

## 4. Conversational AI Architecture 🤖

### Primary Recommendation: **Hybrid Intent Routing**

**Pattern: Semantic Similarity + LLM Fallback**

```python
from langchain.embeddings import OpenAIEmbeddings
from langchain.schema import HumanMessage
import numpy as np

class IntentRouter:
    """Route natural language to structured actions."""

    INTENT_TEMPLATES = {
        "start_research": [
            "start research on {topic}",
            "find treatments for {disease}",
            "investigate {phenomenon}",
            "explore {research_area}"
        ],
        "get_status": [
            "what's the status of {research_id}",
            "show me progress",
            "how's the research going"
        ],
        "review_hypothesis": [
            "review hypothesis {id}",
            "what do you think about {id}",
            "evaluate {id}"
        ],
        "ask_question": [
            "why {question}",
            "explain {concept}",
            "tell me more about {topic}"
        ]
    }

    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.intent_embeddings = self._precompute_embeddings()

    def _precompute_embeddings(self):
        """Embed all intent templates."""
        intent_map = {}
        for intent, templates in self.INTENT_TEMPLATES.items():
            embeddings = self.embeddings.embed_documents(templates)
            intent_map[intent] = np.mean(embeddings, axis=0)  # Centroid
        return intent_map

    async def route(self, user_message: str) -> tuple[str, dict]:
        """Route message to intent with extracted parameters."""

        # 1. Embed user message
        msg_embedding = self.embeddings.embed_query(user_message)

        # 2. Find closest intent (cosine similarity)
        similarities = {
            intent: np.dot(msg_embedding, intent_emb) /
                   (np.linalg.norm(msg_embedding) * np.linalg.norm(intent_emb))
            for intent, intent_emb in self.intent_embeddings.items()
        }

        best_intent = max(similarities, key=similarities.get)
        confidence = similarities[best_intent]

        # 3. Extract parameters using LLM (only if confident)
        if confidence > 0.75:
            params = await self._extract_parameters(user_message, best_intent)
            return best_intent, params
        else:
            # Fallback: Ask LLM to classify
            return await self._llm_classify(user_message)

    async def _extract_parameters(self, message: str, intent: str) -> dict:
        """Extract parameters for intent using BAML."""
        # Use BAML function to extract structured parameters
        result = await baml.ExtractIntentParameters(
            message=message,
            intent=intent
        )
        return result.parameters

    async def _llm_classify(self, message: str) -> tuple[str, dict]:
        """Fallback: Use LLM to classify ambiguous intent."""
        result = await baml.ClassifyIntent(message=message)
        return result.intent, result.parameters
```

**Usage in chat interface:**

```python
async def process_user_message(message: str) -> str:
    """Process user message and route to appropriate handler."""

    # Route to intent
    intent, params = await intent_router.route(message)

    # Handle based on intent
    if intent == "start_research":
        result = await research_manager.start_research(
            goal=params["topic"],
            domain=params.get("domain")
        )
        return f"Started research {result.research_id}!"

    elif intent == "get_status":
        status = await research_manager.get_status(params["research_id"])
        return format_status(status)

    elif intent == "review_hypothesis":
        review = await review_manager.create_review(params["hypothesis_id"])
        return format_review(review)

    elif intent == "ask_question":
        # Free-form LLM response with RAG
        answer = await llm_answer_question(
            question=params["question"],
            context=await get_relevant_context(params["question"])
        )
        return answer

    else:
        return "I didn't understand. Could you rephrase?"
```

### Session Management with LangGraph:

```python
from langgraph.checkpoint.redis import RedisSaver
from langgraph.graph import StateGraph

# Define conversation state
class ConversationState(TypedDict):
    messages: list[str]
    research_id: str | None
    last_hypothesis_id: str | None
    user_preferences: dict

# Create graph with checkpointer
checkpointer = RedisSaver(redis_url="redis://localhost:6379")

graph = StateGraph(ConversationState)

# Add nodes for each action type
graph.add_node("start_research", start_research_node)
graph.add_node("get_status", get_status_node)
graph.add_node("answer_question", answer_question_node)

# Compile with checkpointer for session persistence
app = graph.compile(checkpointer=checkpointer)

# Use in conversation
async def chat(user_id: str, message: str):
    """Chat with session persistence."""
    config = {"configurable": {"thread_id": user_id}}

    # Route intent
    intent, params = await intent_router.route(message)

    # Update state and invoke
    result = await app.ainvoke(
        {"messages": [message], **params},
        config=config
    )

    return result
```

### Multi-Turn Clarification Pattern:

```python
async def handle_ambiguous_intent(message: str, confidence: float):
    """Handle low-confidence intents with clarification."""

    if confidence < 0.5:
        # Very ambiguous - ask open question
        return "I'm not sure what you want to do. Could you rephrase?"

    elif confidence < 0.75:
        # Somewhat ambiguous - offer options
        top_intents = get_top_n_intents(message, n=3)
        options = "\n".join([
            f"{i+1}. {intent_description(intent)}"
            for i, intent in enumerate(top_intents)
        ])
        return f"Did you want to:\n{options}\n\nPlease choose 1-3."

    else:
        # Confident enough - confirm and execute
        intent, params = await intent_router.route(message)
        return await execute_with_confirmation(intent, params)

async def execute_with_confirmation(intent: str, params: dict):
    """Execute action with explicit confirmation for safety-critical ops."""

    # Safety-critical intents need confirmation
    if intent in ["delete_research", "stop_research", "override_safety"]:
        confirmation = await ask_user(
            f"Are you sure you want to {intent}? (yes/no)"
        )
        if confirmation.lower() != "yes":
            return "Action cancelled."

    # Execute
    result = await execute_intent(intent, params)
    return format_result(result)
```

---

## Implementation Priority & Next Steps

### Phase 1: Web Search Integration (2-3 weeks)

**Tasks:**
1. Integrate Semantic Scholar API
2. Add search to GenerationAgent BAML function
3. Implement citation extraction and formatting
4. Add rate limiting and caching
5. Test with real literature-based generation

**Files to create/modify:**
- `src/tools/literature_search.py` (new)
- `src/agents/generation.py` (modify)
- `baml_src/functions.baml` (modify GenerateHypothesis)
- `tests/integration/test_literature_search.py` (new)

### Phase 2: Chat Interface UI (3 weeks)

**Tasks:**
1. Install Textual framework
2. Implement split-screen layout
3. Add collapsible agent transparency
4. Integrate with intent router
5. Add streaming LLM responses
6. Test terminal and browser modes

**Files to create/modify:**
- `src/interfaces/chat_ui.py` (new)
- `src/interfaces/intent_router.py` (new)
- `pyproject.toml` (add textual dependency)
- `docs/chat-interface-guide.md` (new)

### Phase 3: Automated Research Loop (2 weeks)

**Tasks:**
1. Install Prefect
2. Implement research loop flow
3. Add convergence detection
4. Implement pause/resume
5. Add progress streaming (SSE)
6. Test with real research runs

**Files to create/modify:**
- `src/orchestration/research_loop.py` (new)
- `src/orchestration/convergence.py` (new)
- `src/api/streaming.py` (new - FastAPI SSE)
- `tests/integration/test_research_loop.py` (new)

### Phase 4: Conversational AI Architecture (2 weeks)

**Tasks:**
1. Implement semantic intent routing
2. Add LangGraph session management
3. Create multi-turn clarification flows
4. Add confirmation for safety-critical ops
5. Test conversation flows

**Files to create/modify:**
- `src/interfaces/intent_router.py` (expand)
- `src/interfaces/session_manager.py` (new)
- `baml_src/functions.baml` (add ExtractIntentParameters, ClassifyIntent)
- `tests/integration/test_conversational_flow.py` (new)

---

## Reference Materials Collected

All research findings have been documented in:

1. **Scientific Search APIs:**
   - Semantic Scholar API docs and examples
   - arXiv API integration patterns
   - PubMed E-utilities guide
   - PaperQA2 reference implementation

2. **Chat UI Patterns:**
   - Textual framework examples
   - Split-screen layout designs
   - Transparency UI patterns
   - Gradio alternatives

3. **Workflow Orchestration:**
   - Prefect flow examples
   - Convergence detection algorithms
   - SSE streaming patterns
   - Pause/resume implementations

4. **Conversational AI:**
   - Intent routing strategies
   - Session management with LangGraph
   - Multi-turn clarification flows
   - NL → action mapping patterns

**Next Step:** Update specs and implementation plan based on these findings.
