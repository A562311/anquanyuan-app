#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安全员刷题APP - 移动端网页版启动脚本
"""

import os
import sys
import shutil

# 添加当前目录到路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

def setup_database():
    """设置数据库"""
    db_dir = os.path.join(BASE_DIR, 'database')
    os.makedirs(db_dir, exist_ok=True)
    
    db_path = os.path.join(db_dir, 'questions.db')
    
    # 检查是否有源数据库
    source_db = os.path.join(BASE_DIR, '..', '安全员刷题APP', 'database', 'questions.db')
    
    if os.path.exists(source_db) and not os.path.exists(db_path):
        print('正在复制题库数据...')
        shutil.copy2(source_db, db_path)
        print('题库复制完成！')
    
    # 初始化数据库表
    from init_db import init_database
    init_database()

def main():
    print('=' * 50)
    print('安全员刷题APP - 移动端网页版')
    print('=' * 50)
    
    # 设置数据库
    setup_database()
    
    # 导入并启动应用
    from app import app
    
    print('\n启动服务器...')
    print('访问地址: http://0.0.0.0:5000')
    print('手机访问: http://<本机IP>:5000')
    print('\n按 Ctrl+C 停止服务器')
    print('=' * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)

if __name__ == '__main__':
    main()
