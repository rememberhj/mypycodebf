from flask import Flask, send_from_directory, abort, request, jsonify, g
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 配置参数
DOWNLOADS_DIR = os.path.join(os.getcwd(), 'downloads')
#DATABASE = 'downloads.db'
UPLOAD_FOLDER = 'downloads'
ALLOWED_EXTENSIONS = {'exe', 'zip', 'msi'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB限制

# 文件白名单
ALLOWED_FILES = {
    'hosts': 'hosts',
    'reader': '云读卡控件V5.0.10_01.exe',
    'zero-trust': 'zTrust[https@ztrust.yn.189.cn]_[WinServer].exe',
    'chrome41': '谷歌41版本浏览器.zip',
    'antivirus': 'agent_149_x64.msi',
    'senrui-camera': '森锐V1.01.07_01_活体和无纸化.exe',
    'hjaa':'hjaa.exe',
    'remote-card': '异地补卡工具和操作指南包.zip'
}

# 数据库连接函数'''


# 主页面
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

# 文件下载路由
@app.route('/download/<file_key>')
def download_file(file_key):
    """安全文件下载接口"""
    if file_key not in ALLOWED_FILES:
        abort(404, description="文件不存在")
    
    filename = ALLOWED_FILES[file_key]
    file_path = os.path.join(DOWNLOADS_DIR, filename)
    
    if not os.path.isfile(file_path):
        abort(404, description="文件未找到")
    
    # 记录下载
    
    return send_from_directory(
        DOWNLOADS_DIR,
        filename,
        as_attachment=True,
        download_name=filename
    )

# 下载统计路由

if __name__ == '__main__':
    # 创建下载目录（如果不存在）
    os.makedirs(DOWNLOADS_DIR, exist_ok=True)
    
    # 初始化数据库
    
    # 启动服务器
    
    app.run(host='0.0.0.0', port=8000, debug=False)