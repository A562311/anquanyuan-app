#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安全员考试刷题APP - 移动端网页版本
支持手机浏览器访问的响应式Web应用
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import json
import random
import os
from datetime import datetime

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = 'anquan_yuan_2024_mobile_web'

# 数据库路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database', 'questions.db')

def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """首页"""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """获取学习统计"""
    conn = get_db()
    cursor = conn.cursor()
    
    # 总题数
    cursor.execute('SELECT COUNT(*) FROM questions')
    total = cursor.fetchone()[0]
    
    # 各类型题数
    cursor.execute('SELECT type, COUNT(*) FROM questions GROUP BY type')
    type_counts = dict(cursor.fetchall())
    
    # 已答题数
    cursor.execute('SELECT COUNT(DISTINCT question_id) FROM user_progress')
    answered = cursor.fetchone()[0]
    
    # 正确率
    cursor.execute('SELECT COUNT(*) FROM user_progress WHERE is_correct=1')
    correct = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM user_progress')
    total_answered = cursor.fetchone()[0]
    accuracy = round(correct / total_answered * 100, 1) if total_answered > 0 else 0
    
    # 错题数
    cursor.execute('SELECT COUNT(*) FROM wrong_questions')
    wrong_count = cursor.fetchone()[0]
    
    # 收藏数
    cursor.execute('SELECT COUNT(*) FROM favorites')
    fav_count = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total': total,
        'type_counts': type_counts,
        'answered': answered,
        'accuracy': accuracy,
        'wrong_count': wrong_count,
        'fav_count': fav_count
    })

@app.route('/api/questions')
def get_questions():
    """获取题目列表"""
    q_type = request.args.get('type', 'all')
    mode = request.args.get('mode', 'order')
    limit = request.args.get('limit', 0, type=int)
    
    conn = get_db()
    cursor = conn.cursor()
    
    query = 'SELECT * FROM questions WHERE 1=1'
    params = []
    
    if q_type != 'all':
        query += ' AND type = ?'
        params.append(q_type)
    
    if mode == 'random':
        query += ' ORDER BY RANDOM()'
    else:
        query += ' ORDER BY id'
    
    if limit > 0:
        query += ' LIMIT ?'
        params.append(limit)
    
    cursor.execute(query, params)
    questions = cursor.fetchall()
    conn.close()
    
    result = []
    for q in questions:
        result.append({
            'id': q['id'],
            'type': q['type'],
            'chapter': q['chapter'],
            'question': q['question'],
            'options': json.loads(q['options']),
            'answer': q['answer'],
            'explanation': q['explanation'],
            'difficulty': q['difficulty']
        })
    
    return jsonify(result)

