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

async def test_research():
    """Test running a simple research question."""
    
    print("🚀 Starting AI Co-Scientist Test...\n")
    
    # Initialize components
    print("📦 Initializing components...")
    task_queue = TaskQueue()
    context_memory = ContextMemory()
    supervisor = SupervisorAgent(
        task_queue=task_queue,
        context_memory=context_memory,
        config={'enable_safety_logging': False}
    )
    print("✅ Components initialized\n")
    
    # Create research goal
    research_goal = ResearchGoal(
        description="Why do ice cubes float in water?",
        constraints=["Must be scientifically accurate", "Should be concise"]
    )
    
    print(f"🔬 Research Question: {research_goal.description}")
    print(f"📋 Constraints: {', '.join(research_goal.constraints)}\n")
    
    # Start research
    print("🤖 Starting research (this will call real AI models via Argo)...")
    print("⏳ This may take 10-30 seconds...\n")
    
    try:
        result = await supervisor.start_research(research_goal)
        
        print("=" * 80)
        print("✅ RESEARCH COMPLETED!")
        print("=" * 80)
        print(f"\n📊 Research ID: {result.research_id}")
        print(f"📝 Tasks Created: {len(result.initial_tasks)}")
        print(f"⚡ Status: {result.status}\n")
        
        print("📋 Tasks breakdown:")
        for task in result.initial_tasks:
            print(f"  - {task.type}: Priority {task.priority}")
        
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
