from graphviz import Digraph

# Tạo sơ đồ ngang
dot = Digraph(comment="Flow hệ thống học tập AI - Multi Agent", format="png")
dot.attr(rankdir='LR', size="16,9")  # Tỉ lệ ngang laptop

# Người dùng
dot.node("user", "Người dùng", shape="oval", style="filled", fillcolor="#B3E5FC")

# Dashboard
dot.node("dashboard", "Dashboard\n(Lịch học + Tiến độ)", shape="box", style="rounded,filled", fillcolor="#81D4FA")

# Thi thử
dot.node("practice", "Thi thử\n(Chọn chương, độ khó, số câu)", shape="box", style="rounded,filled", fillcolor="#4FC3F7")

# Kết quả thi
dot.node("result", "Kết quả thi\n(Biểu đồ + Nhận xét)", shape="box", style="rounded,filled", fillcolor="#29B6F6")

# Lên kế hoạch học tập
dot.node("plan", "Kế hoạch học tập\n(Điều chỉnh với AI)", shape="box", style="rounded,filled", fillcolor="#0288D1", fontcolor="white")

# Chatbot
dot.node("chatbot", "Chatbot Giao tiếp", shape="box", style="rounded,filled", fillcolor="#039BE5", fontcolor="white")

# Các Agent
dot.node("agent_exam", "Agent Đề thi", shape="ellipse", style="filled", fillcolor="#80DEEA")
dot.node("agent_analysis", "Agent Phân tích kết quả", shape="ellipse", style="filled", fillcolor="#4DD0E1")
dot.node("agent_plan", "Agent Lập kế hoạch", shape="ellipse", style="filled", fillcolor="#26C6DA")

# Flow
dot.edges([("user", "dashboard"), ("user", "practice"), ("user", "chatbot")])
dot.edge("practice", "agent_exam", label="AI chọn đề phù hợp")
dot.edge("agent_exam", "practice", label="Trả đề thi")
dot.edge("practice", "result", label="Nộp bài")
dot.edge("result", "agent_analysis", label="Phân tích điểm mạnh/yếu")
dot.edge("agent_analysis", "result", label="Nhận xét")
dot.edge("result", "agent_plan", label="Yêu cầu tạo kế hoạch học tập")
dot.edge("agent_plan", "plan", label="Kế hoạch học tập cá nhân hóa")
dot.edge("chatbot", "agent_plan", label="Yêu cầu lập kế hoạch")
dot.edge("chatbot", "agent_exam", label="Yêu cầu tạo đề thi")

# Xuất file
file_path = "/mnt/data/flow_he_thong_multi_agent_horizontal"
dot.render(file_path, cleanup=True)
file_path + ".png"
