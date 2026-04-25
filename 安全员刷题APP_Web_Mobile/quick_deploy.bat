@echo off
chcp 65001 >nul
echo ==========================================
echo    安全员刷题APP - 快速部署工具
echo ==========================================
echo.
echo 请选择部署方式：
echo.
echo  [1] Vercel部署 (推荐 - 免费永久)
echo  [2] PythonAnywhere部署 (免费永久)
echo  [3] ngrok临时分享 (5分钟搞定)
echo  [4] 查看详细部署指南
echo.
echo ==========================================
set /p choice=请输入选项 (1-4): 

if "%choice%"=="1" goto vercel
if "%choice%"=="2" goto pythonanywhere
if "%choice%"=="3" goto ngrok
if "%choice%"=="4" goto guide

echo 无效选项
goto end

:vercel
echo.
echo [Vercel部署]
echo.
echo 步骤：
echo 1. 确保已安装Node.js: https://nodejs.org
echo 2. 安装Vercel CLI: npm i -g vercel
echo 3. 登录: vercel login
echo 4. 运行: vercel
echo.
echo 正在生成配置文件...
python deploy_vercel.py
echo.
echo 现在运行: vercel
goto end

:pythonanywhere
echo.
echo [PythonAnywhere部署]
echo.
echo 步骤：
echo 1. 访问 https://www.pythonanywhere.com 注册
echo 2. 上传代码到Files
echo 3. 创建虚拟环境并安装flask
echo 4. 配置Web应用
echo.
python deploy_pythonanywhere.py
goto end

:ngrok
echo.
echo [ngrok临时分享]
echo.
echo 步骤：
echo 1. 确保本地服务已运行: python run.py
echo 2. 下载ngrok: https://ngrok.com/download
echo 3. 注册并获取token
echo 4. 运行: ngrok http 5000
echo 5. 复制https链接到手机
echo.
python deploy_ngrok.py
goto end

:guide
echo.
echo 正在打开部署指南...
start DEPLOY_GUIDE.md
goto end

:end
echo.
echo 按任意键退出...
pause >nul
