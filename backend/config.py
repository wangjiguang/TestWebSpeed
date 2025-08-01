import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 服务器配置
SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "5000"))

# 测试配置
TEST_FILE_SIZES = [1024 * 1024, 5 * 1024 * 1024, 10 * 1024 * 1024]  # 1MB, 5MB, 10MB
PING_COUNT = 20
PING_TIMEOUT = 2.0  # 秒
JITTER_SAMPLE_COUNT = 10

# 安全配置
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# 日志配置
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "speedtest.log")