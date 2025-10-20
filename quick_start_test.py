#!/usr/bin/env python3
"""Quick test script to verify the AI Co-Scientist is working."""

import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.agents.supervisor import SupervisorAgent
from src.core.models import ResearchGoal
from src.llm.argo_provider import ArgoLLMProvider

async def test_research():
    """Test running a simple hypothesis generation."""

    print("🚀 Starting AI Co-Scientist Test...\n")

    # Initialize components
    print("📦 Initializing components...")
    task_queue = TaskQueue()
    context_memory = ContextMemory()
    llm_provider = ArgoLLMProvider()

    # Import GenerationAgent for actual testing
    from src.agents.generation import GenerationAgent

    generation_agent = GenerationAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )
    print("✅ Components initialized\n")

    # Create research goal
    research_goal = ResearchGoal(
        description="Why do ice cubes float in water?",
        constraints=["Must be scientifically accurate", "Should be concise"]
    )

    print(f"🔬 Research Question: {research_goal.description}")
    print(f"📋 Constraints: {', '.join(research_goal.constraints)}\n")

    # Generate hypothesis
    print("🤖 Generating hypothesis (this will call real AI models via Argo)...")
    print("⏳ This may take 10-30 seconds...\n")

    try:
        hypothesis = await generation_agent.generate_hypothesis(
            research_goal=research_goal,
            generation_method='literature_based'
        )

        print("=" * 80)
        print("✅ HYPOTHESIS GENERATED!")
        print("=" * 80)
        print(f"\n📝 Summary: {hypothesis.summary}\n")
        print(f"🔬 Category: {hypothesis.category}")
        print(f"📊 Confidence: {hypothesis.confidence_score:.2f}")
        print(f"💡 Novelty: {hypothesis.novelty_claim[:100]}...")
        print(f"📋 Assumptions: {len(hypothesis.assumptions)} assumptions")

        print("\n" + "=" * 80)
        print("🎉 Test successful! The AI Co-Scientist is working!")
        print("=" * 80)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(test_research())
    sys.exit(exit_code)
