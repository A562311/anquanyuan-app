# 安全员刷题APP - 一键部署到永久网站

## 最简单的部署方式（推荐）

### 方案：部署到 Render（完全免费，永久在线）

**Render** 是一个免费的云托管平台，支持Python Flask应用，永久在线。

---

## 部署步骤（5分钟搞定）

### 第1步：准备代码

我已经为你准备好了可以直接部署的代码，在文件夹 `安全员刷题APP_Web_Mobile` 中。

### 第2步：上传到GitHub

1. 访问 https://github.com/new 创建新仓库
2. 仓库名：`anquanyuan-app`
3. 点击 "Create repository"
4. 上传代码：
   - 点击 "uploading an existing file"
   - 拖拽 `安全员刷题APP_Web_Mobile` 文件夹中的所有文件
   - 点击 "Commit changes"

### 第3步：部署到Render

1. 访问 https://render.com
2. 点击 "Get Started for Free"
3. 用GitHub账号登录
4. 点击 "New Web Service"
5. 选择你的 `anquanyuan-app` 仓库
6. 填写配置：
   - **Name**: anquanyuan-app
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn api.index:app`
7. 点击 "Create Web Service"

### 第4步：获取链接

等待2-3分钟部署完成，你会得到一个链接：
```
https://anquanyuan-app.onrender.com
```

### 第5步：发送给手机

把这个链接发送到微信/QQ，手机打开就能使用！

---

## 备选方案：Vercel（更快）

如果Render部署慢，可以用Vercel：

### 部署步骤

1. 访问 https://vercel.com
2. 用GitHub登录
3. 点击 "Add New Project"
4. 导入你的 `anquanyuan-app` 仓库
5. 点击 "Deploy"
6. 等待1分钟，获取链接如 `https://anquanyuan-app.vercel.app`

---

## 数据说明

- 题库数据：1900道题目（已包含在代码中）
- 用户数据：答题记录、错题本、收藏夹
- 注意：免费版数据可能定期重置，建议定期导出备份

---

## 自定义域名（可选）

### 购买域名
- 阿里云/腾讯云：首年1元

### 绑定到Render
1. Render控制台 → Settings → Custom Domains
2. 添加你的域名
3. 按提示配置DNS解析

---

## 快速检查清单

- [ ] 代码已上传到GitHub
- [ ] Render账号已注册
- [ ] Web Service已创建
- [ ] 部署成功，获取链接
- [ ] 手机可以正常访问

---

## 需要帮助？

如果遇到问题：
1. 检查GitHub仓库是否公开
2. 检查requirements.txt是否存在
3. 查看Render部署日志
4. 联系我获取帮助

---

**部署完成后，你将拥有一个永久在线的刷题网站，发送链接到手机就能使用！**
