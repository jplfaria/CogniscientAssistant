---
title: "Implementation Gap Categorization: Known vs Needs Research"
date: 2025-10-20
authors: ["Claude (Sonnet 4.5)"]
tags: ["gap-analysis", "implementation-planning", "research-needed"]
status: "in-progress"
confidence: "high"
---

# Implementation Gap Categorization: Known vs Needs Research

## Category A: KNOWN IMPLEMENTATION (Clear Path Forward)

These gaps have well-established patterns and we know exactly what to do:

### A1. NIH Specific Aims Format Export ✅ KNOWN
**Status:** Straightforward implementation
**What We Know:**
- NIH Specific Aims is a standard 1-page format for grant proposals
- Template structure is well-documented
- Pandoc or LaTeX can generate PDF from structured data

**Implementation Approach:**
1. Create Jinja2 template for NIH format
2. Map hypothesis data to template fields (Background, Specific Aims, Research Strategy)
3. Use Pandoc markdown → PDF conversion
4. Add `--format nih-aims` flag to export command

**No Research Needed:** Standard document generation

---

### A2. Research Redirection Interface ✅ KNOWN
**Status:** Straightforward CLI extension
**What We Know:**
- Similar to `config set` commands in other CLIs
- Update research parameters in Context Memory
- Propagate changes to agent prompts

**Implementation Approach:**
```bash
aicoscientist research redirect <research-id> \
  --add-focus "DNA methylation" \
  --exclude "HDAC inhibitors" \
  --add-constraint "small molecules only"
```

**No Research Needed:** Standard CLI parameter handling

---

### A3. Safety Override Interface ✅ KNOWN
**Status:** Straightforward authorization flow
**What We Know:**
- Safety framework already exists
- Need CLI/MCP interface for override
- Require justification and audit logging

**Implementation Approach:**
```bash
aicoscientist safety override <hypothesis-id> \
  --approve \
  --justification "Expert domain knowledge confirms safety"
```

**No Research Needed:** Standard admin command with logging

---

### A4. Watch Mode for Status ✅ KNOWN
**Status:** Standard CLI pattern
**What We Know:**
- Similar to `kubectl get pods --watch`
- Poll Context Memory at interval
- Use Rich library to redraw terminal

**Implementation Approach:**
```python
while not interrupted:
    clear_screen()
    status = get_research_status(research_id)
    display_status(status)  # Rich formatted
    sleep(interval)
```

**No Research Needed:** Standard terminal UI pattern

---

### A5. Additional Export Formats (PDF, DOCX, HTML) ✅ KNOWN
**Status:** Standard document conversion
**What We Know:**
- Pandoc converts markdown to PDF/DOCX/HTML
- Template-based approach (Jinja2 + Pandoc)
- LaTeX for high-quality PDF

**Implementation Approach:**
1. Create templates for each format
2. Use Pandoc as conversion engine
3. Optionally use WeasyPrint for HTML → PDF

**No Research Needed:** Standard document generation

---

## Category B: NEEDS RESEARCH (Inspiration Required)

These gaps require finding reference implementations, design patterns, or best practices:

### B1. Natural Language Chat Interface 🔍 NEEDS RESEARCH
**Status:** Need UI/UX inspiration
**Questions:**
1. What's the best terminal-based chat UI? (TUI framework)
2. How to handle split-screen: chat + transparency view?
3. Should we use web UI instead of terminal?
4. How to show agent interactions transparently?

**Research Needed:**
- **Terminal Chat UIs**: Find examples of great CLI chat interfaces
  - Ollama's terminal UI?
  - ChatGPT CLI projects?
  - Rich + Textual for TUI?
- **Split-Screen Patterns**: Chat + logs/debug view
  - How do developer tools show this?
  - VS Code debugging split panes?
  - Cursor's AI chat with code context?
- **Transparency UI**: Show agent reasoning
  - LangSmith's trace visualization?
  - LangChain's callback handlers?
  - How to stream agent thoughts in real-time?

