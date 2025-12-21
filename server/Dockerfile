FROM python:3.11-slim

# 1. 安装 uv (复制编译好的二进制文件，速度极快)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

# 2. 复制依赖文件
COPY requirements.txt .

# 3. 使用 uv 安装依赖
# --system 表示直接安装到系统 Python，不创建虚拟环境 (Docker里通常不需要 venv)
RUN uv pip install --system --no-cache -r requirements.txt

COPY . .

CMD ["uvicorn", "server:server", "--host", "0.0.0.0", "--port", "8000"]