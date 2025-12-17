from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langserve import add_routes
from graph import app as graph_app  # 导入我们刚才写的图

app = FastAPI(
    title="Todo AI Agent",
    version="1.0",
    description="A smart Todo List assistant powered by LangGraph & Gemini"
)

# 配置 CORS，允许你的 Electron 前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境建议改为你的前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def redirect_root_to_docs():
    return {"message": "Server is running! Go to /docs to see the API."}

# 核心：将 LangGraph 挂载到 /invoke 路径
add_routes(
    app,
    graph_app,
    path="/agent",
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)