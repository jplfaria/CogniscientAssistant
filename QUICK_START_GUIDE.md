# AI Co-Scientist Quick Start Guide

## How to Test the AI Co-Scientist

### Option 1: Simple Python Test (Recommended for First Test)

Open a new terminal and run:

```bash
cd /Users/jplfaria/repos/CogniscientAssistant

# Activate virtual environment
source .venv/bin/activate

# Run the test script
python quick_start_test.py
```

**What this does:**
- Tests the core AI Co-Scientist with a simple question: "Why do ice cubes float in water?"
- Uses real AI models (o3, Claude, Gemini) via Argo Gateway
- Creates research tasks using the Supervisor Agent
- Takes ~10-30 seconds to complete

**Expected output:**
```
🚀 Starting AI Co-Scientist Test...
📦 Initializing components...
✅ Components initialized

🔬 Research Question: Why do ice cubes float in water?
📋 Constraints: Must be scientifically accurate, Should be concise

🤖 Starting research (this will call real AI models via Argo)...
⏳ This may take 10-30 seconds...

================================================================================
✅ RESEARCH COMPLETED!
================================================================================

📊 Research ID: res_abc123...
📝 Tasks Created: 5
⚡ Status: active

📋 Tasks breakdown:
  - hypothesis_generation: Priority 10
  - initial_review: Priority 8
  - ...

================================================================================
🎉 Test successful! The AI Co-Scientist is working!
================================================================================
```

### Option 2: Interactive Python Session

```bash
cd /Users/jplfaria/repos/CogniscientAssistant
source .venv/bin/activate
python
```

Then in Python:

```python
import asyncio
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.agents.generation import GenerationAgent
from src.core.models import ResearchGoal

# Initialize
task_queue = TaskQueue()
context_memory = ContextMemory()
agent = GenerationAgent(
    task_queue=task_queue,
    context_memory=context_memory,
    config={'enable_safety_logging': False}
)

# Ask a question
research_goal = ResearchGoal(
    description="What causes cells to age?",
    constraints=["Focus on molecular mechanisms"]
)

# Generate hypothesis (will call real AI)
async def generate():
    hypothesis = await agent.generate_hypothesis(
        research_goal=research_goal,
        generation_method='literature_based'
    )
    print(f"\n📝 Generated Hypothesis:\n{hypothesis.summary}\n")
    print(f"📊 Confidence: {hypothesis.confidence_score}")
    print(f"🔬 Category: {hypothesis.category}")
    return hypothesis

# Run it
h = asyncio.run(generate())
```

### Option 3: Full Research Workflow

```python
# File: test_full_research.py
import asyncio
from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.agents.generation import GenerationAgent
from src.agents.reflection import ReflectionAgent
from src.core.models import ResearchGoal

async def run_full_research():
    # Setup
    task_queue = TaskQueue()
    context_memory = ContextMemory()
    
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory
    )
    
    generation_agent = GenerationAgent(
        task_queue=task_queue,
        context_memory=context_memory
    )
    
    reflection_agent = ReflectionAgent(
        task_queue=task_queue,
        context_memory=context_memory
    )
    
    # Research question
    goal = ResearchGoal(
        description="How can we extend human healthspan?",
        constraints=[
            "Focus on interventions available within 10 years",
            "Must be safe and evidence-based"
        ]
    )
    
    # Step 1: Start research
    print("🔬 Starting research...")
    research = await supervisor.start_research(goal)
    print(f"✅ Research {research.research_id} started\n")
    
    # Step 2: Generate hypotheses
    print("💡 Generating hypotheses...")
    hypotheses = []
    for i in range(3):
        h = await generation_agent.generate_hypothesis(
            research_goal=goal,
            generation_method='literature_based'
        )
        hypotheses.append(h)
        print(f"  {i+1}. {h.summary[:100]}...")
    
    # Step 3: Review hypotheses  
    print("\n🔍 Reviewing hypotheses...")
    for i, h in enumerate(hypotheses):
        review = await reflection_agent.review_hypothesis(
            hypothesis=h,
            review_type='initial'
        )
        print(f"  {i+1}. Decision: {review.decision}, Score: {review.scores.quality:.2f}")
    
    print("\n✅ Full research workflow complete!")
    return hypotheses

if __name__ == "__main__":
    hypotheses = asyncio.run(run_full_research())
```

Save as `test_full_research.py` and run:
```bash
python test_full_research.py
```

## Environment Setup

### Required: Argo Gateway Configuration

Make sure your `.env` file has:
```bash
# Argo Gateway
BAML_BASE_URL=http://localhost:8000/v1
BAML_API_KEY=your-argo-api-key
BAML_MODEL=gpto3  # or claudeopus4, geminipro2, etc.
```

### Start Argo Proxy (if not running)

In a separate terminal:
```bash
cd /Users/jplfaria/repos/CogniscientAssistant
source .venv/bin/activate
./scripts/manage-argo-proxy.py start
```

Or use the daemon:
```bash
./scripts/argo-proxy-daemon.sh start
```

Check status:
```bash
curl http://localhost:8000/health
```

## Available Models

The system can use these models via Argo:

- **gpto3** - OpenAI o3 (best for reasoning)
- **claudeopus4** - Claude Opus 4 (best for creativity)
- **claudesonnet4** - Claude Sonnet 4 (balanced)
- **geminipro2** - Gemini 2.0 Pro (fast)

Change model by setting `BAML_MODEL` in `.env`

## Troubleshooting

### "ModuleNotFoundError: No module named 'baml_client'"
```bash
# Generate BAML client
baml-cli generate --from baml_src
```

### "Connection refused" errors
```bash
# Check Argo proxy is running
curl http://localhost:8000/health

# If not, start it:
./scripts/manage-argo-proxy.py start
```

### Import errors
```bash
# Reinstall in editable mode
cd /Users/jplfaria/repos/CogniscientAssistant
source .venv/bin/activate
pip install -e .
```

## Next Steps

After confirming the system works:

1. **Try different research questions** - Modify `quick_start_test.py`
2. **Test different agents** - Use Generation, Reflection, Ranking, Evolution
3. **Run full workflows** - See `test_full_research.py` example
4. **Check the CLI** - Once imports are fixed, try `aicoscientist research start "your question"`

## More Information

- **Documentation**: See `docs/` directory
- **Examples**: See `examples/` directory (if created)
- **Tests**: See `tests/integration/*_real.py` for real usage examples
- **BAML Functions**: See `baml_src/` for all available AI operations
