#!/usr/bin/env python3
"""
启动脚本 - 用于Render部署
"""
import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# 设置环境变量
os.environ.setdefault("LLM_PROVIDER", "openai")

if __name__ == "__main__":
    try:
        from app.main import app
        import uvicorn
        
        port = int(os.environ.get("PORT", 8000))
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=port,
            log_level="info"
        )
    except Exception as e:
        print(f"启动失败: {e}")
        sys.exit(1)
