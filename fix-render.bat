@echo off
chcp 65001 >nul
echo 🔧 修复Render部署问题

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 修复内容:
echo 1. 优化requirements.txt依赖
echo 2. 修复Python类型注解兼容性
echo 3. 创建启动脚本
echo 4. 更新Render配置
echo.

REM 提交修复
echo 📝 提交修复...
git add .
git commit -m "修复Render部署问题 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ 修复已推送到GitHub
echo.
echo 🚀 现在请按以下步骤重新部署:
echo.
echo 1. 进入Render Dashboard
echo 2. 点击 "Manual Deploy" 按钮
echo 3. 选择最新的提交 (修复后的版本)
echo 4. 等待构建完成
echo.
echo 🔍 如果仍然失败:
echo - 查看构建日志中的具体错误
echo - 参考 RENDER_TROUBLESHOOTING.md
echo - 考虑使用Railway作为备选方案
echo.
echo 💡 主要修复:
echo - 移除了jinja2依赖 (可能冲突)
echo - 固定了numpy版本
echo - 修复了Python类型注解
echo - 创建了简化的启动脚本
echo.
echo 🎉 修复完成！
pause
