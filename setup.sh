#!/bin/bash

# Device Connect Server - Android Setup Script
# Install and configure on Termux

echo "========================================"
echo "Device Connect Server"
echo "Android Setup Script"
echo "========================================"
echo ""

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# 检查是否在 Termux 中运行
if [ -z "$PREFIX" ]; then
    echo -e "${RED}Error: This script should be run in Termux${NC}"
    echo "Please install Termux from F-Droid"
    exit 1
fi

echo -e "${BLUE}Step 1: Updating system...${NC}"
pkg update && pkg upgrade -y
if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Failed to update system${NC}"
    exit 1
fi
echo -e "${GREEN}✓ System updated${NC}"
echo ""

echo -e "${BLUE}Step 2: Installing dependencies...${NC}"
pkg install python git wget unzip -y
if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Failed to install packages${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

echo -e "${BLUE}Step 3: Creating project directory...${NC}"
PROJECT_DIR=~/device-connect-server
mkdir -p "$PROJECT_DIR"
cd "$PROJECT_DIR"
echo -e "${GREEN}✓ Project directory created: $PROJECT_DIR${NC}"
echo ""

echo -e "${BLUE}Step 4: Installing Python packages...${NC}"
pip install flask flask-socketio flask-cors python-socketio werkzeug pillow
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}Warning: Some packages may have failed to install${NC}"
    echo "Trying with Tsinghua mirror..."
    pip install -i https://pypi.tuna.tsinghua.edu.cn/simple flask flask-socketio flask-cors python-socketio werkzeug pillow
fi
echo -e "${GREEN}✓ Python packages installed${NC}"
echo ""

echo -e "${BLUE}Step 5: Creating necessary directories...${NC}"
mkdir -p uploads data templates
echo -e "${GREEN}✓ Directories created${NC}"
echo ""

echo -e "${BLUE}Step 6: Setting up scripts...${NC}"
chmod +x mobile_start.sh
chmod +x setup.sh
echo -e "${GREEN}✓ Scripts configured${NC}"
echo ""

echo -e "${BLUE}Step 7: Installing Termux API (optional)...${NC}"
echo -e "${YELLOW}Note: Termux API provides better background support${NC}"
pkg install termux-api -y
echo ""

echo "========================================"
echo -e "${GREEN}Setup Complete!${NC}"
echo "========================================"
echo ""
echo -e "${BLUE}Next Steps:${NC}"
echo ""
echo "1. Copy your project files:"
echo "   - server.py"
echo "   - templates/index.html"
echo "   - requirements.txt"
echo ""
echo "2. Edit server.py:"
echo "   - Change port to 8080"
echo "   - Ensure host is 0.0.0.0"
echo ""
echo "3. Start the server:"
echo "   ./mobile_start.sh"
echo ""
echo "4. Get your phone's IP:"
echo "   ifconfig wlan0"
echo ""
echo "5. Access from other devices:"
echo "   http://<phone-ip>:8080"
echo ""
echo "========================================"
echo ""

# 显示 IP 地址
echo -e "${BLUE}Your current IP address:${NC}"
IP=$(ifconfig wlan0 2>/dev/null | grep "inet " | awk '{print $2}')
if [ -n "$IP" ]; then
    echo -e "${GREEN}$IP${NC}"
else
    echo -e "${YELLOW}Could not detect IP${NC}"
    echo "Run: ifconfig wlan0"
fi
echo ""

echo -e "${YELLOW}Tip:${NC}"
echo "- Use 'termux-wake-lock' to keep server running"
echo "- Set battery optimization to 'Unrestricted' for Termux"
echo ""
