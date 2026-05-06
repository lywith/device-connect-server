"""
打包脚本 - 使用 PyInstaller 将项目打包为可执行文件
"""
import os
import sys
import shutil
from pathlib import Path

def build_executable():
    """构建可执行文件"""
    
    # 项目根目录
    project_dir = Path(__file__).parent
    print(f"项目目录: {project_dir}")
    
    # 检查必要的文件和目录
    required_files = [
        'server.py',
        'templates/index.html',
        'requirements.txt'
    ]
    
    for file in required_files:
        if not (project_dir / file).exists():
            print(f" 错误: 缺少必要文件 {file}")
            return False
    
    print("✅ 所有必要文件存在")
    
    # 创建打包配置
    spec_content = f'''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['server.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('templates', 'templates'),
    ],
    hiddenimports=[
        'flask',
        'flask_socketio',
        'flask_cors',
        'socketio',
        'socketio.server',
        'engineio',
        'engineio.server',
        'engineio.async_drivers.threading',
        'engineio.async_drivers.eventlet',
        'engineio.async_drivers.gevent',
        'jinja2',
        'markupsafe',
        'werkzeug',
    ],
    hookspath=[],
    hooksconfig={{}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='DeviceConnectServer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='DeviceConnectServer',
)
'''
    
    # 写入 spec 文件
    spec_file = project_dir / 'device_connect.spec'
    with open(spec_file, 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✅ 已创建打包配置文件: device_connect.spec")
    
    # 执行打包命令
    import subprocess
    
    # 清理旧的构建文件
    print("清理旧的构建文件...")
    import shutil
    build_dir = project_dir / 'build'
    dist_dir = project_dir / 'dist'
    
    if build_dir.exists():
        shutil.rmtree(build_dir)
        print("  已清理 build 目录")
    
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("  已清理 dist 目录")
    
    print("\n开始打包...")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            ['pyinstaller', '--clean', 'device_connect.spec'],
            cwd=str(project_dir),
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ 打包成功!")
            
            # 检查输出文件
            dist_dir = project_dir / 'dist' / 'DeviceConnectServer'
            if dist_dir.exists():
                print(f"\n 可执行文件位置: {dist_dir}")
                print("\n目录内容:")
                for item in dist_dir.iterdir():
                    print(f"  - {item.name}")
                
                # 创建使用说明
                create_readme(dist_dir)
                
                return True
            else:
                print("❌ 错误: 打包输出目录不存在")
                return False
        else:
            print("❌ 打包失败!")
            print("错误信息:")
            print(result.stderr)
            return False
            
    except FileNotFoundError:
        print("❌ 错误: PyInstaller 未安装")
        print("请先运行: pip install pyinstaller")
        return False
    except Exception as e:
        print(f"❌ 打包过程出错: {e}")
        return False


def create_readme(dist_dir):
    """创建使用说明"""
    readme_content = """# 局域网文件互联和聊天服务

## 快速开始

1. **启动服务**
   - Windows: 双击运行 `DeviceConnectServer.exe`
   - 看到服务地址后，在浏览器访问

2. **访问服务**
   - 本机访问: http://127.0.0.1:5000
   - 局域网访问: http://[你的IP]:5000

3. **功能说明**
   - 文件上传下载管理
   - 实时聊天功能
   - 多设备连接支持

## 注意事项

- 首次启动可能需要几秒钟加载
- 保持窗口打开以维持服务运行
- 关闭控制台窗口将停止服务
- 上传的文件保存在 `uploads` 目录
- 数据文件保存在 `data` 目录

## 技术支持

如有问题，请查看控制台窗口的错误信息。
"""
    
    readme_file = dist_dir / 'README.txt'
    with open(readme_file, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print("✅ 已创建使用说明: README.txt")


if __name__ == '__main__':
    print("=" * 60)
    print("局域网文件互联和聊天服务 - 打包工具")
    print("=" * 60)
    print()
    
    success = build_executable()
    
    if success:
        print("\n" + "=" * 60)
        print(" 打包完成!")
        print("=" * 60)
        print("\n下一步:")
        print("1. 进入 dist/DeviceConnectServer 目录")
        print("2. 运行 DeviceConnectServer.exe")
        print("3. 在浏览器访问显示的地址")
    else:
        print("\n" + "=" * 60)
        print("❌ 打包失败")
        print("=" * 60)
        print("\n请检查:")
        print("1. 是否已安装 PyInstaller: pip install pyinstaller")
        print("2. 是否已安装所有依赖: pip install -r requirements.txt")
        print("3. 项目文件是否完整")
