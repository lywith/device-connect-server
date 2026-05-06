"""
局域网文件互联和聊天服务主程序
支持多终端设备连接、文件传输、实时聊天功能
"""

import os
import json
import time
import uuid
from datetime import datetime
from threading import Lock
from flask import Flask, request, jsonify, send_from_directory, render_template, Response
from flask_socketio import SocketIO, emit
from flask_cors import CORS
from werkzeug.utils import secure_filename
import base64

# 初始化Flask应用
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['DATA_FOLDER'] = os.path.join(os.path.dirname(__file__), 'data')
app.config['MAX_CONTENT_LENGTH'] = 1024 * 1024 * 1024  # 最大上传1GB

# 启用CORS
CORS(app)

# 初始化SocketIO，支持跨域
# 使用 eventlet 或 threading 模式，打包后 threading 更稳定
try:
    socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')
except ValueError:
    # 如果 threading 不可用，使用默认模式
    socketio = SocketIO(app, cors_allowed_origins="*")

# 确保目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['DATA_FOLDER'], exist_ok=True)

# 全局变量
upload_progress = {}  # 存储上传进度 {upload_id: progress}
file_records = []  # 存储文件上传记录
chat_messages = []  # 存储聊天消息历史
connected_clients = {}  # 存储连接的客户端 {client_id: info}
progress_lock = Lock()

# 数据文件路径
FILE_RECORDS_FILE = os.path.join(app.config['DATA_FOLDER'], 'file_records.json')
CHAT_HISTORY_FILE = os.path.join(app.config['DATA_FOLDER'], 'chat_history.json')


def load_existing_files():
    """加载已存在的文件记录"""
    uploads_dir = app.config['UPLOAD_FOLDER']
    if not os.path.exists(uploads_dir):
        return
    
    files = []
    for filename in os.listdir(uploads_dir):
        filepath = os.path.join(uploads_dir, filename)
        if os.path.isfile(filepath):
            stat = os.stat(filepath)
            # 从文件名提取原始名称 (格式: YYYYMMDD_HHMMSS_原文件名)
            original_name = filename
            parts = filename.split('_', 2)
            if len(parts) == 3 and parts[0].isdigit() and len(parts[0]) == 8:
                original_name = parts[2]
            
            file_record = {
                'id': str(uuid.uuid4()),
                'filename': original_name,
                'unique_filename': filename,
                'size': stat.st_size,
                'uploader': 'unknown',
                'upload_time': datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
                'status': 'completed'
            }
            files.append(file_record)
    
    # 按创建时间排序
    files.sort(key=lambda x: x['upload_time'])
    file_records.extend(files)


def load_chat_history():
    """加载聊天历史记录"""
    global chat_messages
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, 'r', encoding='utf-8') as f:
                chat_messages = json.load(f)
            print(f"已加载 {len(chat_messages)} 条聊天历史")
        except Exception as e:
            print(f"加载聊天历史失败: {e}")
            chat_messages = []
    else:
        chat_messages = []


