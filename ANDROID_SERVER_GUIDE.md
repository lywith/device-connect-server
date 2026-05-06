# 在 Android 手机上运行 Flask 服务器指南

##  目标

将 Android 手机作为服务端，运行 Flask 服务器，其他设备可以连接到手机进行文件传输和聊天。

---

## 🎯 方案选择

### 方案一：Termux（推荐）

**优点**:
- ✅ 完整的 Linux 环境
- ✅ 支持 Python 3
- ✅ 可以安装 pip 包
- ✅ 功能完整
- ✅ 免费开源

**缺点**:
- ⚠️ 需要学习基本命令行
- ⚠️ 后台运行需要额外配置

### 方案二：Pydroid 3

**优点**:
- ✅ 图形界面
- ✅ 简单易用
- ✅ 内置 Python

**缺点**:
- ⚠️ 部分高级功能受限
- ️ 后台运行限制

---

##  方案一：使用 Termux（推荐）

###  安装 Termux

1. **下载 Termux**
   - 从 F-Droid 下载（推荐）: https://f-droid.org/packages/com.termux/
   - 或从 GitHub 下载: https://github.com/termux/termux-app/releases

2. **安装 Termux**
   - 打开 APK 文件
   - 允许安装未知来源
   - 完成安装

###  配置 Termux 环境

#### 步骤 1: 更新包管理器
```bash
pkg update && pkg upgrade
```

#### 步骤 2: 安装 Python
```bash
pkg install python
```

#### 步骤 3: 安装必要工具
```bash
pkg install git
pkg install wget
```

#### 步骤 4: 验证安装
```bash
python --version
pip --version
```

###  下载项目到手机

#### 方法一：使用 Git（推荐）

```bash
# 创建项目目录
mkdir ~/device-connect
cd ~/device-connect

# 克隆项目（如果有 Git 仓库）
git clone <你的仓库地址> .
```

#### 方法二：手动传输

1. **在电脑上打包项目**
   ```bash
   # 在电脑项目目录
   zip -r device-connect.zip . -x "*.git*" -x "__pycache__*" -x "*.pyc*"
   ```

2. **传输到手机**
   - 方法 A: 使用 USB 传输
   - 方法 B: 使用蓝牙
   - 方法 C: 使用微信/QQ 文件传输
   - 方法 D: 使用 Termux 的 `scp` 命令

3. **在 Termux 中解压**
   ```bash
   cd ~
   mkdir device-connect
   cd device-connect
   unzip /sdcard/Download/device-connect.zip
   ```

###  安装项目依赖

```bash
cd ~/device-connect
pip install flask flask-socketio flask-cors python-socketio werkzeug pillow
```

###  修改服务器配置

