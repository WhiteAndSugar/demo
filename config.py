import os
from typing import Optional

# 加载 .env 文件
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    # 数据库配置
    DATABASE_URL: str = (
        "postgresql://neondb_owner:npg_NC8p7jtzrxbM@ep-curly-firefly-aeu2xzte-pooler.c-2.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    )

    # DeepSeek API配置
    DEEPSEEK_API_KEY: str = ""

    # 其他可能的配置项
    DASHSCOPE_API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
