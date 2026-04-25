# 安全员刷题APP - 部署指南

将本地应用变成永久网站，发送链接即可在手机使用。

## 方案对比

| 方案 | 难度 | 费用 | 稳定性 | 推荐度 |
|------|------|------|--------|--------|
| Vercel | ⭐⭐ | 免费 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| PythonAnywhere | ⭐⭐ | 免费 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| ngrok | ⭐ | 免费/付费 | ⭐⭐ | ⭐⭐⭐ |
| 云服务器 | ⭐⭐⭐ | 付费 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

## 方案一：Vercel 部署（推荐 ⭐）

**优点**：全球CDN加速、自动HTTPS、国内访问快、免费额度充足

### 步骤

1. **安装Node.js**
   - 下载：https://nodejs.org
   - 安装LTS版本

2. **安装Vercel CLI**
   ```bash
   npm install -g vercel
   ```

3. **登录Vercel**
   ```bash
   vercel login
   ```

4. **进入项目目录部署**
   ```bash
   cd 安全员刷题APP_Web_Mobile
   python deploy_vercel.py  # 生成配置文件
   vercel
   ```

5. **按提示操作**
   - Set up and deploy? `Y`
   - Link to existing project? `N`
   - Project name: `anquanyuan-app`

6. **获取永久链接**
   ```
   🔗  https://anquanyuan-app.vercel.app
   ```

7. **分享给手机**
   - 直接发送链接到微信/QQ
   - 手机浏览器打开即可使用

### 后续更新
```bash
vercel --prod
```

---

## 方案二：PythonAnywhere 部署

**优点**：纯Python环境、免费永久、适合Flask应用

### 步骤

1. **注册账号**
   - 访问：https://www.pythonanywhere.com
   - 点击注册，选择免费套餐

2. **上传代码**
   - 方式1：Files → Upload a file（上传ZIP解压）
   - 方式2：Bash中运行 `git clone`

3. **创建虚拟环境**
   ```bash
   cd ~/anquanyuan-app
   python3.10 -m venv venv
   source venv/bin/activate
   pip install flask
   ```

4. **配置Web应用**
   - Web → Add a new web app
   - 选择 Manual configuration
   - Python 3.10

5. **编辑WSGI文件**
   ```python
   import sys
   path = '/home/你的用户名/anquanyuan-app'
   if path not in sys.path:
       sys.path.insert(0, path)
   from app import app as application
   ```

6. **设置静态文件**
   - URL: `/static/`
   - Directory: `/home/你的用户名/anquanyuan-app/static`

7. **重启应用**
   - 点击 Reload

8. **访问网站**
   - `https://你的用户名.pythonanywhere.com`

---

## 方案三：ngrok 临时分享

**优点**：无需部署、即开即用、适合临时测试

### 步骤

1. **注册ngrok**
   - https://ngrok.com

2. **下载安装**
   - https://ngrok.com/download

3. **配置token**
   ```bash
   ngrok config add-authtoken 你的token
   ```

4. **启动本地服务**
   ```bash
   python run.py
   ```

5. **开启公网隧道（新终端）**
   ```bash
   ngrok http 5000
   ```

6. **获取链接**
   ```
   Forwarding  https://xxxx.ngrok-free.app -> http://localhost:5000
   ```

7. **分享给手机**
   - 发送 `https://xxxx.ngrok-free.app` 到手机
   - 手机直接打开使用

⚠️ **注意**：免费版每次重启链接会变，适合临时使用

---

## 方案四：购买云服务器（最稳定）

**推荐**：阿里云、腾讯云、华为云轻量应用服务器

### 推荐配置
- 1核2G内存
- 1M带宽
- 年费约99元（新用户）

### 部署步骤

1. **购买服务器**
   - 选择Ubuntu 22.04系统
   - 开放5000端口

2. **上传代码**
   ```bash
   scp -r 安全员刷题APP_Web_Mobile root@服务器IP:/opt/
   ```

3. **安装依赖**
   ```bash
   ssh root@服务器IP
   cd /opt/安全员刷题APP_Web_Mobile
   apt install python3-pip -y
   pip3 install flask
   ```

4. **启动服务**
   ```bash
   python3 run.py
   ```

5. **使用systemd守护**
   ```bash
   # 创建服务文件
   cat > /etc/systemd/system/anquanyuan.service << 'EOF'
   [Unit]
   Description=Anquanyuan App
   After=network.target
   
   [Service]
   Type=simple
   WorkingDirectory=/opt/安全员刷题APP_Web_Mobile
   ExecStart=/usr/bin/python3 run.py
   Restart=always
   
   [Install]
   WantedBy=multi-user.target
   EOF
   
   systemctl enable anquanyuan
   systemctl start anquanyuan
   ```

6. **访问网站**
   - `http://服务器IP:5000`

---

## 域名绑定（可选）

### 购买域名
- 阿里云/腾讯云：首年1-10元

### 解析到Vercel
1. 添加CNAME记录
   - 主机记录：www
   - 记录值：cname.vercel-dns.com

2. Vercel添加域名
   - Project Settings → Domains
   - 添加你的域名

### 解析到云服务器
1. 添加A记录
   - 主机记录：@ 或 www
   - 记录值：服务器IP

---

## 快速开始建议

### 立即使用（5分钟）
```bash
# 1. 启动本地服务
python run.py

# 2. 使用ngrok分享
ngrok http 5000

# 3. 复制链接到手机
```

### 永久网站（30分钟）
```bash
# 部署到Vercel
python deploy_vercel.py
vercel
```

---

## 常见问题

**Q: 免费方案有什么限制？**
- Vercel：每月100GB流量，足够个人使用
- PythonAnywhere：每天3小时CPU时间
- ngrok：链接会变化，有并发限制

**Q: 数据会丢失吗？**
- 需要定期备份database/questions.db
- 或使用云数据库（如MongoDB Atlas免费版）

**Q: 如何更新题库？**
- 本地更新后重新部署
- 或使用在线数据库

---

**推荐方案**：Vercel免费部署，稳定快速，一次部署永久使用！