**Your Idea:** Split screen with final answers on one side, agent interactions on the other
- This is EXCELLENT for transparency!
- Need to research: terminal split-pane libraries, or should we use web UI?

---

### B2. Web Search Integration 🔍 NEEDS RESEARCH
**Status:** Need tool/API inspiration
**Questions:**
1. Which scientific search APIs are best?
2. How to structure literature search for hypothesis generation?
3. How to extract citations and validate papers?
4. How to integrate search into BAML functions?

**Research Needed:**
- **Scientific Search APIs**:
  - PubMed/NCBI E-utilities API
  - Semantic Scholar API
  - ArXiv API
  - CrossRef API
  - Google Scholar API (unofficial)
- **Search Integration Patterns**:
  - How do other AI research systems search literature?
  - LangChain tools for web search?
  - RAG patterns for scientific papers?
- **Citation Management**:
  - How to validate paper existence?
  - How to extract structured citations?
  - How to rank papers by relevance?

**Specific Need:**
- Find examples of AI systems that do literature search → hypothesis generation
- How to structure search queries from research goals?

---

### B3. Automated Research Workflow Loop 🔍 NEEDS RESEARCH
**Status:** Need orchestration pattern inspiration
**Questions:**
1. How to handle long-running async workflows gracefully?
2. How to show progress for multi-hour research runs?
3. How to handle pause/resume/redirect during loop?
4. How to detect convergence reliably?

**Research Needed:**
- **Long-Running Workflow Orchestration**:
  - Temporal.io workflow patterns?
  - Apache Airflow DAG orchestration?
  - Prefect workflow engine?
  - How to checkpoint and resume?
- **Progress Streaming**:
  - Server-Sent Events (SSE) for real-time updates?
  - WebSockets for bidirectional communication?
  - Progress bars for multi-stage workflows?
- **Convergence Detection**:
  - How do optimization algorithms detect convergence?
  - Statistical tests for Elo rating stability?
  - Multi-metric convergence criteria?

**Specific Need:**
- Find examples of systems that run iterative refinement loops
- How to expose loop state to user for transparency?

---

### B4. Chat Interface Architecture 🔍 NEEDS RESEARCH
**Status:** Need architecture pattern inspiration
**Questions:**
1. Terminal UI (TUI) vs Web UI vs Both?
2. How to maintain conversational context?
3. How to parse natural language intents?
4. How to show system state during conversation?

**Research Needed:**
- **UI Framework Decision**:
  - **Terminal (TUI)**: Textual, Rich, urwid, prompt_toolkit
    - Pros: Fits CLI-first approach, no browser needed
    - Cons: Limited interactivity vs web
  - **Web UI**: Gradio, Streamlit, FastAPI + React
    - Pros: Rich UI, easier split-screen, clickable elements
    - Cons: Separate server, browser dependency
  - **Both**: CLI for automation, web for interactive use
- **Conversational AI Patterns**:
  - How do ChatGPT/Claude handle context?
  - Session management best practices
  - Intent classification vs free-form chat
- **Transparency Patterns**:
  - How to show "thinking" while maintaining chat flow?
  - Collapsible agent logs?
  - Timeline view of agent activities?

**Your Split-Screen Idea:**
```
┌─────────────────────────────┬─────────────────────────────┐
│  Chat: Final Answers        │  Agent Transparency         │
├─────────────────────────────┼─────────────────────────────┤
│ > Find treatments for       │ [GenerationAgent] Searching │
│   liver fibrosis            │ literature for "liver       │
│                             │ fibrosis treatments"...     │
│ I've started research!      │                             │
│ Generating hypotheses...    │ [Found 47 papers]           │
│                             │                             │
│ Top hypothesis:             │ [GenerationAgent] Creating  │
│ "Target KDM4A..."           │ hypothesis from Paper #12   │
│                             │                             │
│ > Tell me more about KDM4A  │ [ReflectionAgent] Reviewing │
│                             │ hypothesis hyp_abc123...    │
│ KDM4A is a demethylase...   │ [Scores: novelty=0.85]      │
└─────────────────────────────┴─────────────────────────────┘
```

