from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

# 这里我们不会直接导入db，而是在app.py中设置它

# 定义模型类，但不会直接使用db对象
# 这将在app.py中通过init_db函数完成

class User:
    pass

class Post:
    pass

class Comment:
    pass

# 实际的模型定义将在init_db函数中完成
def init_db(db):
    global User, Post, Comment
    
    class User(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        username = db.Column(db.String(80), unique=True, nullable=False)
        email = db.Column(db.String(120), unique=True, nullable=False)
        password_hash = db.Column(db.String(128))
        is_admin = db.Column(db.Boolean, default=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)
        
        posts = db.relationship('Post', backref='author', lazy=True)
        comments = db.relationship('Comment', backref='author', lazy=True)
        
        def set_password(self, password):
            self.password_hash = generate_password_hash(password)
        
        def check_password(self, password):
            return check_password_hash(self.password_hash, password)
        
        def __repr__(self):
            return f'<User {self.username}>'

    class Post(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        title = db.Column(db.String(200), nullable=False)
        content = db.Column(db.Text, nullable=False)
        content_html = db.Column(db.Text)
        personality_traits = db.Column(db.String(200))  # 存储家人性格特征
        # 新增属性字段
        attitude = db.Column(db.Integer, default=5)  # 态度评分，1-10分
        evaluation = db.Column(db.Integer, default=5)  # 评价评分，1-10分
        patience = db.Column(db.Integer, default=5)  # 耐心评分，1-10分
        communication = db.Column(db.Integer, default=5)  # 沟通能力，1-10分
        responsibility = db.Column(db.Integer, default=5)  # 责任感，1-10分
        understanding = db.Column(db.Integer, default=5)  # 理解能力，1-10分
        created_at = db.Column(db.DateTime, default=datetime.utcnow)
        updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
        
        user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
        
        comments = db.relationship('Comment', backref='post', lazy=True, cascade='all, delete-orphan')
        
        def get_personality_traits(self):
            """获取性格特征列表"""
            if self.personality_traits:
                return self.personality_traits.split(',')
            return []
        
        def get_rating_labels(self):
            """获取评分标签"""
            return {
                'attitude': '态度',
                'evaluation': '评价',
                'patience': '耐心',
                'communication': '沟通能力',
                'responsibility': '责任感',
                'understanding': '理解能力'
            }
        
        def get_rating_stars(self, rating):
            """将评分转换为星级显示"""
            full_stars = '★' * rating
            empty_stars = '☆' * (10 - rating)
            return full_stars + empty_stars
        
        def __repr__(self):
            return f'<Post {self.title}>'

    class Comment(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        content = db.Column(db.Text, nullable=False)
        content_html = db.Column(db.Text)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)
        updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
        
        user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
        post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
        
        def __repr__(self):
            return f'<Comment {self.id}>'
    
    return User, Post, Comment