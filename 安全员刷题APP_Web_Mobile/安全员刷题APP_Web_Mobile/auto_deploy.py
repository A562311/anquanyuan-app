#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安全员刷题APP - 自动部署脚本
一键部署到Render永久网站
"""

import os
import sys
import subprocess
import webbrowser
import time

def print_header():
    print("=" * 50)
    print("   安全员刷题APP - 自动部署工具")
    print("=" * 50)
    print()

def check_git():
    """检查Git是否安装"""
    try:
        subprocess.run(['git', '--version'], check=True, capture_output=True)
        print("[OK] Git已安装")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("[错误] 未检测到Git，请先安装Git")
        print("下载地址: https://git-scm.com/download")
        return False

def init_git():
    """初始化Git仓库"""
    if not os.path.exists('.git'):
        print("\n[步骤1] 初始化Git仓库...")
        subprocess.run(['git', 'init'], check=True)
        subprocess.run(['git', 'add', '.'], check=True)
        subprocess.run(['git', 'commit', '-m', 'Initial commit'], check=True)
        print("[OK] Git仓库初始化完成")
    else:
        print("\n[OK] Git仓库已存在")

def create_github_repo(username, repo_name):
    """创建GitHub仓库"""
    print("\n[步骤2] 创建GitHub仓库")
    print("-" * 50)
    print("请按以下步骤操作：")
    print(f"1. 访问: https://github.com/new")
    print(f"2. 仓库名称: {repo_name}")
    print(f"3. 选择 Public")
    print(f"4. 点击 'Create repository'")
    print()
    
    # 自动打开浏览器
    webbrowser.open('https://github.com/new')
    
    input("按回车键继续...")

def push_to_github(username, repo_name):
    """推送代码到GitHub"""
    print("\n[步骤3] 推送代码到GitHub...")
    
    # 设置远程仓库
    try:
        subprocess.run(['git', 'remote', 'remove', 'origin'], capture_output=True)
    except:
        pass
    
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    subprocess.run(['git', 'remote', 'add', 'origin', remote_url], check=True)
    
    # 创建main分支并推送
    subprocess.run(['git', 'branch', '-M', 'main'], check=True)
    result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], capture_output=True, text=True)
    
    if result.returncode != 0:
        print("[错误] 推送失败")
        print("请检查：")
        print("1. 是否已创建GitHub仓库")
        print("2. GitHub用户名是否正确")
        print("3. 网络连接是否正常")
        return False
    
    print("[OK] 代码已推送到GitHub")
    return True

def deploy_to_render(repo_name):
    """部署到Render"""
    print("\n[步骤4] 部署到Render")
    print("-" * 50)
    print("请按以下步骤操作：")
    print()
    print("1. 访问: https://render.com")
    print("2. 点击 'Get Started for Free'")
    print("3. 用GitHub账号登录")
    print("4. 点击 'New +' -> 'Web Service'")
    print(f"5. 选择 '{repo_name}' 仓库")
    print("6. 填写配置：")
    print(f"   - Name: {repo_name}")
    print("   - Environment: Python 3")
    print("   - Build Command: pip install -r requirements.txt")
    print("   - Start Command: gunicorn api.index:app")
    print("7. 点击 'Create Web Service'")
    print("8. 等待2-3分钟部署完成")
    print()
    print(f"部署完成后，你会得到链接：")
    print(f"https://{repo_name}.onrender.com")
    print()
    
    # 自动打开浏览器
    webbrowser.open('https://render.com')
    
    input("按回车键继续...")

def main():
    print_header()
    
    # 检查Git
    if not check_git():
        input("\n按回车键退出...")
        return
    
    # 获取GitHub用户名
    username = input("\n请输入你的GitHub用户名: ").strip()
    if not username:
        print("[错误] GitHub用户名不能为空")
        input("\n按回车键退出...")
        return
    
    repo_name = "anquanyuan-app"
    
    try:
        # 初始化Git
        init_git()
        
        # 创建GitHub仓库
        create_github_repo(username, repo_name)
        
        # 推送到GitHub
        if not push_to_github(username, repo_name):
            input("\n按回车键退出...")
            return
        
        # 部署到Render
        deploy_to_render(repo_name)
        
        # 完成
        print("\n" + "=" * 50)
        print("部署完成！")
        print("=" * 50)
        print()
        print(f"你的网站链接：")
        print(f"https://{repo_name}.onrender.com")
        print()
        print("发送这个链接到手机即可使用！")
        print()
        print("提示：")
        print("- 可以添加到手机主屏幕像APP一样使用")
        print("- 链接永久有效")
        print("- 题库包含1900道题目")
        print()
        
    except Exception as e:
        print(f"\n[错误] {str(e)}")
        print("请检查网络连接或手动部署")
    
    input("\n按回车键退出...")

if __name__ == '__main__':
    main()
