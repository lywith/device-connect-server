# 手机作为服务端 - 快速参考

##  一、安装 Termux

**下载**: https://f-droid.org/packages/com.termux/

---

##  二、快速安装（5 分钟）

```bash
# 1. 打开 Termux
# 2. 复制粘贴以下命令：

cd ~
wget https://raw.githubusercontent.com/your-repo/device-connect-server/main/setup.sh
chmod +x setup.sh
./setup.sh
```

---

##  三、传输项目文件

### 方法 1: Git 克隆
```bash
cd ~/device-connect-server
git clone <你的仓库> .
```

### 方法 2: 手动传输
```bash
# 在 Termux 中
cd ~
mkdir device-connect-server
# 使用手机文件管理器将文件复制到:
# /data/data/com.termux/files/home/device-connect-server/
```

### 方法 3: 使用 scp
```bash
# 在电脑上
scp -r device-connect-server user@phone-ip:~/
```

---

##  四、启动服务器

```bash
cd ~/device-connect-server
./mobile_start.sh
```

---

##  五、获取手机 IP

```bash
ifconfig wlan0 | grep "inet "
```

示例输出：`inet 192.168.1.100`

---

##  六、其他设备访问

```
http://192.168.1.100:8080
```

---

##  七、后台运行

```bash
# 获取唤醒锁
termux-wake-lock

# 使用 tmux
pkg install tmux
tmux new -s server
./mobile_start.sh
# 按 Ctrl+B 然后 D 分离
```

---

## 🐛 常见问题

| 问题 | 解决 |
|------|------|
| 无法访问 | 检查 IP、端口、同一 WiFi |
| 服务停止 | 运行 `termux-wake-lock` |
| pip 慢 | 使用清华镜像源 |
| 权限错误 | `chmod +x *.sh` |

---

##  电池设置

**设置 → 应用 → Termux → 电池 → 无限制**

---

##  命令速查

```bash
# 启动服务
./mobile_start.sh

# 查看 IP
ifconfig wlan0

# 停止服务
pkill -f server.py

# 查看日志
tail -f server.log

# 后台运行
nohup python server.py &
```

---

**完整文档**: ANDROID_SERVER_GUIDE.md