def save_chat_history():
    """保存聊天历史记录"""
    try:
        with open(CHAT_HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(chat_messages, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"保存聊天历史失败: {e}")


def save_file_records():
    """保存文件记录"""
    try:
        with open(FILE_RECORDS_FILE, 'w', encoding='utf-8') as f:
            json.dump(file_records, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"保存文件记录失败: {e}")


def load_file_records():
    """加载文件记录"""
    global file_records
    if os.path.exists(FILE_RECORDS_FILE):
        try:
            with open(FILE_RECORDS_FILE, 'r', encoding='utf-8') as f:
                file_records = json.load(f)
            print(f"已加载 {len(file_records)} 个文件记录")
        except Exception as e:
            print(f"加载文件记录失败: {e}")
            file_records = []


def save_file_record(file_info):
    """保存文件上传记录"""
    record = {
        'id': str(uuid.uuid4()),
        'filename': file_info.get('filename'),
        'unique_filename': file_info.get('unique_filename'),  # 添加唯一文件名
        'size': file_info.get('size'),
        'uploader': file_info.get('uploader', 'anonymous'),
        'upload_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'status': file_info.get('status', 'completed'),
        'upload_id': file_info.get('upload_id')
    }
    file_records.append(record)
    save_file_records()  # 立即保存
    return record


@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/manifest.json')
def manifest():
    """提供 PWA manifest 文件"""
    return send_from_directory('templates', 'manifest.json')


@app.route('/sw.js')
def sw():
    """提供 Service Worker 脚本"""
    return send_from_directory('templates', 'sw.js')


@app.route('/icon-<size>.png')
def icon(size):
    """提供 PWA 图标占位符"""
    # 创建一个简单的 1x1 透明 PNG 作为占位符
    # 实际使用时建议在 templates 或 static 目录放置真实图标并修改此逻辑
    icon_data = base64.b64decode(
        'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
    )
    return Response(icon_data, mimetype='image/png')


@app.route('/api/info')
def api_info():
    """API信息"""
    return jsonify({
        'service': 'Device Connect Server',
        'version': '1.0.0',
        'status': 'running',
        'endpoints': {
            'upload': '/upload',
            'files': '/files',
            'download': '/download/<filename>',
            'chat_history': '/chat/history',
            'clients': '/clients'
        }
    })


@app.route('/upload', methods=['POST'])
def upload_file():
    """文件上传接口，支持进度追踪"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    uploader = request.form.get('uploader', 'anonymous')
    client_id = request.headers.get('X-Client-ID', request.remote_addr)
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # 生成上传ID
    upload_id = str(uuid.uuid4())
    filename = secure_filename(file.filename)
    # 添加时间戳避免文件名冲突
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    unique_filename = f"{timestamp}_{filename}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
    
    # 获取文件大小
    file.seek(0, 2)
    file_size = file.tell()
    file.seek(0)
    
    # 初始化上传进度
    with progress_lock:
        upload_progress[upload_id] = {
            'upload_id': upload_id,
            'filename': filename,
            'unique_filename': unique_filename,
            'size': file_size,
            'uploaded': 0,
            'progress': 0,
            'uploader': uploader,
            'client_id': client_id,
            'status': 'uploading',
            'start_time': time.time()
        }
    
    # 分块读取文件并保存
    chunk_size = 8192
    uploaded_size = 0
    
    try:
        with open(filepath, 'wb') as f:
            while True:
                chunk = file.read(chunk_size)
                if not chunk:
                    break
                f.write(chunk)
                uploaded_size += len(chunk)
                
                # 更新进度
                progress = min(100, int((uploaded_size / file_size) * 100))
                with progress_lock:
                    upload_progress[upload_id]['uploaded'] = uploaded_size
                    upload_progress[upload_id]['progress'] = progress
                
                # 通过WebSocket广播进度
                socketio.emit('upload_progress', {
                    'upload_id': upload_id,
                    'progress': progress,
                    'uploaded': uploaded_size,
                    'size': file_size
                })
        
        # 更新状态为完成
        with progress_lock:
            upload_progress[upload_id]['status'] = 'completed'
            upload_progress[upload_id]['end_time'] = time.time()
            upload_progress[upload_id]['duration'] = (
                upload_progress[upload_id]['end_time'] - 
                upload_progress[upload_id]['start_time']
            )
        
        # 保存文件记录
        file_info = {
            'filename': filename,
            'unique_filename': unique_filename,  # 添加唯一文件名
            'size': file_size,
            'uploader': uploader,
            'status': 'completed',
            'upload_id': upload_id
        }
        record = save_file_record(file_info)
        
        # 广播文件上传完成
        socketio.emit('file_uploaded', {
            'record': record,
            'message': f'文件 {filename} 上传完成'
        })
        
        return jsonify({
            'success': True,
            'upload_id': upload_id,
            'filename': filename,
            'unique_filename': unique_filename,
            'size': file_size,
            'record': record
        }), 201
        
    except Exception as e:
        # 更新状态为失败
        with progress_lock:
            upload_progress[upload_id]['status'] = 'failed'
            upload_progress[upload_id]['error'] = str(e)
        
        return jsonify({'error': str(e)}), 500


@app.route('/upload/progress/<upload_id>')
def get_upload_progress(upload_id):
    """获取上传进度"""
    with progress_lock:
        progress = upload_progress.get(upload_id)
        if not progress:
            return jsonify({'error': 'Upload not found'}), 404
        return jsonify(progress)


@app.route('/files')
def list_files():
    """列出所有上传的文件记录"""
    return jsonify({
        'files': file_records,
        'total': len(file_records)
    })


@app.route('/files/rename', methods=['POST'])
def rename_file():
    """重命名文件"""
    data = request.json
    file_id = data.get('id')
    new_name = data.get('new_name')
    
    if not file_id or not new_name:
        return jsonify({'error': 'Missing parameters'}), 400
    
    # 查找文件记录
    for record in file_records:
        if record['id'] == file_id:
            old_unique_name = record.get('unique_filename', record['filename'])
            old_ext = os.path.splitext(old_unique_name)[1]
            
            # 确保新名称有正确的扩展名
            if not new_name.endswith(old_ext):
                new_name = new_name + old_ext
            
            # 重命名物理文件
            uploads_dir = app.config['UPLOAD_FOLDER']
            old_path = os.path.join(uploads_dir, old_unique_name)
            new_path = os.path.join(uploads_dir, new_name)
            
            if os.path.exists(old_path):
                try:
                    os.rename(old_path, new_path)
                    # 更新记录
                    record['filename'] = new_name
                    record['unique_filename'] = new_name
                    return jsonify({
                        'success': True,
                        'message': '重命名成功',
                        'record': record
                    })
                except Exception as e:
                    return jsonify({'error': str(e)}), 500
            else:
                return jsonify({'error': 'File not found'}), 404
    
    return jsonify({'error': 'File record not found'}), 404


@app.route('/files/delete', methods=['POST'])
def delete_file():
    """删除文件"""
    data = request.json
    file_id = data.get('id')
    
    if not file_id:
        return jsonify({'error': 'Missing file id'}), 400
    
    # 查找文件记录
    for i, record in enumerate(file_records):
        if record['id'] == file_id:
            unique_name = record.get('unique_filename', record['filename'])
            
            # 删除物理文件
            uploads_dir = app.config['UPLOAD_FOLDER']
            filepath = os.path.join(uploads_dir, unique_name)
            
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                    file_records.pop(i)
                    return jsonify({
                        'success': True,
                        'message': '删除成功'
                    })
                except Exception as e:
                    return jsonify({'error': str(e)}), 500
            else:
                file_records.pop(i)
                return jsonify({'success': True, 'message': 'Record deleted'})
    
    return jsonify({'error': 'File not found'}), 404


@app.route('/download/<filename>')
def download_file(filename):
    """下载文件"""
    uploads_dir = app.config['UPLOAD_FOLDER']
    return send_from_directory(uploads_dir, filename, as_attachment=True)


@app.route('/chat/history')
def get_chat_history():
    """获取聊天历史记录"""
    limit = request.args.get('limit', 100, type=int)
    return jsonify({
        'messages': chat_messages[-limit:],
        'total': len(chat_messages)
    })


@app.route('/clients')
def get_connected_clients():
    """获取已连接的客户端列表"""
    clients_list = []
    for client_id, info in connected_clients.items():
        clients_list.append({
            'client_id': client_id,
            **info
        })
    return jsonify({
        'clients': clients_list,
        'total': len(clients_list)
    })


@socketio.on('connect')
def handle_connect():
    """处理客户端连接"""
    client_id = request.args.get('client_id', str(uuid.uuid4()))
    client_name = request.args.get('client_name', 'Unknown')
    device_type = request.args.get('device_type', 'unknown')
    
    connected_clients[client_id] = {
        'client_id': client_id,
        'client_name': client_name,
        'device_type': device_type,
        'ip_address': request.remote_addr,
        'connected_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'sid': request.sid
    }
    
    # 通知所有客户端有新用户加入
    emit('user_joined', {
        'client_id': client_id,
        'client_name': client_name,
        'device_type': device_type,
        'message': f'{client_name} 加入了聊天'
    }, broadcast=True)
    
    # 发送当前在线用户列表给新连接的客户端
    emit('user_list', {
        'clients': list(connected_clients.values())
    })
    
    print(f"客户端连接: {client_name} ({client_id})")


@socketio.on('disconnect')
def handle_disconnect():
    """处理客户端断开连接"""
    sid = request.sid
    client_id = None
    
    for cid, info in connected_clients.items():
        if info.get('sid') == sid:
            client_id = cid
            break
    
    if client_id:
        client_info = connected_clients.pop(client_id)
        client_name = client_info.get('client_name', 'Unknown')
        
        # 通知其他客户端有用户离开
        emit('user_left', {
            'client_id': client_id,
            'client_name': client_name,
            'message': f'{client_name} 离开了聊天'
        }, broadcast=True)
        
        print(f"客户端断开: {client_name} ({client_id})")


@socketio.on('chat_message')
def handle_chat_message(data):
    """处理聊天消息"""
    client_id = data.get('client_id')
    message = data.get('message')
    message_type = data.get('type', 'text')  # text, image, file
    
    if not client_id or not message:
        return
    
    client_info = connected_clients.get(client_id, {})
    client_name = client_info.get('client_name', 'Unknown')
    
    # 创建消息对象
    chat_msg = {
        'id': str(uuid.uuid4()),
        'client_id': client_id,
        'client_name': client_name,
        'message': message,
        'type': message_type,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'device_type': client_info.get('device_type', 'unknown')
    }
    
    # 保存到历史记录
    chat_messages.append(chat_msg)
    
    # 立即保存到文件
    save_chat_history()
    
    # 广播消息给所有客户端
    emit('new_message', chat_msg, broadcast=True)


@socketio.on('typing')
def handle_typing(data):
    """处理正在输入状态"""
    client_id = data.get('client_id')
    is_typing = data.get('is_typing', False)
    
    if client_id and client_id in connected_clients:
        client_name = connected_clients[client_id].get('client_name', 'Unknown')
        emit('user_typing', {
            'client_id': client_id,
            'client_name': client_name,
            'is_typing': is_typing
        }, broadcast=True, include_self=False)


def cleanup_old_progress():
    """清理旧的上传进度数据"""
    current_time = time.time()
    with progress_lock:
        to_remove = []
        for upload_id, progress in upload_progress.items():
            # 清理超过1小时的完成或失败的上传记录
            end_time = progress.get('end_time', progress.get('start_time', 0))
            if progress.get('status') in ['completed', 'failed']:
                if current_time - end_time > 3600:
                    to_remove.append(upload_id)
        
        for upload_id in to_remove:
            del upload_progress[upload_id]


if __name__ == '__main__':
    # 获取本机IP地址
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    # 加载持久化数据
    print("=" * 60)
    print("加载持久化数据...")
    print("=" * 60)
    
    print("加载文件记录...")
    load_file_records()
    
    print("加载已存在的文件...")
    load_existing_files()
    print(f"共有 {len(file_records)} 个文件记录")
    
    print("加载聊天历史...")
    load_chat_history()
    print(f"共有 {len(chat_messages)} 条聊天消息")
    
    print("=" * 60)
    print("局域网文件互联和聊天服务")
    print("=" * 60)
    print(f"服务启动中...")
    print(f"本地访问: http://127.0.0.1:5000")
    print(f"局域网访问: http://{local_ip}:5000")
    print(f"上传目录: {app.config['UPLOAD_FOLDER']}")
    print(f"数据目录: {app.config['DATA_FOLDER']}")
    print("=" * 60)
    
    # 启动服务
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)
