@echo off
chcp 65001 >nul
echo 🚀 部署前端到Netlify

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 部署内容:
echo - 前端已配置连接后端: https://paper-search-backend.onrender.com
echo - 准备部署到Netlify
echo.

REM 提交更改
echo 📝 提交前端配置...
git add .
git commit -m "配置前端连接Render后端 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ 前端配置已推送到GitHub
echo.
echo 🌐 现在请部署前端到Netlify:
echo.
echo 1. 访问 https://netlify.com
echo 2. 点击 'New site from Git'
echo 3. 选择你的GitHub仓库
echo 4. 设置:
echo    - Build command: (留空)
echo    - Publish directory: frontend
echo 5. 点击 'Deploy site'
echo.
echo 🔗 后端已就绪:
echo - URL: https://paper-search-backend.onrender.com
echo - 状态: Live
echo.
echo 🎉 准备完成！
pause
