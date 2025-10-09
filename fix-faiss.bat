@echo off
chcp 65001 >nul
echo 🔧 修复faiss-cpu依赖问题

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 修复内容:
echo - 更新faiss-cpu版本从1.8.0到1.12.0
echo - 修复依赖安装问题
echo.

REM 提交修复
echo 📝 提交faiss修复...
git add .
git commit -m "修复faiss-cpu版本问题 - 更新到1.12.0 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ faiss-cpu修复已推送到GitHub
echo.
echo 🚀 现在请重新部署:
echo.
echo 1. 进入Render Dashboard
echo 2. 点击 "Manual Deploy"
echo 3. 选择最新的提交
echo 4. 等待构建完成
echo.
echo 💡 修复说明:
echo - faiss-cpu==1.8.0 在Render上不可用
echo - 更新到 faiss-cpu==1.12.0 (最新可用版本)
echo - 这应该解决依赖安装问题
echo.
echo 🎉 修复完成！
pause
