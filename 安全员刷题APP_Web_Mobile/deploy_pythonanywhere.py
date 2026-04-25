#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
部署到 PythonAnywhere（免费永久托管）
PythonAnywhere: https://www.pythonanywhere.com
"""

# 部署步骤：
DEPLOY_GUIDE = """
========================================
PythonAnywhere 免费部署指南
========================================

1. 注册账号
   - 访问 https://www.pythonanywhere.com
   - 点击 "Start running Python online in less than a minute"
   - 填写用户名、邮箱、密码注册

2. 上传代码
   方法A - 通过Git：
   - 在PythonAnywhere打开Bash
   - git clone https://github.com/yourusername/anquanyuan-app.git
   
   方法B - 手动上传：
   - 点击 Files 标签
   - 点击 "Upload a file" 上传所有文件

3. 创建虚拟环境
   $ cd ~/anquanyuan-app
   $ python3.10 -m venv venv
   $ source venv/bin/activate
   $ pip install flask

4. 配置Web应用
   - 点击 Web 标签
   - 点击 "Add a new web app"
   - 选择 "Manual configuration"
   - 选择 Python 3.10
   
5. 配置WSGI文件
   - 点击 "WSGI configuration file" 链接
   - 替换内容为下面的代码

6. 设置静态文件
   - 在Web配置页面找到 "Static files"
   - URL: /static/
   - Directory: /home/你的用户名/anquanyuan-app/static

7. 重启应用
   - 点击 "Reload" 按钮

8. 访问网站
   - 你的用户名.pythonanywhere.com

========================================
"""

WSGI_CONFIG = '''
import sys
path = '/home/你的用户名/anquanyuan-app'
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
'''

print(DEPLOY_GUIDE)
print("\nWSGI配置代码：")
print(WSGI_CONFIG)
