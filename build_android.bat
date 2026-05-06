@echo off
echo ========================================
echo DeviceConnect APK Builder
echo ========================================
echo.

REM 检查 Node.js
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Node.js not found
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

REM 检查 Cordova
where cordova >nul 2>nul
if %errorlevel% neq 0 (
    echo Installing Cordova...
    call npm install -g cordova
    if %errorlevel% neq 0 (
        echo Error: Failed to install Cordova
        pause
        exit /b 1
    )
)

echo.
echo Creating Cordova project...
cd cordova-app

REM 安装依赖
call npm install
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Adding Android platform...
call cordova platform add android
if %errorlevel% neq 0 (
    echo Error: Failed to add Android platform
    pause
    exit /b 1
)

echo.
echo Copying web files...
REM 复制 Web 文件到 www 目录
if not exist "www" mkdir www
copy /Y ..\templates\index.html www\index.html
copy /Y ..\templates\manifest.json www\manifest.json
copy /Y ..\templates\sw.js www\sw.js
copy /Y ..\templates\icon-192.png www\icon-192.png
copy /Y ..\templates\icon-512.png www\icon-512.png

echo.
echo Building APK...
call cordova build android
if %errorlevel% neq 0 (
    echo Error: Failed to build APK
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Success!
echo ========================================
echo.
echo APK location:
echo platforms\android\app\build\outputs\apk\debug\app-debug.apk
echo.
pause
