import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src.agents.profile_collector import ProfileCollector
from src.clients.llm import LLMClient
from src.state import State
from langchain_core.messages import HumanMessage

if __name__ == "__main__":
    # Khởi tạo LLMClient
    llm_client = LLMClient(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        api_provider="groq",
    )

    # Tạo state mẫu với một message human
    state = {
        "messages": [
            HumanMessage(content="Tôi muốn tạo đề thi chương 2, mức độ cơ bản, 10 câu.")
        ],
        # "learning_goal": "Làm đề thi thử",
        # "expected_result": "Được đề thi phù hợp",
        # "deadline": "2025-07-31",
        # "available_time": "Tối thứ 7, chủ nhật",
        # "current_ability": "Trung bình",
        # "learning_obstacles": ["Chưa nắm chắc lý thuyết"],
        # "learning_preference": "Làm bài tập thực hành",
        # "specific_topics_interest": ["Chương 2"],
        # "notes": "Không có ghi chú thêm"
    }

    # Khởi tạo agent
    agent = ProfileCollector(llm_client=llm_client)

    # Lấy graph agent
    graph = agent(state)

    # Chạy thử agent (một vòng)
    result = graph.invoke({"messages": state["messages"]})

    print("Kết quả:")
    print(result) 