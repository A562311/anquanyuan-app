#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用 ngrok 快速暴露本地服务到公网
适合临时分享，无需部署
"""

import subprocess
import os
import sys
import time

NGROK_GUIDE = '''
========================================
ngrok 快速公网访问方案
========================================

方案A：使用ngrok（推荐临时使用）
----------------------------------------

1. 注册ngrok账号
   https://ngrok.com

2. 下载ngrok
   https://ngrok.com/download

3. 配置authtoken
   ngrok config add-authtoken 你的token

4. 启动本地服务
   python run.py

5. 开启ngrok隧道（新终端）
   ngrok http 5000

6. 获取公网链接
   Forwarding  https://xxxx.ngrok-free.app -> http://localhost:5000
   
   将 https://xxxx.ngrok-free.app 分享给手机访问

========================================
方案B：使用花生壳（国内稳定）
----------------------------------------

1. 注册花生壳账号
   https://hsk.oray.com

2. 下载花生壳客户端

3. 配置内网穿透
   - 内网主机: 127.0.0.1
   - 内网端口: 5000

4. 获取域名访问

========================================
方案C：使用cpolar（国内免费）
----------------------------------------

1. 注册cpolar
   https://cpolar.com

2. 下载安装

3. 启动隧道
   cpolar http 5000

4. 获取公网链接

========================================
'''

def start_with_ngrok():
    """自动启动ngrok"""
    print("正在启动本地服务...")
    
    # 检查ngrok是否安装
    try:
        result = subprocess.run(['ngrok', 'version'], capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ 未检测到ngrok，请先安装")
            print(NGROK_GUIDE)
            return
    except FileNotFoundError:
        print("❌ 未检测到ngrok，请先安装")
        print(NGROK_GUIDE)
        return
    
    print("✅ 检测到ngrok")
    print("\n请按以下步骤操作：")
    print("1. 确保已运行: python run.py")
    print("2. 新开终端运行: ngrok http 5000")
    print("3. 复制 https://xxx.ngrok-free.app 链接到手机")

if __name__ == '__main__':
    print(NGROK_GUIDE)
    start_with_ngrok()
