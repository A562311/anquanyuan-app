#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
部署到 Vercel（免费Serverless托管）
Vercel: https://vercel.com
"""

import os
import sys

# 创建vercel.json配置文件
VERCEL_CONFIG = '''{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ],
  "env": {
    "FLASK_ENV": "production"
  }
}
'''

# 创建requirements.txt
REQUIREMENTS = '''flask==2.3.3
'''

# 写入配置文件
with open('vercel.json', 'w', encoding='utf-8') as f:
    f.write(VERCEL_CONFIG)

with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write(REQUIREMENTS)

print('=' * 50)
print('Vercel 免费部署指南')
print('=' * 50)
print()
print('1. 准备工作')
print('   - 安装Node.js: https://nodejs.org')
print('   - 安装Vercel CLI: npm i -g vercel')
print()
print('2. 登录Vercel')
print('   $ vercel login')
print()
print('3. 进入项目目录')
print('   $ cd 安全员刷题APP_Web_Mobile')
print()
print('4. 部署')
print('   $ vercel')
print()
print('   按提示操作：')
print('   - Set up and deploy? [Y/n] y')
print('   - Link to existing project? [y/N] n')
print('   - Project name: anquanyuan-app')
print()
print('5. 获取永久链接')
print('   部署完成后会显示：')
print('   https://anquanyuan-app.vercel.app')
print()
print('6. 分享给手机')
print('   直接发送链接到微信/QQ即可')
print()
print('=' * 50)
print('[OK] 已生成配置文件：')
print('  - vercel.json')
print('  - requirements.txt')
print('=' * 50)
