# Vercel 404 错误修复指南

## 问题原因

Vercel部署后出现404错误，通常是因为：
1. 入口文件配置不正确
2. 路由配置错误
3. 缺少必要的构建配置

## 修复步骤

### 步骤1：确认文件结构

确保项目根目录有以下文件：
```
安全员刷题APP_Web_Mobile/
├── index.py              # 主入口文件（已修复）
├── vercel.json           # Vercel配置（已修复）
├── requirements.txt      # Python依赖
├── templates/            # HTML模板
├── static/               # 静态文件
└── database/             # 数据库
    └── questions.db
```

### 步骤2：重新部署

1. **删除旧的Vercel项目**
   - 登录 https://vercel.com/dashboard
   - 找到旧项目，点击删除

2. **重新部署**
   ```bash
   # 确保在正确目录
   cd 安全员刷题APP_Web_Mobile
   
   # 使用Vercel CLI重新部署
   vercel --prod
   ```

### 步骤3：检查配置

已修复的配置文件：

**vercel.json**
```json
{
  "version": 2,
  "builds": [
    {
      "src": "index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/static/(.*)",
      "dest": "/static/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/index.py"
    }
  ]
}
```

**requirements.txt**
```
flask==3.0.0
```

### 步骤4：Vercel Dashboard设置

1. 打开项目设置
2. 检查以下配置：
   - **Framework Preset**: Other
   - **Build Command**: （留空，使用vercel.json配置）
   - **Output Directory**: （留空）
   - **Install Command**: `pip install -r requirements.txt`

### 步骤5：环境变量

在Vercel Dashboard → Settings → Environment Variables 中添加：
```
PYTHONPATH=.
FLASK_ENV=production
```

## 备选方案：使用Vercel的Flask模板

如果上述方法不行，可以使用Vercel官方Flask模板：

1. 访问 https://github.com/vercel/python-flask
2.  Fork这个仓库
3.  将你的代码复制进去
4.  部署到Vercel

## 更简单的方法：使用Render

如果Vercel一直有问题，建议使用Render：

1. 访问 https://render.com
2. 用GitHub登录
3. New + → Web Service
4. 选择你的仓库
5. 配置：
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn index:app`

Render对Flask支持更好，不容易出现404错误。

## 验证修复

部署完成后，访问以下链接测试：
- 首页: `https://你的域名/`
- API: `https://你的域名/api/stats`

如果都正常返回数据，说明修复成功！

## 常见问题

**Q: 还是404怎么办？**
A: 尝试使用Render部署，对Flask支持更好

**Q: 静态文件404？**
A: 检查static文件夹是否在根目录，vercel.json中静态文件路由配置是否正确

**Q: 数据库找不到？**
A: Vercel是serverless，文件系统只读，需要使用云数据库
