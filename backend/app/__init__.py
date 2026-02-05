from flask import Flask
from flask_cors import CORS
from .routes.api import api_bp

def create_app():
    app = Flask(__name__)
    
    # 允许所有跨域请求
    CORS(app)
    
    # 注册蓝图
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
