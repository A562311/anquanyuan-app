# Vercel 正确部署指南

## 重要说明

Vercel的Python支持有一些限制，特别是文件系统只读。对于需要SQLite数据库的应用，建议使用 **Render** 而不是Vercel。

## 如果一定要用Vercel

### 方案1：使用Serverless Functions

已创建 `api/index.py` 作为Vercel Serverless Functions入口。

部署步骤：

1. **确保文件结构**
```
├── api/
│   └── index.py          # API入口
├── templates/            # HTML模板
├── static/               # 静态文件
├── vercel.json           # 配置
└── requirements.txt      # 依赖
```

2. **vercel.json 配置**
```json
{
  "version": 2,
  "routes": [
    { "src": "/static/(.*)", "dest": "/static/$1" },
    { "src": "/(.*)", "dest": "/api/index.py" }
  ]
}
```

3. **部署**
```bash
vercel
```

### 方案2：使用Vercel + 云数据库

由于Vercel文件系统只读，SQLite无法持久化。需要使用云数据库：

**推荐：MongoDB Atlas（免费）**

1. 注册 https://www.mongodb.com/cloud/atlas
2. 创建免费集群
3. 获取连接字符串
4. 修改代码使用MongoDB

### 方案3：使用Render（推荐）

Render对Flask + SQLite支持更好：

```bash
# 1. 推送代码到GitHub

# 2. 访问 https://render.com
# 3. New + → Web Service
# 4. 选择仓库
# 5. 配置：
#    - Environment: Python 3
#    - Build: pip install -r requirements.txt
#    - Start: gunicorn index:app
```

## 已修复的文件

已更新以下文件以支持Vercel部署：
- `index.py` - 主入口
- `api/index.py` - Serverless入口
- `vercel.json` - 路由配置
- `requirements.txt` - 依赖

## 建议

对于SQLite应用，**强烈推荐使用Render而不是Vercel**。

Render优势：
- 文件系统可写，支持SQLite
- 免费版足够个人使用
- 部署简单，不容易404
- 支持持久化存储

## 快速切换到Render

1. 访问 https://render.com
2. 用GitHub登录
3. 点击 "New +" → "Web Service"
4. 选择你的仓库
5. 填写：
   - Name: anquanyuan-app
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn index:app`
6. 点击 Create Web Service
7. 等待2-3分钟
8. 获取链接: `https://anquanyuan-app.onrender.com`

这样就不会有404问题了！
