@echo off
chcp 65001 >nul
echo 🔧 修复缩进错误

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 修复内容:
echo - 修复了main.py中的缩进错误
echo - @app.get("/api/download") 装饰器现在正确缩进
echo.

REM 提交修复
echo 📝 提交缩进修复...
git add .
git commit -m "修复main.py缩进错误 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ 缩进修复已推送到GitHub
echo.
echo 🚀 现在请重新部署:
echo 1. 进入Render Dashboard
echo 2. 点击 "Manual Deploy"
echo 3. 选择最新的提交
echo 4. 等待构建完成
echo.
echo 💡 修复说明:
echo - 第45行的@app.get装饰器现在正确缩进在create_app()函数内
echo - 这应该解决IndentationError问题
echo.
echo 🎉 修复完成！
pause
