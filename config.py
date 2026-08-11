import os

# 基础路径配置
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_DIR = os.path.join(BASE_DIR, "memory")
DB_PATH = os.path.join(MEMORY_DIR, "pet.db")

# 🚀 核心修改区：对接本地 vLLM 服务
OPENAI_API_BASE = "http://localhost:8000/v1"
OPENAI_API_KEY = "EMPTY"  # 本地开源模型不需要真实的 Key，随便填即可
OPENAI_MODEL = "Qwen/Qwen2.5-7B-Instruct"

# 确保目录存在
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MEMORY_DIR, exist_ok=True)