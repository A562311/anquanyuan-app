# 立即部署为永久网站

## 最简单的方案：Render（推荐）

Render提供免费、永久的Python网站托管，支持一键部署。

---

## 部署步骤

### 1. 创建GitHub仓库（2分钟）

1. 打开 https://github.com/new
2. 仓库名称：`anquanyuan-app`
3. 选择 "Public"
4. 点击 "Create repository"
5. 点击 "uploading an existing file"
6. 上传 `安全员刷题APP_Web_Mobile` 文件夹中的所有文件
7. 点击 "Commit changes"

### 2. 一键部署到Render（3分钟）

**方法一：使用Blueprint自动部署（推荐）**

1. 访问 https://dashboard.render.com/blueprints
2. 点击 "New Blueprint Instance"
3. 连接你的GitHub账号
4. 选择 `anquanyuan-app` 仓库
5. 点击 "Approve"
6. 等待2-3分钟部署完成

**方法二：手动创建**

1. 访问 https://render.com
2. 用GitHub登录
3. 点击 "New +" → "Web Service"
4. 选择 `anquanyuan-app` 仓库
5. 填写：
   - Name: `anquanyuan-app`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn api.index:app`
6. 点击 "Create Web Service"
7. 等待部署完成

### 3. 获取网站链接

部署完成后，你会看到类似：
```
https://anquanyuan-app.onrender.com
```

### 4. 发送给手机使用

复制链接，发送到微信/QQ，手机点击即可使用！

---

## 备选：Vercel部署（更快）

1. 访问 https://vercel.com/new
2. 导入GitHub仓库
3. 点击 "Deploy"
4. 1分钟后获取链接

---

## 数据说明

- 题库：1900道题目（已内置）
- 功能：顺序练习、随机练习、模拟考试、错题本、收藏夹
- 注意：免费版数据存储在临时目录，建议定期备份

---

## 完成！

现在你可以：
- 发送链接给任何人在手机上使用
- 收藏链接随时打开刷题
- 添加到手机主屏幕像APP一样使用

**链接示例**：`https://anquanyuan-app.onrender.com`
