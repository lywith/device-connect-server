# Android APK 打包指南

##  概述

本指南介绍如何将项目打包为 Android APK 应用，使用 Cordova 框架。

---

##  方案选择

### 方案对比

| 方案 | 难度 | 大小 | 体验 | 推荐度 |
|------|------|------|------|--------|
| **PWA**（推荐） | ⭐ | 0 MB | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Cordova** | ⭐⭐⭐ | 30 MB | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **原生 Android** | ⭐⭐⭐⭐⭐ | 50 MB | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |

**PWA 优势**:
- ✅ 零开发成本
- ✅ 跨平台（Android + iOS）
- ✅ 自动更新
- ✅ 体积小
- ✅ 立即可用

**Cordova 优势**:
- ✅ 可发布到应用商店
- ✅ 可访问设备功能
- ✅ 更像原生 App
-  需要 Android 开发环境

---

##  方案一：PWA（强烈推荐）

###  已完成！

项目**已经支持 PWA**，无需额外打包！

### 使用方法

#### Android 用户
1. 手机浏览器访问：`http://服务器IP:5000`
2. 点击浏览器菜单（三个点）
3. 选择"添加到主屏幕"或"安装应用"
4. 桌面会出现应用图标
5. 点击图标启动，全屏运行

#### iOS 用户
1. Safari 访问：`http://服务器IP:5000`
2. 点击"分享"按钮
3. 选择"添加到主屏幕"
4. 点击"添加"

### 功能特性
- ✅ 全屏显示（无地址栏）
- ✅ 离线支持
- ✅ 快速启动
- ✅ 自动更新
- ✅ 推送通知（可扩展）

### 详细指南
查看 [PWA_GUIDE.md](PWA_GUIDE.md)

---

##  方案二：Cordova APK 打包

如果您确实需要 APK 文件，可以按照以下步骤操作。

###  系统要求

#### 必需软件
1. **Node.js** (v14+)
   - 下载：https://nodejs.org/
   - 验证：`node --version`

2. **Java JDK** (v11 或 v17)
   - 下载：https://adoptium.net/
   - 验证：`java -version`
   - 设置 JAVA_HOME 环境变量

3. **Android SDK**
   - 方式 1：安装 Android Studio
     - 下载：https://developer.android.com/studio
   - 方式 2：安装命令行工具
     - 下载：https://developer.android.com/studio/command-line

4. **Gradle**
   - Android Studio 自带
   - 或单独安装

###  环境变量配置

#### Windows

**系统变量**:
```
JAVA_HOME = C:\Program Files\Java\jdk-17
ANDROID_HOME = C:\Users\用户名\AppData\Local\Android\Sdk
Path 添加:
  - %JAVA_HOME%\bin
  - %ANDROID_HOME%\platform-tools
  - %ANDROID_HOME%\tools
  - %ANDROID_HOME%\tools\bin
```

###  打包步骤

#### 步骤 1: 安装 Node.js

访问 https://nodejs.org/ 下载并安装 LTS 版本。

验证安装：
```bash
node --version
npm --version
```

#### 步骤 2: 安装 Cordova

```bash
npm install -g cordova
```

验证：
```bash
cordova --version
```

#### 步骤 3: 安装 Android 开发环境

**推荐方式**：安装 Android Studio

1. 下载：https://developer.android.com/studio
2. 安装时勾选 "Android SDK" 和 "Android SDK Platform"
3. 安装完成后，打开 SDK Manager
4. 安装以下组件：
   - Android SDK Platform 33
   - Android SDK Build-Tools 33.0.0
   - Android Emulator
   - Android SDK Platform-Tools

#### 步骤 4: 配置环境变量

**Windows**:
1. 右键"此电脑" → 属性
2. 高级系统设置 → 环境变量
3. 添加系统变量：
   ```
   JAVA_HOME = JDK 安装路径
   ANDROID_HOME = Android SDK 路径
   ```
4. 在 Path 中添加：
   ```
   %JAVA_HOME%\bin
   %ANDROID_HOME%\platform-tools
   %ANDROID_HOME%\tools
   %ANDROID_HOME%\tools\bin
   ```

**验证**:
```bash
echo %JAVA_HOME%
echo %ANDROID_HOME%
java -version
adb --version
```

#### 步骤 5: 运行打包脚本

```bash
build_android.bat
```

脚本会自动：
1. ✅ 检查 Node.js
2. ✅ 安装 Cordova
3. ✅ 创建项目
4. ✅ 添加 Android 平台
5. ✅ 复制 Web 文件
6. ✅ 构建 APK

#### 步骤 6: 查找 APK 文件

