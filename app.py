from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import markdown
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parents_review.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# 导入模型初始化函数
from models_init import init_models

# 初始化模型并获取模型类
User, Post, Comment = init_models(db)

# 导入路由
from routes import *

# 添加current_user上下文处理器
@app.context_processor
def inject_user():
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        return {'current_user': user}
    return {'current_user': None}

def load_admin_users():
    """从admin.txt文件加载管理员用户名列表"""
    admin_users = []
    try:
        if os.path.exists('admin.txt'):
            with open('admin.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    # 跳过空行和注释行（以#开头）
                    if line and not line.startswith('#'):
                        admin_users.append(line)
    except Exception as e:
        print(f"读取admin.txt文件时出错: {e}")
    return admin_users

def update_admin_permissions():
    """更新用户的管理员权限"""
    admin_usernames = load_admin_users()
    if not admin_usernames:
        return
    
    for username in admin_usernames:
        user = User.query.filter_by(username=username).first()
        if user and not user.is_admin:
            user.is_admin = True
            print(f"已设置用户 '{username}' 为管理员")
    
    # 提交更改
    try:
        db.session.commit()
        print("管理员权限更新完成")
    except Exception as e:
        db.session.rollback()
        print(f"更新管理员权限时出错: {e}")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # 启动时更新管理员权限
        update_admin_permissions()
    app.run(debug=True)