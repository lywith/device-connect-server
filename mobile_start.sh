#!/bin/bash

# Device Connect Server - Android Mobile Edition
# Auto-start script for Termux

echo "========================================"
echo "Device Connect Server"
echo "Mobile Edition"
echo "========================================"
echo ""

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 获取系统信息
echo -e "${BLUE}System Information:${NC}"
echo "OS: $(uname -a)"
echo "Python: $(python --version 2>&1)"
echo ""

# 获取 IP 地址
echo -e "${BLUE}Network Information:${NC}"
IP=$(ifconfig wlan0 2>/dev/null | grep "inet " | awk '{print $2}')
if [ -z "$IP" ]; then
    IP=$(ip addr show wlan0 2>/dev/null | grep "inet " | awk '{print $2}' | cut -d/ -f1)
fi

if [ -z "$IP" ]; then
    echo -e "${YELLOW}Warning: Could not detect IP address${NC}"
    echo "Please check your network connection"
    echo ""
fi

echo -e "IP Address: ${GREEN}$IP${NC}"
echo "Port: ${GREEN}8080${NC}"
echo ""

# 检查依赖
echo -e "${BLUE}Checking dependencies...${NC}"

check_module() {
    python -c "import $1" 2>/dev/null
    if [ $? -ne 0 ]; then
        return 1
    fi
    return 0
}

MISSING_DEPS=()

for dep in flask flask_socketio flask_cors socketio werkzeug PIL; do
    if ! check_module "$dep"; then
        MISSING_DEPS+=("$dep")
    fi
done

if [ ${#MISSING_DEPS[@]} -gt 0 ]; then
    echo -e "${YELLOW}Installing missing dependencies...${NC}"
    pip install flask flask-socketio flask-cors python-socketio werkzeug pillow
    echo ""
fi

echo -e "${GREEN}✓ All dependencies installed${NC}"
echo ""

# 检查项目文件
echo -e "${BLUE}Checking project files...${NC}"

if [ ! -f "server.py" ]; then
    echo -e "${YELLOW}Error: server.py not found${NC}"
    echo "Please copy project files to this directory"
    exit 1
fi

if [ ! -d "templates" ]; then
    echo -e "${YELLOW}Warning: templates directory not found${NC}"
fi

if [ ! -d "uploads" ]; then
    echo "Creating uploads directory..."
    mkdir -p uploads
fi

if [ ! -d "data" ]; then
    echo "Creating data directory..."
    mkdir -p data
fi

echo -e "${GREEN}✓ Project files ready${NC}"
echo ""

# 获取唤醒锁（保持 CPU 运行）
echo -e "${BLUE}Acquiring wake lock...${NC}"
if command -v termux-wake-lock &> /dev/null; then
    termux-wake-lock
    echo -e "${GREEN}✓ Wake lock acquired${NC}"
else
    echo -e "${YELLOW}Note: termux-wake-lock not available${NC}"
    echo "Install Termux API for better background support"
fi
echo ""

# 显示访问信息
echo "========================================"
echo -e "${GREEN}Server Starting...${NC}"
echo "========================================"
echo ""
echo -e "Access URL: ${GREEN}http://$IP:8080${NC}"
echo ""
echo -e "${YELLOW}Instructions:${NC}"
echo "1. Connect other devices to the same WiFi"
echo "2. Open browser and visit the URL above"
echo "3. Add to home screen for app-like experience"
echo ""
echo -e "${YELLOW}To stop: Press Ctrl+C${NC}"
echo "========================================"
echo ""

# 启动服务器
cd "$(dirname "$0")"
python server.py