打包成功后，APK 位于：
```
cordova-app\platforms\android\app\build\outputs\apk\debug\app-debug.apk
```

---

###  手动打包步骤

如果批处理脚本失败，可以手动执行：

#### 1. 创建 Cordova 项目
```bash
cd cordova-app
npm install
```

#### 2. 添加 Android 平台
```bash
cordova platform add android
```

#### 3. 复制 Web 文件
```bash
# Windows
copy ..\templates\index.html www\
copy ..\templates\manifest.json www\
copy ..\templates\sw.js www\
copy ..\templates\icon-*.png www\
```

#### 4. 构建 APK
```bash
cordova build android
```

#### 5. 生成签名 APK（可选）

**创建密钥**:
```bash
keytool -genkey -v -keystore my-release-key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias my-alias
```

**构建签名 APK**:
```bash
cordova build android --release -- --keystore=my-release-key.jks --alias=my-alias --storePassword=密码 --password=密码
```

---

##  Cordova 配置说明

### config.xml

```xml
<?xml version='1.0' encoding='utf-8'?>
<widget id="com.example.deviceconnect" version="1.0.0">
    <name>DeviceConnect</name>
    <content src="index.html" />
    
    <!-- 权限配置 -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    
    <!-- 允许 HTTP 流量 -->
    <application android:usesCleartextTraffic="true" />
</widget>
```

### 关键配置

1. **widget id** - 应用包名，必须唯一
2. **version** - 应用版本号
3. **content src** - 启动页面
4. **access origin** - 允许访问的域名（* 表示所有）
5. **usesCleartextTraffic** - 允许 HTTP（用于访问局域网服务器）

---

##  常见问题

### Q1: cordova: command not found

**解决**:
```bash
npm install -g cordova
```

---

### Q2: Android SDK not found

**解决**:
1. 安装 Android Studio
2. 设置 ANDROID_HOME 环境变量
3. 重启命令行

---

### Q3: Gradle build failed

**解决**:
1. 检查 Java 版本（需要 11 或 17）
2. 更新 Android SDK
3. 清理构建：`cordova clean android`
4. 重新构建

---

### Q4: 安装后无法连接服务器

**解决**:
1. 确保服务器正在运行
2. 检查 IP 地址是否正确
3. 确认设备在同一局域网
4. 检查防火墙设置

---

### Q5: APK 安装失败

**解决**:
1. 开启"未知来源"安装权限
2. 检查 APK 签名
3. 使用 debug 版本测试
4. 检查 Android 版本兼容性

---

##  分发 APK

### 方法一：直接分发 APK

1. 找到 `app-debug.apk` 文件
2. 通过以下方式发送给用户：
   - 蓝牙
   - WiFi 传输
   - USB 拷贝
   - 邮件/聊天工具
3. 用户在手机上安装

### 方法二：发布到应用商店

1. 生成签名 APK（release 版本）
2. 注册开发者账号（Google Play 需要 $25）
3. 准备应用截图和描述
4. 提交审核
5. 审核通过后上架

---

## 📊 方案对比总结

### 何时使用 PWA

- ✅ 局域网应用
- ✅ 内部工具
- ✅ 快速部署
- ✅ 频繁更新
- ✅ 跨平台需求

### 何时使用 APK

-  需要发布到应用商店
-  需要深度设备访问
-  需要后台服务
-  需要离线功能（复杂场景）

---

##  推荐方案

**对于本项目，强烈推荐使用 PWA**：

### 理由

1. **零成本** - 无需额外开发
2. **即时可用** - 已经支持
3. **跨平台** - Android + iOS
4. **自动更新** - 服务端更新即生效
5. **体验好** - 全屏、快速、离线

### 使用方法

```
1. 手机浏览器访问 http://服务器IP:5000
2. 点击"添加到主屏幕"
3. 像原生 App 一样使用
```

---

##  相关文档

- **PWA 使用指南**: [PWA_GUIDE.md](PWA_GUIDE.md)
- **Android 打包指南**: [ANDROID_BUILD_GUIDE.md](ANDROID_BUILD_GUIDE.md)
- **Cordova 官方文档**: https://cordova.apache.org/

---

## 🎉 总结

### ✅ 已实现

1. ✅ PWA 完整支持
2. ✅ Cordova 打包配置
3. ✅ 自动打包脚本
4. ✅ 详细文档

###  下一步

**推荐**：使用 PWA 方案
1. 访问 http://服务器IP:5000
2. 添加到主屏幕
3. 开始使用

**可选**：使用 Cordova 打包 APK
1. 安装必需软件
2. 运行 build_android.bat
3. 获取 APK 文件

---

**现在就试试吧！** 🎊
