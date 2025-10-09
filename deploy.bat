@echo off
chcp 65001 >nul
echo 🚀 开始部署论文搜索引擎...

REM 检查是否在正确的目录
if not exist "netlify.toml" (
    echo ❌ 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

REM 检查Git状态并提交更改
echo 📝 检查Git状态...
git status --porcelain >nul 2>&1
if %errorlevel% equ 0 (
    for /f %%i in ('git status --porcelain ^| find /c /v ""') do set changes=%%i
    if !changes! gtr 0 (
        echo 📝 检测到未提交的更改，正在提交...
        git add .
        git commit -m "准备部署到Netlify - %date% %time%"
    )
)

REM 推送到远程仓库
echo 📤 推送到远程仓库...
git push origin master

echo ✅ 代码已推送到GitHub
echo.
echo 🌐 现在请按以下步骤完成Netlify部署：
echo 1. 访问 https://netlify.com
echo 2. 点击 'New site from Git'
echo 3. 选择你的GitHub仓库
echo 4. 设置部署配置：
echo    - Build command: (留空)
echo    - Publish directory: frontend
echo 5. 点击 'Deploy site'
echo.
echo 📋 部署完成后，记得：
echo - 更新前端的默认API地址
echo - 部署后端服务（参考 DEPLOYMENT.md）
echo - 配置环境变量
echo.
echo 🎉 部署完成！
pause
