#!/usr/bin/env python3
"""Simple CLI for AI Co-Scientist - bypasses complex imports."""

import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from src.core.task_queue import TaskQueue
from src.core.context_memory import ContextMemory
from src.agents.generation import GenerationAgent
from src.core.models import ResearchGoal
from src.llm.argo_provider import ArgoLLMProvider


def print_help():
    """Print usage instructions."""
    print("""
AI Co-Scientist - Simple CLI

USAGE:
    python aicoscientist-simple.py ask "Your research question here"
    python aicoscientist-simple.py ask "Your question" --method debate

EXAMPLES:
    python aicoscientist-simple.py ask "Why do ice cubes float in water?"
    python aicoscientist-simple.py ask "What causes aging?" --method literature_based

GENERATION METHODS:
    literature_based  - Based on existing research (default)
    debate            - Multiple perspectives debating
    assumptions       - Challenge existing assumptions
    expansion         - Expand on existing ideas

OPTIONS:
    --help            - Show this help message
    --method METHOD   - Set generation method
""")


async def ask_question(question: str, method: str = "literature_based"):
    """Ask a research question and get a hypothesis."""

    print(f"\n🔬 Research Question: {question}")
    print(f"📋 Method: {method}")
    print("⏳ Generating hypothesis (this may take 10-30 seconds)...\n")

    # Initialize components
    task_queue = TaskQueue()
    context_memory = ContextMemory()
    llm_provider = ArgoLLMProvider()

    generation_agent = GenerationAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        llm_provider=llm_provider
    )

    # Create research goal
    research_goal = ResearchGoal(
        description=question,
        constraints=["Must be scientifically accurate", "Should be concise"]
    )

    try:
        # Generate hypothesis
        hypothesis = await generation_agent.generate_hypothesis(
            research_goal=research_goal,
            generation_method=method
        )

        # Display results
        print("=" * 80)
        print("✅ HYPOTHESIS GENERATED!")
        print("=" * 80)
        print(f"\n📝 Summary:\n{hypothesis.summary}\n")
        print(f"🔬 Category: {hypothesis.category}")
        print(f"📊 Confidence: {hypothesis.confidence_score:.2f}")
        print(f"💡 Novelty: {hypothesis.novelty_claim}\n")

        if hypothesis.assumptions:
            print(f"📋 Key Assumptions ({len(hypothesis.assumptions)}):")
            for i, assumption in enumerate(hypothesis.assumptions[:3], 1):
                print(f"  {i}. {assumption}")
            if len(hypothesis.assumptions) > 3:
                print(f"  ... and {len(hypothesis.assumptions) - 3} more")

        print("\n" + "=" * 80)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


def main():
    """Main CLI entry point."""
    args = sys.argv[1:]

    # Handle help
    if not args or args[0] == "--help":
        print_help()
        return 0

    # Handle ask command
    if args[0] == "ask":
        if len(args) < 2:
            print("❌ Error: No question provided")
            print("Usage: python aicoscientist-simple.py ask \"Your question\"")
            return 1

        question = args[1]
        method = "literature_based"

        # Parse optional --method flag
        if len(args) > 2 and args[2] == "--method" and len(args) > 3:
            method = args[3]

        exit_code = asyncio.run(ask_question(question, method))
        return exit_code

    else:
        print(f"❌ Unknown command: {args[0]}")
        print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
