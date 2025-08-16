#!/usr/bin/env python3
"""
Test individual nodes to verify they work correctly
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.agents.profile_collector import ProfileCollector
from src.agents.overview_planner import OverViewPlanner
from src.clients.llm import LLMClient
from src.state import State
from langchain_core.messages import HumanMessage

def test_profile_collector():
    """Test ProfileCollector node"""
    print("🧪 Testing ProfileCollector...")
    
    # Initialize
    llm_client = LLMClient(model="meta-llama/llama-4-scout-17b-16e-instruct", api_provider="groq")
    profile_collector = ProfileCollector(llm_client=llm_client)
    
    # Test state
    test_state = {
        "messages": [HumanMessage(content="Tôi muốn học Toán 10, tôi có 2h/ngày, deadline là tháng 6")],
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
    
    try:
        result = profile_collector(test_state)
        print("✅ ProfileCollector test passed!")
        print(f"Result: {result}")
        return result
    except Exception as e:
        print(f"❌ ProfileCollector test failed: {e}")
        import traceback
        traceback.print_exc()
        return None

def test_overview_planner():
    """Test OverviewPlanner node"""
    print("🧪 Testing OverviewPlanner...")
    
    # Initialize
    llm_client = LLMClient(model="meta-llama/llama-4-scout-17b-16e-instruct", api_provider="groq")
    overview_planner = OverViewPlanner(llm_client=llm_client)
    
    # Test state with completed profile
    test_state = {
        "messages": [HumanMessage(content="Tôi muốn học Toán 10")],
        "learning_goal": "Ôn thi THPT",
        "expected_result": "Đạt điểm 8+ môn Toán",
        "deadline": "2025-06-30",
        "available_time": "2h/ngày",
        "current_ability": "Trung bình",
        "learning_obstacles": ["Khó hiểu đại số", "Thiếu thời gian"],
        "learning_preference": "Học qua video và bài tập",
        "specific_topics_interest": ["Hàm số", "Phương trình"],
        "notes": "Cần tập trung vào phần đại số",
        "profile_completed": True
    }
    
    try:
        import asyncio
        result = asyncio.run(overview_planner(test_state))
        print("✅ OverviewPlanner test passed!")
        print(f"Result: {result}")
        return result
    except Exception as e:
        print(f"❌ OverviewPlanner test failed: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    print("🚀 Starting individual node tests...")
    
    # Test ProfileCollector
    profile_result = test_profile_collector()
    
    # Test OverviewPlanner
    if profile_result:
        overview_result = test_overview_planner()
    
    print("🏁 All tests completed!")