需要修改 [server.py](file://d:\项目\device-connect-server\server.py) 使其适配手机环境：

```python
# 修改端口为 8080（手机常用端口）
# 修改绑定地址为 0.0.0.0（允许外部访问）
socketio.run(app, host='0.0.0.0', port=8080, debug=False)
```

###  启动服务器

```bash
cd ~/device-connect
python server.py
```

###  获取手机 IP 地址

在 Termux 中运行：
```bash
ifconfig
```

或使用：
```bash
ip addr show
```

找到 `wlan0` 的 IP 地址，例如：`192.168.1.100`

###  其他设备访问

在其他设备的浏览器中访问：
```
http://192.168.1.100:8080
```

###  后台运行

#### 方法一：使用 nohup
```bash
nohup python server.py > server.log 2>&1 &
```

查看日志：
```bash
tail -f server.log
```

停止服务：
```bash
pkill -f server.py
```

#### 方法二：使用 tmux（推荐）

安装 tmux：
```bash
pkg install tmux
```

启动 tmux 会话：
```bash
tmux new -s server
```

在 tmux 中启动服务：
```bash
cd ~/device-connect
python server.py
```

分离 tmux（后台运行）：
```
按 Ctrl+B，然后按 D
```

重新连接 tmux：
```bash
tmux attach -t server
```

###  保持手机唤醒

Android 系统会在屏幕关闭后限制后台进程，需要：

1. **Termux 设置**
   - 打开 Termux
   - 运行：`termux-wake-lock`
   - 这会保持 CPU 唤醒

2. **电池优化设置**
   - 设置 → 应用 → Termux
   - 电池 → 无限制
   - 允许后台运行

3. **锁屏时保持运行**
   - 设置 → 显示 → 休眠
   - 设置为"永不"或最长时间

---

##  方案二：使用 Pydroid 3

###  安装 Pydroid 3

1. 从 Google Play 下载：
   - 搜索 "Pydroid 3"
   - 安装应用

2. 安装 Pydroid Repository Plugin：
   - 同样从 Google Play 安装
   - 这是必需的插件

###  配置 Pydroid 3

1. **打开 Pydroid 3**

2. **安装依赖包**
   - 点击菜单（三条横线）
   - 选择 "Pip"
   - 依次安装：
     ```
     flask
     flask-socketio
     flask-cors
     python-socketio
     werkzeug
     pillow
     ```

###  传输项目到手机

1. **在电脑上打包**
   ```bash
   zip -r device-connect.zip . -x "*.git*"
   ```

2. **传输到手机**
   - 使用 USB、蓝牙或云盘

3. **在 Pydroid 3 中解压**
   - 点击菜单 → Terminal
   - 使用命令解压：
     ```bash
     cd /storage/emulated/0/Download
     unzip device-connect.zip -d ~/device-connect
     ```

###  修改配置

编辑 `server.py`，修改最后一行为：
```python
socketio.run(app, host='0.0.0.0', port=8080, debug=False)
```

###  启动服务器

1. 在 Pydroid 3 中打开 `server.py`
2. 点击黄色播放按钮
3. 服务器启动

###  获取手机 IP

在 Pydroid 3 Terminal 中运行：
```bash
ifconfig | grep "inet " | grep -v 127.0.0.1
```

或使用：
```bash
ip addr show wlan0 | grep "inet "
```

###  注意事项

⚠️ **Pydroid 3 限制**:
- 屏幕关闭后可能被系统杀死
- 需要保持应用在前台
- 不适合长时间运行

---

## 📱 完整的 Termux 启动脚本

创建 `start_server.sh`：

```bash
#!/bin/bash

echo "========================================"
echo "Device Connect Server - Mobile Edition"
echo "========================================"
echo ""

# 获取 CPU 架构
echo "System Info:"
uname -a
echo ""

# 获取 IP 地址
echo "Network Info:"
IP=$(ifconfig wlan0 | grep "inet " | awk '{print $2}')
echo "IP Address: $IP"
echo "Port: 8080"
echo ""

# 检查依赖
echo "Checking dependencies..."
python -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install flask flask-socketio flask-cors python-socketio werkzeug pillow
fi

echo "Dependencies OK"
echo ""

# 启动服务器
echo "Starting server..."
echo "Access URL: http://$IP:8080"
echo ""
echo "Press Ctrl+C to stop"
echo "========================================"
echo ""

cd ~/device-connect
python server.py
```

使用方法：
```bash
chmod +x ~/device-connect/start_server.sh
~/device-connect/start_server.sh
```

---

##  创建 Termux 快捷方式

### 创建桌面快捷方式

```bash
# 创建启动脚本
cat > ~/bin/start-device-connect << 'EOF'
#!/bin/bash
cd ~/device-connect
python server.py
EOF

chmod +x ~/bin/start-device-connect
```

### 使用 Termux:Widget 插件

1. 安装 Termux:Widget（从 F-Droid）
2. 创建快捷方式脚本：
   ```bash
   mkdir -p ~/.shortcuts
   cat > ~/.shortcuts/start-server.sh << 'EOF'
   #!/bin/bash
   cd ~/device-connect
   python server.py
   EOF
   chmod +x ~/.shortcuts/start-server.sh
   ```
3. 桌面会出现快捷方式

---

## 🌐 网络配置

### 确保同一局域网

- 手机和其他设备连接同一个 WiFi
- 或手机开启热点，其他设备连接

### 防火墙设置

Termux 默认不需要配置防火墙，但如果无法访问：

```bash
# 检查端口是否被占用
netstat -tlnp | grep 8080

# 查看网络连接
ss -tlnp
```

### 路由器设置

如果路由器有隔离设置：
- 关闭 AP 隔离
- 允许设备间通信

---

## 📊 性能优化

### 减少资源占用

```python
# 在 server.py 中添加
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 限制上传 500MB
```

### 清理缓存

定期清理上传的文件：
```bash
cd ~/device-connect/uploads
rm -f *
```

### 监控资源

```bash
# 查看 CPU 使用
top

# 查看内存使用
free -h

# 查看网络流量
nethogs
```

---

## 🔧 常见问题

### Q1: Termux 无法安装 Python

**解决**:
```bash
pkg update
pkg upgrade
pkg install python
```

---

### Q2: pip 安装很慢

**解决**:
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple flask
```

---

### Q3: 无法访问服务器

**检查清单**:
1. ✅ 服务器是否正在运行
2. ✅ IP 地址是否正确
3. ✅ 端口是否正确（8080）
4. ✅ 是否在同一局域网
5. ✅ 防火墙是否放行
6. ✅ 路由器是否隔离设备

---

### Q4: 屏幕关闭后服务停止

**解决**:
```bash
# 获取唤醒锁
termux-wake-lock

# 设置电池优化
# 设置 → 应用 → Termux → 电池 → 无限制
```

---

### Q5: 上传文件失败

**解决**:
1. 检查手机存储空间
2. 检查 uploads 目录权限
3. 查看服务器日志

---

## 📦 自动化部署脚本

创建 `setup.sh`：

```bash
#!/bin/bash

echo "Setting up Device Connect Server on Android..."

# 更新系统
pkg update && pkg upgrade -y

# 安装依赖
pkg install python git -y

# 创建项目目录
mkdir -p ~/device-connect
cd ~/device-connect

# 安装 Python 包
pip install flask flask-socketio flask-cors python-socketio werkzeug pillow

echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Copy your project files to ~/device-connect"
echo "2. Edit server.py: change port to 8080"
echo "3. Run: python server.py"
echo "4. Access from other devices: http://<phone-ip>:8080"
```

使用方法：
```bash
chmod +x setup.sh
./setup.sh
```

---

##  目录结构

```
~/device-connect/
├── server.py              ← 主程序
├── templates/
│   └── index.html         ← Web 界面
├── uploads/               ← 上传文件存储
├── data/                  ← 数据文件
│   ├── chat_history.json
│   └── file_records.json
├── requirements.txt       ← 依赖列表
├── start_server.sh        ← 启动脚本
└── setup.sh               ← 安装脚本
```

---

##  使用流程

### 首次设置

1. **安装 Termux**
2. **运行 setup.sh**
3. **传输项目文件**
4. **修改 server.py 端口**
5. **启动服务器**
6. **获取手机 IP**
7. **其他设备访问**

### 日常使用

1. 打开 Termux
2. 运行：`~/device-connect/start_server.sh`
3. 查看显示的 IP 地址
4. 告诉其他设备访问

---

##  总结

### ✅ 已完成的工作

1. ✅ 提供完整的 Termux 方案
2. ✅ 提供 Pydroid 3 方案
3. ✅ 创建自动化脚本
4. ✅ 详细使用文档

###  推荐方案

**强烈推荐使用 Termux**：
- ✅ 功能完整
- ✅ 支持后台运行
- ✅ 性能稳定
- ✅ 免费开源

###  下一步

1. 在手机上安装 Termux
2. 按照指南配置环境
3. 传输项目文件
4. 启动服务器
5. 其他设备连接使用

---

**现在手机就是你的文件服务器了！** 🎊
