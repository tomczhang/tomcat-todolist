import os
from typing import TypedDict, Annotated
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

# 1. 定义状态 (State)
class AgentState(TypedDict):
    # add_messages: 这是一个 Reducer，它会自动把新消息追加到历史列表里
    messages: Annotated[list, add_messages]

# 2. 初始化记忆体 (Checkpointer)
# 使用内存版本（开发测试用）
checkpointer = MemorySaver()

# 3. 定义节点 (Node) - 真正的业务逻辑
def call_model(state: AgentState):
    # 自动读取环境变量 GOOGLE_API_KEY
    print(f"DEBUG: Received messages: {state['messages']}")
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    response = model.invoke(state["messages"])
    # 返回的内容会自动被 add_messages 追加到 messages 列表中
    return {"messages": [response]}

# 4. 构建图 (Graph)
workflow = StateGraph(AgentState)

workflow.add_node("agent", call_model)
workflow.add_edge(START, "agent")
workflow.add_edge("agent", END)

# 5. 编译图 (带记忆功能)
# 这样每次调用时传入 thread_id，它就会自动去 Redis 找对应的历史记录
app = workflow.compile(checkpointer=checkpointer)