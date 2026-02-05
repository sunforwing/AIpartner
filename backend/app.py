from app import create_app

app = create_app()

if __name__ == '__main__':
    # 启动 Flask 应用，监听所有 IP，端口 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
