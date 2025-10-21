from flask import render_template, request, redirect, url_for, flash, session
from functools import wraps
from app import app, db, User, Post, Comment
from datetime import datetime
import markdown

# 管理员权限检查装饰器
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('请先登录', 'danger')
            return redirect(url_for('login'))
        
        user = User.query.get(session['user_id'])
        if not user or not user.is_admin:
            flash('您没有权限访问此页面', 'danger')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

def markdown_to_html(text):
    return markdown.markdown(text, extensions=['fenced_code', 'tables', 'nl2br'])

@app.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('index.html', posts=posts)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        password_confirm = request.form['password_confirm']
        
        if password != password_confirm:
            flash('密码不匹配', 'danger')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('用户名已存在', 'danger')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('邮箱已被注册', 'danger')
            return render_template('register.html')
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('注册成功，请登录', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('登录成功', 'success')
            return redirect(url_for('index'))
        else:
            flash('用户名或密码错误', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('已退出登录', 'info')
    return redirect(url_for('index'))

@app.route('/post/new', methods=['GET', 'POST'])
def new_post():
    if 'user_id' not in session:
        flash('请先登录', 'danger')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        
        # 获取性格特征
        personality_traits = request.form.getlist('personality')
        personality_str = ','.join(personality_traits) if personality_traits else ''
        
        # 获取评分
        attitude = int(request.form.get('attitude', 5))
        evaluation = int(request.form.get('evaluation', 5))
        patience = int(request.form.get('patience', 5))
        communication = int(request.form.get('communication', 5))
        responsibility = int(request.form.get('responsibility', 5))
        understanding = int(request.form.get('understanding', 5))
        
        if not title or not content:
            flash('标题和内容不能为空', 'danger')
            return render_template('new_post.html')
        
        post = Post(
            title=title,
            content=content,
            content_html=markdown_to_html(content),
            personality_traits=personality_str,
            attitude=attitude,
            evaluation=evaluation,
            patience=patience,
            communication=communication,
            responsibility=responsibility,
            understanding=understanding,
            user_id=session['user_id']
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash('帖子发布成功', 'success')
        return redirect(url_for('post', post_id=post.id))
    
    return render_template('new_post.html')

@app.route('/post/<int:post_id>')
def post(post_id):
    post = Post.query.get_or_404(post_id)
    comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at.asc()).all()
    return render_template('post.html', post=post, comments=comments)

@app.route('/post/<int:post_id>/comment', methods=['POST'])
def add_comment(post_id):
    if 'user_id' not in session:
        flash('请先登录', 'danger')
        return redirect(url_for('login'))
    
    post = Post.query.get_or_404(post_id)
    content = request.form['content']
    
    if not content:
        flash('评论内容不能为空', 'danger')
        return redirect(url_for('post', post_id=post_id))
    
    comment = Comment(
        content=content,
        content_html=markdown_to_html(content),
        user_id=session['user_id'],
        post_id=post_id
    )
    
    db.session.add(comment)
    db.session.commit()
    
    flash('评论添加成功', 'success')
    return redirect(url_for('post', post_id=post_id))

@app.route('/profile/<int:user_id>')
def profile(user_id):
    user = User.query.get_or_404(user_id)
    posts = Post.query.filter_by(user_id=user_id).order_by(Post.created_at.desc()).all()
    return render_template('profile.html', user=user, posts=posts)

# 管理后台路由
@app.route('/admin')
@admin_required
def admin_dashboard():
    post_count = Post.query.count()
    user_count = User.query.count()
    comment_count = Comment.query.count()
    recent_posts = Post.query.order_by(Post.created_at.desc()).limit(5).all()
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', 
                          post_count=post_count, 
                          user_count=user_count, 
                          comment_count=comment_count,
                          recent_posts=recent_posts,
                          recent_users=recent_users)

@app.route('/admin/posts')
@admin_required
def admin_posts():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False
    )
    return render_template('admin/posts.html', posts=posts)

@app.route('/admin/posts/<int:post_id>/delete', methods=['POST'])
@admin_required
def admin_delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('帖子已删除', 'success')
    return redirect(url_for('admin_posts'))

@app.route('/admin/users')
@admin_required
def admin_users():
    page = request.args.get('page', 1, type=int)
    users = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False
    )
    return render_template('admin/users.html', users=users)

@app.route('/admin/users/<int:user_id>/toggle_admin', methods=['POST'])
@admin_required
def admin_toggle_admin(user_id):
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    
    status = "设置为管理员" if user.is_admin else "取消管理员权限"
    flash(f'用户 {user.username} 已{status}', 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/users/<int:user_id>/delete', methods=['POST'])
@admin_required
def admin_delete_user(user_id):
    user = User.query.get_or_404(user_id)
    
    # 防止删除自己
    if user.id == session['user_id']:
        flash('您不能删除自己的账号', 'danger')
        return redirect(url_for('admin_users'))
    
    # 删除用户的所有帖子和评论
    Post.query.filter_by(user_id=user.id).delete()
    Comment.query.filter_by(user_id=user.id).delete()
    
    db.session.delete(user)
    db.session.commit()
    flash('用户已删除', 'success')
    return redirect(url_for('admin_users'))