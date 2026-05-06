"""
API测试脚本
用于测试文件上传和聊天服务的各个接口
"""

import requests
import json

# 服务地址
BASE_URL = 'http://127.0.0.1:5000'

def test_api_info():
    """测试API信息接口"""
    print("测试: 获取API信息")
    response = requests.get(f'{BASE_URL}/api/info')
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_upload_file():
    """测试文件上传"""
    print("测试: 上传文件")
    
    # 创建测试文件
    with open('test_file.txt', 'w', encoding='utf-8') as f:
        f.write('这是一个测试文件内容')
    
    with open('test_file.txt', 'rb') as f:
        files = {'file': ('test_file.txt', f)}
        data = {'uploader': 'test_user'}
        headers = {'X-Client-ID': 'test_client_001'}
        
        response = requests.post(
            f'{BASE_URL}/upload',
            files=files,
            data=data,
            headers=headers
        )
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()
    
    # 清理测试文件
    import os
    if os.path.exists('test_file.txt'):
        os.remove('test_file.txt')

def test_list_files():
    """测试获取文件列表"""
    print("测试: 获取文件列表")
    response = requests.get(f'{BASE_URL}/files')
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_chat_history():
    """测试获取聊天历史"""
    print("测试: 获取聊天历史")
    response = requests.get(f'{BASE_URL}/chat/history?limit=10')
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

def test_clients():
    """测试获取在线客户端"""
    print("测试: 获取在线客户端")
    response = requests.get(f'{BASE_URL}/clients')
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()

if __name__ == '__main__':
    print("=" * 60)
    print("Device Connect Server - API测试")
    print("=" * 60)
    print()
    
    try:
        test_api_info()
        test_list_files()
        test_chat_history()
        test_clients()
        
        print("=" * 60)
        print("测试完成！")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("错误: 无法连接到服务器")
        print("请确保服务已启动: python server.py")
    except Exception as e:
        print(f"错误: {e}")
