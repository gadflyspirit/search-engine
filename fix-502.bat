@echo off
chcp 65001 >nul
echo 🔧 修复502错误

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 修复内容:
echo 1. 简化启动脚本
echo 2. 创建最小化依赖文件
echo 3. 创建简化版API用于测试
echo.

REM 提交修复
echo 📝 提交502修复...
git add .
git commit -m "修复502错误 - 简化启动和依赖 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ 502修复已推送到GitHub
echo.
echo 🚀 现在请按以下步骤操作:
echo.
echo 1. 进入Render Dashboard
echo 2. 点击 "Manual Deploy"
echo 3. 选择最新的提交
echo 4. 等待构建完成
echo.
echo 🔍 如果仍然502:
echo 1. 检查Render日志中的具体错误
echo 2. 确保设置了OPENAI_API_KEY环境变量
echo 3. 考虑使用简化版API (main-simple.py)
echo.
echo 💡 修复说明:
echo - 简化了启动脚本，添加了更多调试信息
echo - 创建了最小化依赖文件
echo - 创建了简化版API用于测试
echo.
echo 🎉 修复完成！
pause
