#!/usr/bin/env python3
"""
Test EDUAGENT with LangSmith tracing and monitoring
"""

import sys
import os
from pathlib import Path
import time
from datetime import datetime

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.agents.edu_agent import build_graph
from langchain_core.messages import HumanMessage
from src.langsmith_setup import get_langsmith_config, create_langsmith_session, langsmith_manager

def test_with_langsmith_tracing():
    """Test the complete flow with LangSmith tracing"""
    print("🚀 Testing EDUAGENT with LangSmith tracing...")
    
    if not langsmith_manager.is_enabled:
        print("⚠️  LangSmith is not enabled. Please set LANGCHAIN_API_KEY in your .env file")
        return
    
    try:
        # Build the agent graph
        graph = build_graph()
        
        # Test scenarios with detailed tracing
        test_scenarios = [
            {
                "name": "Basic Study Plan",
                "input": "Chào, tôi muốn lập kế hoạch học Toán 10",
                "expected_profile_completed": True
            },
            {
                "name": "Detailed Profile Collection",
                "input": "Tôi muốn học Toán 10, tôi có 2h/ngày, deadline tháng 6, trình độ trung bình",
                "expected_profile_completed": True
            },
            {
                "name": "Specific Goal Request",
                "input": "Tôi muốn ôn thi THPT môn Toán, đạt điểm 8+, có 3h/ngày",
                "expected_profile_completed": True
            }
        ]
        
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"\n📝 Test {i}: {scenario['name']}")
            print(f"Input: {scenario['input']}")
            
            # Create unique session for each test
            session_id = create_langsmith_session(f"test-{i}-{scenario['name'].replace(' ', '-')}")
            
            # Initialize state
            initial_state = {
                "messages": [HumanMessage(content=scenario['input'])],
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
            
            # Record start time
            start_time = time.time()
            
            # Run the agent with LangSmith tracing
            result = graph.invoke(
                initial_state, 
                config=get_langsmith_config(session_id)
            )
            
            # Record end time
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Log test results to LangSmith
            langsmith_manager.log_test_run(
                test_name=scenario['name'],
                input_data={
                    "user_input": scenario['input'],
                    "session_id": session_id
                },
                output_data={
                    "profile_completed": result.get('profile_completed', False),
                    "messages_count": len(result.get('messages', [])),
                    "execution_time": execution_time,
                    "has_profile_user": 'profile_user' in result
                }
            )
            
            # Print results
            print("✅ Test completed!")
            print(f"Session ID: {session_id}")
            print(f"Execution time: {execution_time:.2f}s")
            print(f"Profile completed: {result.get('profile_completed', False)}")
            print(f"Messages count: {len(result.get('messages', []))}")
            
            # Show last AI message
            messages = result.get('messages', [])
            if messages:
                last_ai_message = None
                for msg in reversed(messages):
                    if msg.type == 'ai':
                        last_ai_message = msg
                        break
                
                if last_ai_message:
                    print(f"Last AI response: {last_ai_message.content[:100]}...")
            
            print("-" * 60)
            
        print(f"\n🎉 All tests completed! Check LangSmith dashboard for detailed traces.")
        print(f"Project: {langsmith_manager.client.project_name if langsmith_manager.client else 'Unknown'}")
        
    except Exception as e:
        print(f"❌ Error in LangSmith test: {e}")
        import traceback
        traceback.print_exc()

def interactive_test_with_langsmith():
    """Interactive test with LangSmith tracing"""
    print("🤖 Interactive testing with LangSmith...")
    
    if not langsmith_manager.is_enabled:
        print("⚠️  LangSmith is not enabled. Please set LANGCHAIN_API_KEY in your .env file")
        return
    
    try:
        # Build the agent graph
        graph = build_graph()
        
        # Create session for interactive mode
        session_id = create_langsmith_session("interactive-session")
        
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
        print(f"Session ID: {session_id}")
        
        message_count = 0
        
        while True:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() == 'quit':
                break
            
            message_count += 1
            
            # Add user message to state
            state["messages"].append(HumanMessage(content=user_input))
            
            # Record start time
            start_time = time.time()
            
            # Run the agent with LangSmith tracing
            result = graph.invoke(
                state, 
                config=get_langsmith_config(session_id)
            )
            
            # Record end time
            execution_time = time.time() - start_time
            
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
            
            # Show session info
            print(f"📊 Message #{message_count} | Time: {execution_time:.2f}s | Profile: {result.get('profile_completed', False)}")
        
        print("👋 Interactive mode ended.")
        print(f"Total messages: {message_count}")
        print(f"Session ID: {session_id}")
        
    except Exception as e:
        print(f"❌ Error in interactive mode: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("🧪 EDUAGENT LangSmith Testing Suite")
    print("1. Run automated tests with LangSmith tracing")
    print("2. Interactive mode with LangSmith tracing")
    
    choice = input("Choose test mode (1 or 2): ").strip()
    
    if choice == "1":
        test_with_langsmith_tracing()
    elif choice == "2":
        interactive_test_with_langsmith()
    else:
        print("Invalid choice. Running automated tests...")
        test_with_langsmith_tracing()
