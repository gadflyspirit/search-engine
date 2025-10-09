#!/usr/bin/env python3
"""
启动脚本 - 用于Render部署
"""
import os
import sys

# 设置环境变量
os.environ.setdefault("LLM_PROVIDER", "openai")

if __name__ == "__main__":
    try:
        print("正在启动服务...")
        from app.main import app
        import uvicorn
        
        port = int(os.environ.get("PORT", 8000))
        print(f"启动端口: {port}")
        
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=port,
            log_level="info"
        )
    except Exception as e:
        print(f"启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
