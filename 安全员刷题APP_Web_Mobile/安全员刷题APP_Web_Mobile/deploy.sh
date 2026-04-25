#!/bin/bash

# 安全员刷题APP - 自动部署脚本 (Mac/Linux)

echo "=========================================="
echo "   安全员刷题APP - 自动部署工具"
echo "=========================================="
echo ""

# 检查Git
if ! command -v git &> /dev/null; then
    echo "[错误] 未检测到Git，请先安装Git"
    echo "Mac: brew install git"
    echo "Linux: sudo apt install git"
    exit 1
fi

echo "[OK] Git已安装"

# 获取GitHub用户名
read -p "请输入你的GitHub用户名: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "[错误] GitHub用户名不能为空"
    exit 1
fi

REPO_NAME="anquanyuan-app"

echo ""
echo "=========================================="
echo "步骤1: 初始化Git仓库"
echo "=========================================="

if [ ! -d ".git" ]; then
    git init
    git add .
    git commit -m "Initial commit"
    echo "[OK] Git仓库初始化完成"
else
    echo "[OK] Git仓库已存在"
fi

echo ""
echo "=========================================="
echo "步骤2: 创建GitHub仓库"
echo "=========================================="
echo ""
echo "请按以下步骤操作："
echo "1. 访问: https://github.com/new"
echo "2. 仓库名称: $REPO_NAME"
echo "3. 选择 Public"
echo "4. 点击 'Create repository'"
echo ""
read -p "按回车键继续..."

echo ""
echo "=========================================="
echo "步骤3: 连接到远程仓库"
echo "=========================================="

git remote remove origin 2>/dev/null
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
echo "[OK] 远程仓库已连接"

echo ""
echo "=========================================="
echo "步骤4: 推送代码到GitHub"
echo "=========================================="

git branch -M main
git push -u origin main

if [ $? -ne 0 ]; then
    echo ""
    echo "[错误] 推送失败，请检查："
    echo "1. 是否已创建GitHub仓库"
    echo "2. GitHub用户名是否正确"
    echo "3. 网络连接是否正常"
    exit 1
fi

echo "[OK] 代码已推送到GitHub"

echo ""
echo "=========================================="
echo "步骤5: 部署到Render"
echo "=========================================="
echo ""
echo "请按以下步骤操作："
echo ""
echo "1. 访问: https://render.com"
echo "2. 点击 'Get Started for Free'"
echo "3. 用GitHub账号登录"
echo "4. 点击 'New +' -> 'Web Service'"
echo "5. 选择 '$REPO_NAME' 仓库"
echo "6. 填写配置："
echo "   - Name: $REPO_NAME"
echo "   - Environment: Python 3"
echo "   - Build Command: pip install -r requirements.txt"
echo "   - Start Command: gunicorn api.index:app"
echo "7. 点击 'Create Web Service'"
echo "8. 等待2-3分钟部署完成"
echo ""
echo "部署完成后，你会得到链接："
echo "https://$REPO_NAME.onrender.com"
echo ""
read -p "按回车键继续..."

echo ""
echo "=========================================="
echo "部署完成！"
echo "=========================================="
echo ""
echo "你的网站链接："
echo "https://$REPO_NAME.onrender.com"
echo ""
echo "发送这个链接到手机即可使用！"
echo ""
