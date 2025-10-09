@echo off
chcp 65001 >nul
echo 🔧 修复Netlify部署问题

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

echo.
echo 📋 修复内容:
echo 1. 创建.netlifyignore文件忽略backend文件夹
echo 2. 更新netlify.toml配置
echo 3. 确保Netlify只构建前端
echo.

REM 提交修复
echo 📝 提交Netlify修复...
git add .
git commit -m "修复Netlify部署问题 - 忽略backend文件夹 - %date% %time%"

REM 推送代码
echo 📤 推送到GitHub...
git push origin master

echo.
echo ✅ Netlify修复已推送到GitHub
echo.
echo 🌐 现在请重新部署到Netlify:
echo.
echo 1. 进入Netlify Dashboard
echo 2. 找到你的站点
echo 3. 点击 "Trigger deploy" 或 "Deploy site"
echo 4. 等待部署完成
echo.
echo 🔍 如果仍然失败:
echo 1. 检查Netlify构建设置:
echo    - Build command: (留空)
echo    - Publish directory: frontend
echo    - Base directory: (留空)
echo 2. 确保没有设置Python相关的构建命令
echo.
echo 💡 修复说明:
echo - Netlify只应该构建前端静态文件
echo - 添加了.netlifyignore忽略backend文件夹
echo - 更新了netlify.toml配置
echo.
echo 🎉 修复完成！
pause
