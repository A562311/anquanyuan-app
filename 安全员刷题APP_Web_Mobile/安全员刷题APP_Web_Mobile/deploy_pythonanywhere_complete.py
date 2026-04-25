#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PythonAnywhere 完整部署指南
无需信用卡，完全免费
"""

GUIDE = """
========================================
PythonAnywhere 免费部署指南
========================================

平台特点：
- 完全免费，无需信用卡
- 支持SQLite持久化
- 每天3小时CPU时间（足够用）
- 永久在线

========================================
部署步骤
========================================

第1步：注册账号
----------------
1. 访问 https://www.pythonanywhere.com
2. 点击 "Start running Python online in less than a minute"
3. 填写：
   - Username: 你的用户名（将成为网站前缀）
   - Email: 你的邮箱
   - Password: 密码
4. 点击 "Create account"
5. 查收邮件，点击验证链接

第2步：上传代码
----------------
方法A - 网页上传：
1. 登录后点击 "Files" 标签
2. 点击 "Open Bash console here"
3. 在Bash中创建目录：
   $ mkdir anquanyuan-app
   $ cd anquanyuan-app

4. 回到Files标签
5. 进入 anquanyuan-app 文件夹
6. 点击 "Upload a file"
7. 上传所有项目文件
   （可以先把文件打包成zip上传，然后在Bash中解压）

方法B - Git克隆：
1. 点击 "Consoles" → "Bash"
2. 运行：
   $ git clone https://github.com/你的用户名/anquanyuan-app.git
   $ cd anquanyuan-app

第3步：创建虚拟环境
----------------
在Bash中运行：

$ cd ~/anquanyuan-app
$ python3.10 -m venv venv
$ source venv/bin/activate
$ pip install flask
$ deactivate

第4步：配置Web应用
----------------
1. 点击 "Web" 标签
2. 点击 "Add a new web app"
3. 选择 "Manual configuration"
4. 选择 "Python 3.10"
5. 点击 "Next"

第5步：配置WSGI文件
----------------
1. 在Web配置页面，找到 "Code"
2. 点击 "WSGI configuration file" 链接
3. 删除所有内容，替换为以下代码：

import sys
path = '/home/你的用户名/anquanyuan-app'
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application

4. 点击 "Save"
5. 将 "你的用户名" 替换为你的实际用户名

第6步：设置虚拟环境
----------------
1. 在Web配置页面，找到 "Virtualenv"
2. 填写：/home/你的用户名/anquanyuan-app/venv
3. 点击保存图标

第7步：设置静态文件
----------------
1. 找到 "Static files" 部分
2. 点击 "Add a new static files entry"
3. URL: /static/
4. Directory: /home/你的用户名/anquanyuan-app/static
5. 点击保存

第8步：上传数据库
----------------
1. 点击 "Files" 标签
2. 进入 anquanyuan-app/database 文件夹
3. 点击 "Upload a file"
4. 上传 questions.db 文件

第9步：重启应用
----------------
1. 回到 "Web" 标签
2. 点击 "Reload" 按钮
3. 等待几秒钟

第10步：访问网站
----------------
打开浏览器访问：
https://你的用户名.pythonanywhere.com

========================================
完成！
========================================

你的网站现在永久在线了！
可以发送链接到手机使用。

========================================
注意事项
========================================

1. 免费版限制：
   - 每天3小时CPU时间
   - 512MB存储空间
   - 对于刷题APP完全够用

2. 保持运行：
   - 网站会一直保持在线
   - 只有执行代码时消耗CPU时间

3. 更新代码：
   - 上传新文件到Files
   - 点击 Reload 重启

4. 查看日志：
   - Web标签 → Log files → error.log
   - 可以排查问题

========================================
"""

import os

# 创建WSGI配置文件模板
wsgi_config = '''import sys
path = '/home/{username}/anquanyuan-app'
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
'''

# 保存到文件
with open('wsgi_pythonanywhere.py', 'w', encoding='utf-8') as f:
    f.write(wsgi_config)

print(GUIDE)
print("\n" + "="*50)
print("已生成WSGI配置文件模板: wsgi_pythonanywhere.py")
print("请将 {username} 替换为你的实际用户名")
print("="*50)
