#!/usr/bin/env python3
"""
Test the complete flow like a real chatbot
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.agents.edu_agent import build_graph
from langchain_core.messages import HumanMessage
from src.langsmith_setup import get_langsmith_config, create_langsmith_session

def test_full_flow():
    """Test the complete educational agent flow"""
    print("🚀 Testing complete EDUAGENT flow...")
    
    try:
        # Build the agent graph
        graph = build_graph()
        
        # Test different conversation scenarios
        test_scenarios = [
            {
                "name": "Basic study plan request",
                "initial_message": "Chào, tôi muốn lập kế hoạch học Toán 10"
            },
            {
                "name": "Detailed profile request", 
                "initial_message": "Tôi muốn học Toán 10, tôi có 2h/ngày, deadline tháng 6, trình độ trung bình"
            },
            {
                "name": "Specific goal request",
                "initial_message": "Tôi muốn ôn thi THPT môn Toán, đạt điểm 8+, có 3h/ngày"
            }
        ]
        
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"\n📝 Test {i}: {scenario['name']}")
            print(f"Input: {scenario['initial_message']}")
            
            # Initialize state
            initial_state = {
                "messages": [HumanMessage(content=scenario['initial_message'])],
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
            session_id = create_langsmith_session(f"test-{i}-{scenario['name']}")
            
            # Run the agent with LangSmith tracing
            result = graph.invoke(
                initial_state, 
                config=get_langsmith_config(session_id)
            )
            
            print("✅ Test completed!")
            print(f"Final messages count: {len(result.get('messages', []))}")
            print(f"Profile completed: {result.get('profile_completed', False)}")
            
            # Show last few messages
            messages = result.get('messages', [])
            if messages:
                print("Last messages:")
                for msg in messages[-3:]:  # Show last 3 messages
                    print(f"  {msg.type}: {msg.content[:100]}...")
            
            print("-" * 50)
            
    except Exception as e:
        print(f"❌ Error in full flow test: {e}")
        import traceback
        traceback.print_exc()

def test_interactive_mode():
    """Test interactive mode like a real chatbot"""
    print("🤖 Testing interactive mode...")
    
    try:
        # Build the agent graph
        graph = build_graph()
        
        # Initialize state
        state = {
            "messages": [],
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
        
        print("💬 Interactive mode started. Type 'quit' to exit.")
        
        while True:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() == 'quit':
                break
            
            # Add user message to state
            state["messages"].append(HumanMessage(content=user_input))
            
            # Create LangSmith session for interactive mode
            session_id = create_langsmith_session("interactive-session")
            
            # Run the agent with LangSmith tracing
            result = graph.invoke(
                state, 
                config=get_langsmith_config(session_id)
            )
            
            # Update state with result
            state = result
            
            # Show AI response
            messages = result.get('messages', [])
            if messages:
                last_ai_message = None
                for msg in reversed(messages):
                    if msg.type == 'ai':
                        last_ai_message = msg
                        break
                
                if last_ai_message:
                    print(f"🤖 AI: {last_ai_message.content}")
                else:
                    print("🤖 AI: (No response generated)")
            
            # Show current state info
            print(f"📊 Profile completed: {result.get('profile_completed', False)}")
            if result.get('profile_user'):
                profile = result['profile_user']
                print(f"📋 Learning goal: {profile.get('learning_goal', 'Not set')}")
                print(f"⏰ Available time: {profile.get('available_time', 'Not set')}")
        
        print("👋 Interactive mode ended.")
        
    except Exception as e:
        print(f"❌ Error in interactive mode: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("🧪 EDUAGENT Testing Suite")
    print("1. Test full flow with predefined scenarios")
    print("2. Test interactive mode")
    
    choice = input("Choose test mode (1 or 2): ").strip()
    
    if choice == "1":
        test_full_flow()
    elif choice == "2":
        test_interactive_mode()
    else:
        print("Invalid choice. Running full flow test...")
        test_full_flow()

