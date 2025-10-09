@echo off
chcp 65001 >nul
echo 🚀 部署到Render - 前端(Netlify) + 后端(Render)

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 部署计划:
echo 1. 前端 → Netlify (静态网站)
echo 2. 后端 → Render (Python API)
echo.

REM 提交所有更改
echo 📝 提交代码更改...
git add .
git commit -m "准备Render部署 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ 代码已推送到GitHub
echo.
echo 🌐 现在请按以下步骤完成部署:
echo.
echo 📱 前端部署 (Netlify):
echo 1. 访问 https://netlify.com
echo 2. 点击 'New site from Git'
echo 3. 选择你的GitHub仓库
echo 4. 设置:
echo    - Build command: (留空)
echo    - Publish directory: frontend
echo 5. 点击 'Deploy site'
echo.
echo 🔧 后端部署 (Render):
echo 1. 访问 https://render.com
echo 2. 使用GitHub账号注册/登录
echo 3. 点击 'New' → 'Web Service'
echo 4. 连接你的GitHub仓库
echo 5. 配置服务:
echo    - Name: paper-search-backend
echo    - Environment: Python 3
echo    - Build Command: pip install -r requirements.txt
echo    - Start Command: uvicorn app.main:app --host 0.0.0.0 --port $PORT
echo    - Root Directory: backend
echo 6. 添加环境变量:
echo    - OPENAI_API_KEY: 你的OpenAI API密钥
echo    - LLM_PROVIDER: openai
echo    - OPENAI_MODEL: gpt-4o-mini
echo 7. 点击 'Create Web Service'
echo.
echo 🔗 配置连接:
echo 1. 等待Render部署完成
echo 2. 获取后端URL (格式: https://paper-search-backend-xxx.onrender.com)
echo 3. 更新前端默认API地址
echo 4. 测试完整功能
echo.
echo 💡 Render优势:
echo - 免费层有750小时/月
echo - 自动部署
echo - 简单易用
echo - 支持Python应用
echo.
echo 🎉 部署完成！
pause
