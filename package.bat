@echo off
echo ========================================
echo 局域网文件互联和聊天服务 - 打包工具
echo ========================================
echo.

echo 正在检查 PyInstaller...
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 未找到 PyInstaller，正在安装...
    python -m pip install pyinstaller
    if errorlevel 1 (
        echo.
        echo 错误: PyInstaller 安装失败
        echo 请手动运行: pip install pyinstaller
        pause
        exit /b 1
    )
)

echo.
echo 正在检查依赖...
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo 正在安装项目依赖...
    python -m pip install -r requirements.txt
)

echo.
echo 开始打包...
python build.py

echo.
echo ========================================
echo 打包完成!
echo ========================================
echo.
echo 可执行文件位于: dist\DeviceConnectServer\
echo.
pause
