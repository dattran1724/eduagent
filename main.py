#!/usr/bin/env python3
"""
EDUAGENT - Educational Agent System
Entry point for running the educational agent
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.agents.edu_agent import build_graph
from src.state import State
from langchain_core.messages import HumanMessage
from src.langsmith_setup import get_langsmith_config, create_langsmith_session

def main():
    """Main function to run the educational agent"""
    print("🚀 Starting EDUAGENT...")
    
    try:
        # Build the agent graph
        graph = build_graph()
        
        # Initialize state
        initial_state = {
            "messages": [HumanMessage(content="Chào, tôi muốn lập kế hoạch học Toán 10")],
            "learning_goal": "",
            "expected_result": "",
            "deadline": "",
            "available_time": "",
            "current_ability": "",
            "learning_obstacles": [],
            "learning_preference": "",
            "specific_topics_interest": [],
            "notes": "",
            "profile_completed": False
        }
        
        # Create LangSmith session
        session_id = create_langsmith_session("main-session")
        
        # Run the agent with LangSmith tracing
        print("📚 Running educational agent...")
        result = graph.invoke(
            initial_state, 
            config=get_langsmith_config(session_id)
        )
        
        print("✅ Agent execution completed!")
        print(f"Final state: {result}")
        
    except Exception as e:
        print(f"❌ Error running agent: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
