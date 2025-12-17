import os
import redis
from typing import TypedDict, Annotated
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.redis import RedisSaver

# 1. 定义状态 (State)
class AgentState(TypedDict):
    # add_messages: 这是一个 Reducer，它会自动把新消息追加到历史列表里
    messages: Annotated[list, add_messages]

# 2. 初始化 Redis 记忆体 (Checkpointer)
# Zeabur 提供的 REDIS_URL 环境变量会自动注入
redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
# 创建 Redis 连接池
connection = redis.ConnectionPool.from_url(redis_url)
checkpointer = RedisSaver(connection)

# 3. 定义节点 (Node) - 真正的业务逻辑
def call_model(state: AgentState):
    # 自动读取环境变量 GOOGLE_API_KEY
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