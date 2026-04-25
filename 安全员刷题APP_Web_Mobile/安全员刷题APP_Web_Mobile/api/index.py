#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安全员刷题APP - Vercel Serverless版本
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sqlite3
import json
import os
import random
from datetime import datetime

# 获取当前文件所在目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
STATIC_DIR = os.path.join(BASE_DIR, 'static')
DB_DIR = os.path.join(BASE_DIR, 'database')
DB_PATH = os.path.join(DB_DIR, 'questions.db')

app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)
app.secret_key = 'anquanyuan_2024_web'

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
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM questions')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT type, COUNT(*) FROM questions GROUP BY type')
        type_counts = dict(cursor.fetchall())
        
        cursor.execute('SELECT COUNT(DISTINCT question_id) FROM user_progress')
        answered = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM user_progress WHERE is_correct=1')
        correct = cursor.fetchone()[0]
        cursor.execute('SELECT COUNT(*) FROM user_progress')
        total_answered = cursor.fetchone()[0]
        accuracy = round(correct / total_answered * 100, 1) if total_answered > 0 else 0
        
        cursor.execute('SELECT COUNT(*) FROM wrong_questions')
        wrong_count = cursor.fetchone()[0]
        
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
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/questions')
def get_questions():
    """获取题目列表"""
    try:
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
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submit_answer', methods=['POST'])
def submit_answer():
    """提交答案"""
    try:
        data = request.json
        question_id = data.get('question_id')
        user_answer = data.get('answer', '').upper()
        practice_type = data.get('practice_type', 'order')
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('SELECT answer, explanation FROM questions WHERE id = ?', (question_id,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return jsonify({'error': '题目不存在'}), 404
        
        correct_answer = result['answer'].upper()
        explanation = result['explanation']
        is_correct = user_answer == correct_answer
        
        cursor.execute('''
            INSERT INTO user_progress (question_id, is_correct, user_answer, practice_type)
            VALUES (?, ?, ?, ?)
        ''', (question_id, is_correct, user_answer, practice_type))
        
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
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/wrong_questions')
def get_wrong_questions():
    """获取错题本"""
    try:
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
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/favorites', methods=['GET', 'POST', 'DELETE'])
def favorites():
    """收藏功能"""
    try:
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
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/practice')
def practice():
    return render_template('practice.html')

@app.route('/exam')
def exam():
    return render_template('exam.html')

@app.route('/wrong')
def wrong():
    return render_template('wrong.html')

@app.route('/favorite')
def favorite():
    return render_template('favorite.html')

# Vercel入口
app = app
