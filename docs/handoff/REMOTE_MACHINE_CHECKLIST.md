# Remote Machine Setup Checklist

**Purpose**: Transition development to Argonne network machine (no VPN needed!)

## ✅ Pre-Flight Checklist (Completed)

- [x] All code pushed to GitHub
- [x] Created `requirements.txt` with exact versions
- [x] Created `PROJECT_HANDOFF.md` with full context
- [x] Created `remote-setup.sh` automated setup script
- [x] Updated README with quick start guide
- [x] Documented loop evolution and learnings
- [x] Real LLM tests passing (100% pass rate)

## 🚀 On Remote Machine: Quick Start (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/jplfaria/CogniscientAssistant.git
cd CogniscientAssistant

# 2. Checkout development branch
git checkout expansion-phase-tool-calling-and-ui

# 3. Run automated setup
./remote-setup.sh
# This will:
# - Check Python 3.11+
# - Create .venv
# - Install all dependencies
# - Generate BAML client
# - Run verification tests

# 4. Configure Argo credentials
cp .env.example .env
nano .env  # Add your Argo API key (NO VPN NEEDED!)

# 5. Verify setup
source .venv/bin/activate
pytest tests/unit/ -v
```

## 📚 Before Starting Development

### 1. Read PROJECT_HANDOFF.md
Contains essential context about:
- Dual mission (platform + methodology)
- Current implementation status
- Architecture and key components
- AI-assisted development loop
- Context optimization (ACE-FCA)
- Testing strategy
- Next steps and priorities

### 2. Run /research_codebase in Claude
Start a new Claude session and run:
```
/research_codebase
```

This will give Claude a deep understanding of:
- Project structure
- Implementation patterns
- Current progress (Phases 1-14 complete)
- Next tasks (Phase 15: Natural Language Interface)

### 3. Check Current Status
```bash
# See what's done
grep -E "^\- \[x\]" IMPLEMENTATION_PLAN.md | tail -10

# See what's next
grep -E "^\- \[ \]" IMPLEMENTATION_PLAN.md | head -5

# Check test status
pytest tests/ --collect-only | grep "test session starts"
```

## 🔄 Starting the Development Loop

Once setup is complete:

```bash
# Activate environment
source .venv/bin/activate

# Start the loop
./scripts/development/run-implementation-loop.sh
```

**Loop Features**:
- Automatic task detection from IMPLEMENTATION_PLAN.md
- Context optimization (60-80% reduction via ACE-FCA)
- Quality gates (tests, coverage, integration checks)
- Auto-commit on success
- Metrics tracking

**Loop Controls**:
- Pause: Ctrl+C
- Resume: Run script again
- Check metrics: `./scripts/development/run-implementation-loop.sh --optimization-report`
- Disable optimization: `touch .context_optimization_disabled`

## 🧪 Testing on Remote Machine

```bash
# Unit tests (fast, must pass)
pytest tests/unit/ -v

# Integration tests (some may_fail tests okay)
pytest tests/integration/ -v

# Real LLM tests (requires Argo access, NO VPN!)
pytest tests/integration/*_real.py -v --real-llm

# Check coverage
pytest tests/unit/ --cov=src --cov-report=term-missing
```

## 🎯 Current Priority: Phase 15

Next tasks in IMPLEMENTATION_PLAN.md:
1. Implement research session management commands
2. Create hypothesis exploration interface
3. Add review and ranking inspection commands
4. Implement export functionality (Markdown, JSON, PDF)
5. Add visualization commands for hypothesis clusters

## 📊 Project Status Summary

**Completed (Phases 1-14)**:
- ✅ Core infrastructure (Task Queue, Context Memory, Safety)
- ✅ LLM Integration (BAML + Argo Gateway)
- ✅ 6 AI Agents (Supervisor, Generation, Reflection, Ranking, Evolution, Proximity, Meta-Review)
- ✅ Tool handlers for agent operations
- ✅ Real LLM tests (30/30 passing)
- ✅ Context optimization (ACE-FCA)

**In Progress (Phase 15)**:
- 🚧 Natural Language Interface (CLI for researchers)
- 📋 Research session management
- 📋 Hypothesis exploration
- 📋 Export capabilities

**Metrics**:
- Test Coverage: 80.81%
- Real LLM Pass Rate: 100% (30/30)
- Context Reduction: 60-80%
- Phases Complete: 14/17

## 🐛 Troubleshooting

### Issue: BAML client not found
```bash
source .venv/bin/activate
.venv/bin/baml-cli generate
```

### Issue: Tests fail with Argo errors
- Check .env has correct BAML_BASE_URL and BAML_API_KEY
- Verify network connectivity (no VPN needed on Argonne network!)
- Test connection: `curl https://argo-api.example.org/v1/models`

### Issue: Context optimization not working
```bash
# Check if disabled
ls -la .context_optimization_disabled

# Remove to re-enable
rm .context_optimization_disabled

# Check metrics
tail -n 20 .context_optimization_metrics.log
```

### Issue: Integration tests failing
- Check `tests/integration/test_expectations.json` for may_fail list
- Some failures are expected (waiting for future phases)
- Focus on must_pass tests

## 📞 Getting Help

1. **PROJECT_HANDOFF.md**: Comprehensive context and troubleshooting
2. **CLAUDE.md**: Development guidelines for AI-assisted coding
3. **specs/*.md**: Detailed specifications for each component
4. **GitHub Issues**: https://github.com/jplfaria/CogniscientAssistant/issues

## 🎓 Key Learnings to Preserve

**DO PRESERVE**:
- Context optimization logic (months of experimentation)
- Test expectations (carefully tuned must_pass vs may_fail)
- BAML role structure (system + user required for Claude/Gemini)
- Development loop architecture (battle-tested)

**FEEL FREE TO EXPERIMENT**:
- Agent prompts (BAML functions) - tune for quality
- Tool configurations - thresholds are configurable
- Real LLM test assertions - may need relaxation over time

## 🌟 Success Indicators

You're ready to start developing when:
- [x] Repository cloned and on correct branch
- [x] Virtual environment activated
- [x] All dependencies installed
- [x] BAML client generated
- [x] Unit tests passing
- [x] PROJECT_HANDOFF.md read and understood
- [x] /research_codebase run in Claude
- [x] Loop running successfully

## 🚀 Ready to Go!

**On Argonne network = No VPN hassles!**

Direct Argo Gateway access means:
- ✅ No VPN connection drops
- ✅ No 503 errors
- ✅ Consistent performance
- ✅ Better for automated loops
- ✅ Easier debugging

Happy coding! 🎉

---

*Created*: October 24, 2025
*Last Updated*: Same day
*Next Review*: After successful remote machine setup
