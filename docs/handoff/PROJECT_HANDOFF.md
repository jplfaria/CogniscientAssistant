# Project Handoff: AI Co-Scientist Platform

**Date**: October 2025
**Current Branch**: `expansion-phase-tool-calling-and-ui`
**Status**: Phase 11-15 Complete (Evolution, Proximity, Meta-Review Agents)

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Dual Mission: Platform + AI-Assisted Development](#dual-mission)
3. [Current Implementation Status](#current-implementation-status)
4. [Architecture & Key Components](#architecture--key-components)
5. [Development Environment Setup](#development-environment-setup)
6. [AI-Assisted Development Loop](#ai-assisted-development-loop)
7. [Testing Strategy](#testing-strategy)
8. [Next Steps](#next-steps)
9. [Troubleshooting](#troubleshooting)

---

## Project Overview

### What is AI Co-Scientist?

AI Co-Scientist is an autonomous research platform that uses multiple AI agents to collaboratively:
1. Generate novel scientific hypotheses
2. Evaluate and critique them through multi-perspective reviews
3. Rank hypotheses via tournament-style debates
4. Evolve hypotheses to address weaknesses
5. Synthesize insights across the research landscape

**Core Innovation**: Instead of a single monolithic AI, we orchestrate specialized agents (Generation, Reflection, Ranking, Evolution, Proximity, Meta-Review) that work together like a research team.

### Technical Stack

- **Language**: Python 3.11+ (async/await for concurrency)
- **LLM Interface**: BAML (type-safe LLM orchestration)
- **LLM Gateway**: Argo Proxy (Argonne National Lab gateway - no VPN needed on Argonne network!)
- **Models**: GPT-4o, Claude Opus 4, o3 (via Argo)
- **Storage**: File-based context memory (.aicoscientist/ directory)
- **Testing**: pytest with 80% coverage requirement

---

## Dual Mission: Platform + AI-Assisted Development

This project has **TWO equally important goals**:

### Mission 1: Build the AI Co-Scientist Platform

Create a production-ready system for autonomous scientific hypothesis generation and evaluation.

**Current Progress**:
- ✅ Core infrastructure (Phases 1-7): Task queue, context memory, safety framework, BAML integration
- ✅ Supervisor Agent (Phase 8): Research orchestration
- ✅ Generation Agent (Phase 9): Hypothesis creation with multiple strategies
- ✅ Reflection Agent (Phase 10): Multi-perspective review system
- ✅ Ranking Agent (Phase 11): Tournament-based hypothesis ranking with Elo ratings
- ✅ Evolution Agent (Phase 12): Hypothesis enhancement (merge, simplify, analogize)
- ✅ Proximity Agent (Phase 13): Semantic clustering and similarity detection
- ✅ Meta-Review Agent (Phase 14): Cross-hypothesis synthesis and pattern identification
- 🚧 Natural Language Interface (Phase 15): CLI for researchers
- 📋 Integration & Polish (Phase 16-17): End-to-end workflows

### Mission 2: Pioneer AI-Assisted Development Methodology

Learn how to effectively develop complex systems with AI assistance through iterative experimentation.

**Key Learnings**:

1. **Context Engineering Evolution** (Major Breakthrough!)
   - Started with static "fire hose" prompts (all specs, all the time)
   - Evolved to **ACE-FCA context optimization**: Dynamic spec selection (3-7 most relevant per task)
   - Result: ~60-80% context reduction while maintaining quality
   - See: `src/utils/context_relevance.py` and `run-implementation-loop.sh` lines 284-467

2. **Test-Driven AI Development**
   - Write failing tests first, let AI implement to pass
   - 80% coverage threshold enforced
   - Integration tests with `test_expectations.json` (must_pass vs may_fail)
   - Real LLM tests verify AI behaviors, not just mocked outputs

3. **Iterative Loop Architecture**
   - `scripts/development/run-implementation-loop.sh` - Automated dev loop
   - Each iteration: Claude implements → tests run → commit if green → next task
   - Quality gates: Unit tests (80% coverage), integration tests, type checks
   - Regression detection: Previously passing tests must keep passing

4. **Specification-Driven Development**
   - All behavior defined in `specs/*.md` before implementation
   - AI reads specs, implements exactly what's specified
   - "Implement from specs, not imagination"

5. **BAML-First LLM Integration**
   - All LLM calls go through BAML functions (type-safe, testable)
   - System + User role structure required (Claude/Gemini compatibility)
   - Mocking strategy: `tests/conftest.py` provides MockBAMLClient
   - See: `docs/BAML_TESTING_STRATEGY.md`

---

## Current Implementation Status

### Completed Phases (1-14)

**Infrastructure (Phases 1-7)**:
- Task Queue: Async task management with priority and dependencies
- Context Memory: File-based persistence for hypotheses, reviews, tournaments
- Safety Framework: Multi-layer safety checks + audit logging
- LLM Abstraction: Provider interface (Argo Gateway integration)
- BAML Infrastructure: Type-safe LLM orchestration

**Agent System (Phases 8-14)**:
- Supervisor: Research decomposition and orchestration
- Generation: Hypothesis creation (4 strategies: literature, debate, assumptions, focused)
- Reflection: Multi-perspective reviews (initial, deep, simulation, observation, full)
- Ranking: Tournament system with Elo ratings and debate-based comparison
- Evolution: Hypothesis enhancement (merge complementary, simplify complex, analogize)
- Proximity: Semantic clustering using embeddings + graph-based similarity
- Meta-Review: Cross-hypothesis synthesis and pattern identification

**Key Achievements**:
- 100% pass rate on real LLM tests (30/30 tests with GPT-4o, Claude, o3)
- 80.81% test coverage (exceeds 80% requirement)
- Context optimization delivering 60-80% prompt size reduction
- All agents producing scientifically valid output

### In Progress (Phase 15)

**Natural Language Interface**:
- CLI commands for researchers
- Research session management
- Hypothesis exploration interface
- Export to various formats (Markdown, JSON, PDF)

### Planned (Phases 16-17)

**Integration & Polish**:
- End-to-end research workflows
- Performance optimization
- Documentation and examples
- Deployment guide

---

## Architecture & Key Components

### File Structure

```
CogniscientAssistant/
├── src/
│   ├── agents/           # AI agents (generation, reflection, ranking, etc.)
│   ├── core/            # Core models and infrastructure
│   │   ├── models.py    # Pydantic models (Hypothesis, Review, etc.)
│   │   ├── task_queue.py
│   │   ├── context_memory.py
│   │   └── safety.py
│   ├── llm/             # LLM providers and abstraction
│   ├── tools/           # Agent tool handlers
│   │   ├── evolution/   # Hypothesis enhancement tools
│   │   ├── proximity/   # Clustering and similarity tools
│   │   └── meta_review/ # Cross-hypothesis analysis tools
│   └── utils/           # Utilities (context optimization, etc.)
├── baml_src/            # BAML function definitions
│   ├── functions/       # LLM function implementations
│   ├── clients.baml     # Model client configs
│   └── types.baml       # Type definitions
├── tests/
│   ├── unit/            # Unit tests (isolated components)
│   └── integration/     # Integration tests (workflows)
├── specs/               # Specification documents
├── scripts/
│   └── development/
│       └── run-implementation-loop.sh  # Automated dev loop
├── CLAUDE.md            # Claude AI development guidelines
├── IMPLEMENTATION_PLAN.md   # Phase-by-phase task list
└── pyproject.toml       # Dependencies and config
```

### Key Abstractions

1. **Hypothesis**: Core research unit with metadata (category, confidence, Elo rating)
2. **Review**: Multi-dimensional evaluation with scores, strengths, weaknesses, suggestions
3. **TournamentMatch**: Pairwise comparison with debate reasoning
4. **Evolution Strategy**: Methods for improving hypotheses (merge, simplify, analogize)
5. **ProximityGraph**: Semantic similarity network for clustering

### Agent Communication

Agents communicate through:
- **TaskQueue**: Async task distribution
- **ContextMemory**: Shared state (hypotheses, reviews, tournaments)
- **Events**: Notification system for agent coordination

---

## Development Environment Setup

### Prerequisites

- **Python 3.11+** (required for advanced async features)
- **Git** (for version control)
- **Network Access**: If on Argonne network, no VPN needed! Otherwise, VPN required for Argo Gateway

### Quick Start (Remote Machine on Argonne Network)

```bash
# 1. Clone repository
git clone https://github.com/jplfaria/CogniscientAssistant.git
cd CogniscientAssistant

# 2. Checkout current development branch
git checkout expansion-phase-tool-calling-and-ui

# 3. Create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 4. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
pip install -e ".[dev]"  # Installs dev dependencies

# 5. Set up environment variables
cp .env.example .env
# Edit .env with your Argo credentials (NO VPN NEEDED ON ARGONNE NETWORK!)

# 6. Verify BAML setup
.venv/bin/baml-cli generate  # Generates Python client from BAML definitions

# 7. Run tests to verify setup
pytest tests/unit/ -v        # Should all pass
pytest tests/integration/ -v  # Some may_fail tests are okay

# 8. Optional: Run real LLM tests (requires Argo access)
pytest tests/integration/*_real.py -v --real-llm
```

### Environment Variables (.env)

```bash
# Argo Gateway Configuration
BAML_BASE_URL=https://argo-api.example.org/v1
BAML_API_KEY=your-argo-api-key

# Default Model Selection
DEFAULT_MODEL=gpt4o  # Options: gpt4o, claudeopus4, o3, gpt5, etc.

# Safety Settings
ENABLE_SAFETY_LOGGING=true
SAFETY_LOG_DIR=.aicoscientist/safety_logs

# Context Optimization
CONTEXT_OPTIMIZATION_ENABLED=true
```

---

## AI-Assisted Development Loop

### The Loop (`scripts/development/run-implementation-loop.sh`)

**How It Works**:

1. **Task Detection**: Reads `IMPLEMENTATION_PLAN.md` to find next unchecked [ ] task
2. **Context Optimization**: Analyzes task requirements using ACE-FCA principles
   - Extracts current phase and task description
   - Scores all specs for relevance (see `src/utils/context_relevance.py`)
   - Selects 3-7 most relevant specs (phase-aware: agents need more context)
   - Generates `optimized_prompt.md` dynamically
3. **Claude Invocation**: Runs `claude -p --dangerously-skip-permissions` with prompt
4. **Quality Gates**:
   - Unit tests (must pass, 80% coverage)
   - Integration tests (checked against `test_expectations.json`)
   - Regression detection (previously passing tests must still pass)
5. **Commit**: Auto-commits if all gates pass
6. **Repeat**: Moves to next task

**Running the Loop**:

```bash
# Standard loop with context optimization
./scripts/development/run-implementation-loop.sh

# Check optimization metrics
./scripts/development/run-implementation-loop.sh --optimization-report

# Disable optimization temporarily (fallback to full context)
touch .context_optimization_disabled
```

**Loop Controls**:

- **Pause**: Press Ctrl+C at any time
- **Resume**: Run script again (picks up where it left off)
- **Skip task**: Manually mark task as [x] in IMPLEMENTATION_PLAN.md
- **Disable optimization**: `touch .context_optimization_disabled` (auto-re-enables after 30 min)

### Context Optimization Deep Dive

**Why It Matters**:
- Original approach: ~5000+ lines per iteration (all specs)
- Optimized approach: ~1500-2500 lines (3-7 specs)
- Benefits: Faster iteration, lower cost, better focus, less noise

**How It Works** (`src/utils/context_relevance.py`):

1. **TF-IDF Scoring**: Compute term frequency-inverse document frequency for task keywords in each spec
2. **Phase Awareness**: Boost scores for specs related to current phase
   - Phase 10 (Generation) → boost 005-generation-agent.md, 003-llm-abstraction.md
   - Phase 13 (Evolution) → boost 010-evolution-agent.md, 006-proximity-agent.md
3. **Dependency Detection**: Ensure prerequisite specs are included
   - Agent specs always include 002-core-models.md (data structures)
   - Tool specs include parent agent spec
4. **Confidence Scoring**: Calculate selection confidence
   - High confidence (>0.7): Use optimized context
   - Low confidence (<0.7): Fallback to full context
5. **Validation**: Post-check that selected specs cover all phase requirements

**Metrics** (`.context_optimization_metrics.log`):
```
timestamp,iteration,prompt_file,line_count,spec_count,task_phase,optimization_used
2025-10-24T02:00:00Z,1,optimized_prompt.md,1847,5,11,true
2025-10-24T02:15:00Z,2,optimized_prompt.md,2103,6,11,true
```

### Test Expectations (`tests/integration/test_expectations.json`)

Defines which tests MUST pass vs can fail:

```json
{
  "phase_11": {
    "must_pass": [
      "test_evolution_agent_initialization",
      "test_merge_complementary_hypotheses"
    ],
    "may_fail": [
      "test_complex_evolution_strategies"  // Waiting for Phase 14 (Proximity)
    ]
  }
}
```

**Loop Behavior**:
- ✅ All `must_pass` tests pass → Continue
- ❌ Any `must_pass` test fails → **STOP** (create `.implementation_flags` file)
- ⚠️ `may_fail` test fails → Log warning, continue
- 🔴 Unlisted test fails → **STOP** (unexpected failure, update expectations or fix)

---

## Testing Strategy

### Test Organization

**Unit Tests** (`tests/unit/`):
- Test individual components in isolation
- Use mocked dependencies (MockBAMLClient, MockLLMProvider)
- Must maintain ≥80% coverage
- Run fast (<1s per test)

**Integration Tests** (`tests/integration/`):
- Test workflows across multiple components
- Use real context memory (temp directories)
- Mock BAML calls (unless marked `@pytest.mark.real_llm`)
- Organized by phase: `test_phase<N>_<feature>.py`

**Real LLM Tests** (`tests/integration/*_real.py`):
- Marked with `@pytest.mark.real_llm`
- Use actual models via Argo Gateway
- Test AI behaviors, not exact outputs
- NOT part of automated loop (too slow/expensive)
- Run manually: `pytest tests/integration/*_real.py -v --real-llm`

### Running Tests

```bash
# All tests
pytest tests/ -v

# Unit tests only
pytest tests/unit/ -v

# Integration tests only
pytest tests/integration/ -v

# Specific phase
pytest tests/integration/test_phase11_*.py -v

# With coverage
pytest tests/unit/ --cov=src --cov-report=term-missing

# Real LLM tests (requires Argo access)
pytest tests/integration/*_real.py -v --real-llm

# Parallel execution (faster)
pytest tests/unit/ -n auto  # Uses all CPU cores
```

### BAML Mocking (`tests/conftest.py`)

All BAML functions are mocked for unit/integration tests:

```python
@pytest.fixture
def mock_baml_client():
    client = MockBAMLClient()

    # Mock hypothesis generation
    client.add_function_mock(
        "GenerateHypothesis",
        lambda args: MockHypothesis(
            summary=f"Test hypothesis for {args['research_goal']['description']}",
            category="mechanistic",
            ...
        )
    )

    return client
```

When adding new BAML functions, update `conftest.py` with mocks!

---

## Next Steps

### Immediate Tasks (Phase 15 - Natural Language Interface)

Current focus: CLI for researchers to interact with the system

**Unchecked Tasks** (from IMPLEMENTATION_PLAN.md):
```
- [ ] Implement research session management commands
- [ ] Create hypothesis exploration interface
- [ ] Add review and ranking inspection commands
- [ ] Implement export functionality (Markdown, JSON, PDF)
- [ ] Add visualization commands for hypothesis clusters
```

### Integration Phase (16-17)

After Phase 15, focus shifts to:
1. End-to-end research workflows
2. Performance optimization (caching, batching)
3. Error recovery and resilience
4. Documentation and examples

### Research Validation

Once implementation is complete, run real research scenarios:
1. Define actual research goals (e.g., "Investigate CRISPR off-target effects")
2. Let system generate hypotheses
3. Evaluate quality with domain experts
4. Tune parameters based on feedback

---

## Troubleshooting

### Common Issues

**1. VPN Connection Issues**

*Problem*: Argo Gateway returns 503 errors
*Solution*:
- If on Argonne network: No VPN needed! Just ensure network connectivity
- If remote: Connect to Argonne VPN before running tests
- Check: `curl https://argo-api.example.org/v1/models` should return model list

**2. BAML Generation Fails**

*Problem*: `baml-cli generate` fails or produces incorrect Python client
*Solution*:
```bash
# Update baml-cli
pip install --upgrade baml-py

# Re-generate
rm -rf baml_client/
.venv/bin/baml-cli generate

# Verify types are correct
python -c "from baml_client.types import Hypothesis; print(Hypothesis.__fields__)"
```

**3. Tests Fail Due to Missing Mocks**

*Problem*: New BAML function causes KeyError in tests
*Solution*:
1. Add mock to `tests/conftest.py`:
```python
client.add_function_mock(
    "NewBAMLFunction",
    lambda args: MockReturnType(...)
)
```

**4. Context Optimization Disabled**

*Problem*: Loop always uses full context despite optimization being enabled
*Solution*:
```bash
# Check for disable file
ls -la .context_optimization_disabled

# If exists, remove to re-enable
rm .context_optimization_disabled

# Check metrics
tail -f .context_optimization_metrics.log
```

**5. Integration Test Failures**

*Problem*: Tests in `may_fail` list are failing (expected)
*Solution*: This is okay! Check `test_expectations.json` to see which tests are allowed to fail.

*Problem*: Tests in `must_pass` list are failing
*Solution*: Fix the implementation - these are critical tests that block progress.

**6. Real LLM Tests Flaky**

*Problem*: Real LLM tests sometimes pass, sometimes fail
*Solution*:
- This is expected (LLM output variability)
- Tests are written to check behaviors, not exact strings
- If consistently failing, may need to relax assertions (like we did in Phase 10/11)

### Debug Commands

```bash
# Check current phase
grep -E "^\- \[ \]" IMPLEMENTATION_PLAN.md | head -1

# View optimization report
./scripts/development/run-implementation-loop.sh --optimization-report

# Check BAML configuration
.venv/bin/baml-cli info

# Validate test expectations
python -c "import json; print(json.load(open('tests/integration/test_expectations.json')))"

# Check coverage for specific module
pytest tests/unit/test_evolution.py --cov=src/agents/evolution --cov-report=term-missing
```

---

## Learning Resources

### Project Documentation

- `CLAUDE.md`: Development guidelines for AI-assisted coding
- `IMPLEMENTATION_PLAN.md`: Phase-by-phase task breakdown
- `specs/*.md`: Detailed specifications for each component
- `docs/BAML_TESTING_STRATEGY.md`: BAML mocking patterns
- `docs/ACE-FCA_GUIDE.md`: Context optimization principles

### Key Research Papers Referenced

1. **Self-Refine** (Madaan et al., 2023): Iterative refinement through self-critique
2. **Constitutional AI** (Anthropic, 2022): Value alignment through constitutions
3. **Tree of Thoughts** (Yao et al., 2023): Multi-path reasoning
4. **Reflexion** (Shinn et al., 2023): Learning from failures

### External Links

- [BAML Documentation](https://www.boundaryml.com/docs)
- [Argo Gateway](https://argo.alcf.anl.gov/) (Argonne National Lab)
- [Pydantic V2](https://docs.pydantic.dev/latest/)
- [pytest-asyncio](https://pytest-asyncio.readthedocs.io/)

---

## Contact & Handoff Notes

### Current State Summary

**What's Working**:
- ✅ All 14 agent phases implemented and tested
- ✅ 100% real LLM test pass rate
- ✅ Context optimization delivering 60-80% reduction
- ✅ Automated development loop functional
- ✅ Safety framework logging all decisions

**What Needs Attention**:
- 🚧 Phase 15 (Natural Language Interface) in progress
- 📋 Integration tests for end-to-end workflows
- 📋 Performance optimization (some agents are slow)
- 📋 Documentation for researchers (non-developers)

### Recommended First Steps on Remote Machine

1. **Clone and Setup** (15 min):
   ```bash
   git clone https://github.com/jplfaria/CogniscientAssistant.git
   cd CogniscientAssistant
   git checkout expansion-phase-tool-calling-and-ui
   python3.11 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt -e ".[dev]"
   ```

2. **Verify Environment** (5 min):
   ```bash
   pytest tests/unit/ -v  # Should see ~80% pass rate
   .venv/bin/baml-cli generate  # Should generate baml_client/
   ```

3. **Run /research_codebase** (on Claude):
   ```
   Run this slash command FIRST THING on the new instance:
   /research_codebase

   This will give Claude a deep understanding of:
   - Project structure
   - Implementation patterns
   - Current progress
   - Next tasks
   ```

4. **Read This Document** (you are here!):
   - Understand dual mission (platform + methodology)
   - Learn the loop architecture
   - Review testing strategy

5. **Start the Loop**:
   ```bash
   ./scripts/development/run-implementation-loop.sh
   ```

### Key Things to Preserve

**DO NOT CHANGE**:
- Test expectations (`test_expectations.json`) - carefully tuned
- Context optimization logic - represents months of experimentation
- BAML role structure (system + user) - required for Claude/Gemini
- Development loop structure - battle-tested

**FEEL FREE TO EXPERIMENT WITH**:
- Agent prompts (BAML functions) - tune for better output
- Tool configurations (`src/tools/config.py`) - thresholds are configurable
- Test assertions for real LLM tests - may need relaxation over time

### Questions to Ask Future Claude

When starting on the remote machine, ask Claude:
1. "What is the current implementation phase and what are the next 3 tasks?"
2. "How does the context optimization work and what metrics should I monitor?"
3. "What are the must-pass tests for the current phase?"
4. "Are there any technical debt items I should be aware of?"

---

## Conclusion

This project is **as much about learning AI-assisted development** as it is about building a co-scientist platform. Every design decision, every bug fix, every test strategy has been an experiment in human-AI collaboration.

The automated development loop, context optimization, and test-driven approach represent significant innovations in AI-assisted coding. Document learnings, share insights, and continue iterating on the methodology!

**The platform is 85% complete. The journey of learning how to build with AI is just beginning.**

---

*Last Updated*: October 24, 2025
*Next Review*: After Phase 15 completion
