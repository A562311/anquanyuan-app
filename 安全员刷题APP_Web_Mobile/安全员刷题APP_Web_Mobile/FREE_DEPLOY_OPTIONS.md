# 免费部署方案（无需信用卡）

Render现在需要信用卡验证，以下是其他完全免费的替代方案：

---

## 方案1：PythonAnywhere（推荐 ⭐⭐⭐⭐⭐）

**优点**：完全免费，无需信用卡，支持SQLite，永久在线

### 部署步骤

1. **注册账号**
   - 访问 https://www.pythonanywhere.com
   - 点击 "Start running Python online in less than a minute"
   - 填写用户名、邮箱、密码（无需信用卡）

2. **上传代码**
   - 点击 **Files** 标签
   - 创建文件夹：`anquanyuan-app`
   - 进入文件夹，点击 "Upload a file"
   - 上传所有文件（可以打包成zip上传后解压）

3. **创建虚拟环境**
   ```bash
   # 在PythonAnywhere的Bash中运行
   cd ~/anquanyuan-app
   python3.10 -m venv venv
   source venv/bin/activate
   pip install flask
   ```

4. **配置Web应用**
   - 点击 **Web** 标签
   - 点击 "Add a new web app"
   - 选择 "Manual configuration"
   - 选择 Python 3.10

5. **配置WSGI文件**
   - 点击 "WSGI configuration file" 链接
   - 替换为以下内容：
   ```python
   import sys
   path = '/home/你的用户名/anquanyuan-app'
   if path not in sys.path:
       sys.path.insert(0, path)
   
   from app import app as application
   ```

6. **设置虚拟环境**
   - 在Web配置页面找到 "Virtualenv"
   - 填写：`/home/你的用户名/anquanyuan-app/venv`

7. **设置静态文件**
   - 找到 "Static files"
   - URL: `/static/`
   - Directory: `/home/你的用户名/anquanyuan-app/static`

8. **重启应用**
   - 点击 "Reload" 按钮

9. **访问网站**
   - `https://你的用户名.pythonanywhere.com`

---

## 方案2：Replit（推荐 ⭐⭐⭐⭐）

**优点**：在线IDE，一键运行，无需信用卡，有免费套餐

### 部署步骤

1. **注册账号**
   - 访问 https://replit.com
   - 用GitHub/Google/邮箱注册（无需信用卡）

2. **创建项目**
   - 点击 "Create"
   - 选择 "Import from GitHub"
   - 导入你的仓库

3. **或者手动创建**
   - 点击 "Create"
   - 选择 Python
   - 上传所有文件

4. **安装依赖**
   - 在Shell中运行：`pip install flask`

5. **运行项目**
   - 点击 "Run" 按钮
   - 会自动分配域名

6. **保持运行**
   - 免费版需要每5天手动重启一次
   - 或使用UptimeRobot定时ping保持活跃

---

## 方案3：Glitch（推荐 ⭐⭐⭐）

**优点**：完全免费，无需信用卡，在线编辑

### 部署步骤

1. **注册账号**
   - 访问 https://glitch.com
   - 用GitHub注册

2. **创建项目**
   - 点击 "New Project"
   - 选择 "hello-flask"

3. **上传代码**
   - 删除默认文件
   - 上传你的文件

4. **安装依赖**
   - 打开终端：`pip install flask`

5. **自动部署**
   - 修改代码自动重新部署

---

## 方案4：Railway（有免费额度）

**注意**：需要信用卡验证，但有$5免费额度

如果不介意验证，Railway也是不错的选择。

---

## 方案5：Fly.io（有免费额度）

**注意**：需要信用卡验证

---

## 推荐方案对比

| 平台 | 需信用卡 | 持久存储 | 免费时长 | 推荐度 |
|------|----------|----------|----------|--------|
| **PythonAnywhere** | ❌ 不需要 | ✅ 支持 | 每天3小时CPU | ⭐⭐⭐⭐⭐ |
| **Replit** | ❌ 不需要 | ✅ 支持 | 持续运行 | ⭐⭐⭐⭐ |
| **Glitch** | ❌ 不需要 | ✅ 支持 | 持续运行 | ⭐⭐⭐ |
| **Render** | ✅ 需要 | ✅ 支持 | 750小时/月 | - |
| **Railway** | ✅ 需要 | ✅ 支持 | $5额度 | - |

---

## 最推荐：PythonAnywhere

**为什么推荐PythonAnywhere？**
- ✅ 完全免费，无需信用卡
- ✅ 支持SQLite持久化存储
- ✅ 永久在线（每天3小时CPU时间足够）
- ✅ 纯Python环境，适合Flask
- ✅ 稳定可靠，老牌服务

---

## PythonAnywhere部署视频步骤

```
1. 打开 https://www.pythonanywhere.com
2. 注册账号（邮箱验证）
3. Files → Upload a file
4. 上传代码压缩包
5. Bash → unzip 压缩包
6. Web → Add a new web app
7. Manual configuration → Python 3.10
8. 配置WSGI文件
9. 设置虚拟环境路径
10. Reload
11. 访问网站！
```

---

## 需要帮助？

查看详细指南：
- `DEPLOY_GUIDE.md` - 详细部署指南
- `deploy_pythonanywhere.py` - PythonAnywhere配置

**建议：使用PythonAnywhere，完全免费，无需信用卡！**