@app.route('/api/question/<int:qid>')
def get_question(qid):
    """获取单题详情"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM questions WHERE id = ?', (qid,))
    q = cursor.fetchone()
    conn.close()
    
    if not q:
        return jsonify({'error': '题目不存在'}), 404
    
    return jsonify({
        'id': q['id'],
        'type': q['type'],
        'chapter': q['chapter'],
        'question': q['question'],
        'options': json.loads(q['options']),
        'answer': q['answer'],
        'explanation': q['explanation'],
        'difficulty': q['difficulty']
    })

@app.route('/api/submit_answer', methods=['POST'])
def submit_answer():
    """提交答案"""
    data = request.json
    question_id = data.get('question_id')
    user_answer = data.get('answer', '').upper()
    practice_type = data.get('practice_type', 'order')
    
    conn = get_db()
    cursor = conn.cursor()
    
    # 获取正确答案
    cursor.execute('SELECT answer, explanation FROM questions WHERE id = ?', (question_id,))
    result = cursor.fetchone()
    
    if not result:
        conn.close()
        return jsonify({'error': '题目不存在'}), 404
    
    correct_answer = result['answer'].upper()
    explanation = result['explanation']
    
    # 判断是否正确
    is_correct = user_answer == correct_answer
    
    # 记录答题
    cursor.execute('''
        INSERT INTO user_progress (question_id, is_correct, user_answer, practice_type)
        VALUES (?, ?, ?, ?)
    ''', (question_id, is_correct, user_answer, practice_type))
    
    # 更新错题本
    if not is_correct:
        cursor.execute('''
            INSERT INTO wrong_questions (question_id, wrong_count, last_wrong_at)
            VALUES (?, 1, CURRENT_TIMESTAMP)
            ON CONFLICT(question_id) DO UPDATE SET
            wrong_count = wrong_count + 1,
            last_wrong_at = CURRENT_TIMESTAMP
        ''', (question_id,))
    else:
        cursor.execute('DELETE FROM wrong_questions WHERE question_id = ?', (question_id,))
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'is_correct': is_correct,
        'correct_answer': correct_answer,
        'explanation': explanation
    })

@app.route('/api/wrong_questions')
def get_wrong_questions():
    """获取错题本"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT q.*, w.wrong_count, w.last_wrong_at
        FROM questions q
        JOIN wrong_questions w ON q.id = w.question_id
        ORDER BY w.last_wrong_at DESC
    ''')
    questions = cursor.fetchall()
    conn.close()
    
    result = []
    for q in questions:
        result.append({
            'id': q['id'],
            'type': q['type'],
            'chapter': q['chapter'],
            'question': q['question'],
            'options': json.loads(q['options']),
            'answer': q['answer'],
            'explanation': q['explanation'],
            'wrong_count': q['wrong_count']
        })
    
    return jsonify(result)

@app.route('/api/favorites', methods=['GET', 'POST', 'DELETE'])
def favorites():
    """收藏功能"""
    conn = get_db()
    cursor = conn.cursor()
    
    if request.method == 'GET':
        cursor.execute('''
            SELECT q.* FROM questions q
            JOIN favorites f ON q.id = f.question_id
            ORDER BY f.created_at DESC
        ''')
        questions = cursor.fetchall()
        conn.close()
        
        result = []
        for q in questions:
            result.append({
                'id': q['id'],
                'type': q['type'],
                'chapter': q['chapter'],
                'question': q['question'],
                'options': json.loads(q['options']),
                'answer': q['answer'],
                'explanation': q['explanation']
            })
        return jsonify(result)
    
    elif request.method == 'POST':
        question_id = request.json.get('question_id')
        cursor.execute('''
            INSERT INTO favorites (question_id) VALUES (?)
            ON CONFLICT(question_id) DO NOTHING
        ''', (question_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    
    elif request.method == 'DELETE':
        question_id = request.json.get('question_id')
        cursor.execute('DELETE FROM favorites WHERE question_id = ?', (question_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})

@app.route('/api/search')
def search_questions():
    """搜索题目"""
    keyword = request.args.get('q', '')
    if not keyword:
        return jsonify([])
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM questions
        WHERE question LIKE ? OR explanation LIKE ?
        ORDER BY id LIMIT 50
    ''', (f'%{keyword}%', f'%{keyword}%'))
    questions = cursor.fetchall()
    conn.close()
    
    result = []
    for q in questions:
        result.append({
            'id': q['id'],
            'type': q['type'],
            'chapter': q['chapter'],
            'question': q['question'],
            'options': json.loads(q['options']),
            'answer': q['answer'],
            'explanation': q['explanation']
        })
    
    return jsonify(result)

@app.route('/practice')
def practice():
    """练习页面"""
    mode = request.args.get('mode', 'order')
    q_type = request.args.get('type', 'all')
    return render_template('practice.html', mode=mode, q_type=q_type)

@app.route('/exam')
def exam():
    """模拟考试页面"""
    return render_template('exam.html')

@app.route('/wrong')
def wrong():
    """错题本页面"""
    return render_template('wrong.html')

@app.route('/favorite')
def favorite():
    """收藏页面"""
    return render_template('favorite.html')

@app.route('/manifest.json')
def manifest():
    return send_from_directory(BASE_DIR, 'manifest.json')

@app.route('/sw.js')
def service_worker():
    return send_from_directory(BASE_DIR, 'sw.js')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