**Research Needed:**
- Find examples of split-pane chat + debug UIs
- Cursor AI's interface design?
- VS Code's debugging panes?
- Terminal multiplexers (tmux/screen patterns)?

---

### B5. Experimental Protocol Workflow 🔍 NEEDS RESEARCH
**Status:** Need domain-specific inspiration
**Questions:**
1. How to generate experimental protocols from hypotheses?
2. What structure should protocols have?
3. How to estimate resources/timelines?
4. How to validate protocol feasibility?

**Research Needed:**
- **Protocol Generation**:
  - How do wet lab scientists structure protocols?
  - Protocols.io format and structure?
  - Journal of Visualized Experiments (JoVE) patterns?
- **Resource Planning**:
  - How to estimate reagent costs?
  - How to estimate time requirements?
  - How to identify equipment needs?
- **Protocol Validation**:
  - What makes a protocol testable?
  - How to check for common mistakes?
  - Safety considerations in protocol design?

**Specific Need:**
- Find examples of AI-generated experimental protocols
- How to map hypotheses to step-by-step procedures?

---

## Category C: HYBRID (Partially Known, Some Research Needed)

### C1. Intent Parsing for Natural Language ⚠️ PARTIAL
**What We Know:**
- Can use LLM to classify intents (BAML function)
- Standard intent categories: start_research, review_hypothesis, ask_question

**What Needs Research:**
- Best practices for intent classification
- How to handle ambiguous inputs
- Multi-intent utterances ("Start research on X and exclude Y")
- Context-dependent intent resolution

**Research Needed:**
- Find examples of conversational AI intent systems
- Rasa NLU patterns?
- Dialogflow intent structures?

---

### C2. Real-Time Progress Streaming ⚠️ PARTIAL
**What We Know:**
- Can poll Context Memory for updates
- Can use Server-Sent Events (SSE) for push

**What Needs Research:**
- Best UX for long-running operations
- How to show "thinking" vs "working" vs "complete"
- Progressive disclosure of results
- Error handling during streaming

**Research Needed:**
- Find examples of AI systems with good progress UX
- LangChain streaming patterns?
- OpenAI Assistant API progress updates?

---

## Research Priority Ranking

### TOP PRIORITY (Critical for Core UX)

**1. Chat Interface UI/UX** 🔍
- **Why Critical:** Makes system usable for scientists (not just developers)
- **Research Scope:** Terminal vs Web, split-screen patterns, transparency UI
- **Output:** UI framework decision + design mockups + reference implementations

**2. Web Search Integration** 🔍
- **Why Critical:** Required for scientific validity (real citations)
- **Research Scope:** API selection, search patterns, citation extraction
- **Output:** API integration guide + search workflow spec

**3. Automated Research Loop Orchestration** 🔍
- **Why Critical:** Core workflow specification (spec 003)
- **Research Scope:** Workflow engines, progress streaming, convergence detection
- **Output:** Orchestration architecture + convergence algorithm spec

---

### MEDIUM PRIORITY (Important for Completeness)

**4. Chat Architecture Patterns** 🔍
- **Why Important:** Enables natural interaction model
- **Research Scope:** Session management, context handling, intent parsing
- **Output:** Conversational AI architecture spec

**5. Real-Time Progress Streaming** ⚠️
- **Why Important:** UX for long-running operations
- **Research Scope:** SSE vs WebSocket, progress UX patterns
- **Output:** Streaming API design + UI patterns

---

### LOW PRIORITY (Nice to Have)

**6. Experimental Protocol Generation** 🔍
- **Why Lower:** Specialized use case, not blocking
- **Research Scope:** Protocol structures, resource estimation
- **Output:** Protocol generation spec

---

## Next Steps

### Spawn Sub-Agents for Research:

1. **web-search-researcher**: Research web search tools and APIs
   - Find best scientific search APIs
   - Find examples of AI systems doing literature search
   - Find citation extraction/validation patterns

2. **web-search-researcher**: Research chat interface UI patterns
   - Find examples of split-screen chat + debug UIs
   - Compare terminal (Textual/Rich) vs web (Gradio/Streamlit)
   - Find transparency UI patterns (agent logs, thinking process)

3. **web-search-researcher**: Research workflow orchestration patterns
   - Find long-running workflow orchestration examples
   - Find convergence detection algorithms
   - Find progress streaming best practices

4. **web-search-researcher**: Research conversational AI architecture
   - Find intent parsing best practices
   - Find session management patterns
   - Find context-aware chat implementations

### Output Artifacts:

For each research area, collect:
1. **Reference implementations** (GitHub repos, demos)
2. **API documentation** (official docs for tools/services)
3. **Design patterns** (blog posts, tutorials)
4. **Best practices** (industry standards)

Save to: `/Users/jplfaria/repos/CogniscientAssistant/specs-source/references/`

Then:
1. Generate/update specs based on research findings
2. Update IMPLEMENTATION_PLAN.md with detailed tasks
3. Create reference architecture diagrams

---

## Your Split-Screen Idea Assessment

**Is it a good idea?** YES! 🎯

**Why it's excellent:**
1. **Transparency**: Users see exactly what agents are thinking/doing
2. **Trust**: Builds confidence in AI decisions
3. **Learning**: Scientists learn how the system reasons
4. **Debugging**: Easy to spot when something goes wrong
5. **Engagement**: More interesting than just waiting for results

**Similar Patterns Found:**
- **Cursor AI**: Shows code changes + reasoning side-by-side
- **VS Code Debugging**: Code + variables + call stack in split panes
- **LangSmith**: Shows LLM trace with inputs/outputs/latency
- **ChatGPT Code Interpreter**: Shows code execution + output

**Implementation Recommendation:**
- **Terminal Version**: Use Textual (Python TUI framework) for split panes
- **Web Version**: React split pane with collapsible agent logs
- **Both?** Start with terminal (fits CLI-first), add web later

**Split-Screen Layout Ideas:**
```
Option 1: Horizontal Split
┌─────────────────────────────────────────────┐
│  User Chat: Questions & Final Answers       │
│  > Find liver fibrosis treatments           │
│  Started research res_abc123!               │
├─────────────────────────────────────────────┤
│  Agent Activity Log (Real-time)             │
│  [10:23:45] GenerationAgent: Searching...   │
│  [10:23:47] Found 47 papers                 │
│  [10:23:50] Creating hypothesis #1          │
└─────────────────────────────────────────────┘

Option 2: Vertical Split (Your Idea)
┌─────────────────────┬───────────────────────┐
│  Chat: Final        │  Agent Transparency   │
│  Answers            │  (Collapsible)        │
│                     │                       │
│  > Research goal    │  ▼ GenerationAgent    │
│  Started!           │    Searching papers   │
│                     │    [47 found]         │
│  > Tell me more     │  ▼ ReflectionAgent    │
│  KDM4A targets...   │    Reviewing hyp_123  │
│                     │    Scores: 0.85       │
└─────────────────────┴───────────────────────┘

Option 3: Tab-Based (Alternative)
┌─────────────────────────────────────────────┐
│  [Chat] [Agent Logs] [Hypotheses] [Reviews] │
├─────────────────────────────────────────────┤
│  Current View: Chat                         │
│  > Find liver fibrosis treatments           │
│  Started research res_abc123!               │
│                                             │
│  Click "Agent Logs" to see what's happening │
└─────────────────────────────────────────────┘
```

**Recommendation:** Start with **Option 2 (Vertical Split)** - your original idea!
- Left: Clean chat for final answers
- Right: Collapsible agent logs for transparency
- Users can toggle transparency on/off
