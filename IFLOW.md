# 评测我家的家长 - 项目概述

## 项目简介

这是一个基于Flask的家长评测分享平台，用户可以注册账号，发表关于家长的评测（支持Markdown格式），查看其他用户的评测并发表评论。网站还包含一个管理后台，管理员可以管理帖子和用户。该平台支持多维度评分系统，包括态度、评价、耐心、沟通能力、责任感和理解能力等方面的评分。

## 技术栈

- **后端框架**: Flask 2.3.3
- **数据库**: SQLite (使用Flask-SQLAlchemy 3.0.5)
- **数据库迁移**: Flask-Migrate 4.0.5
- **Markdown处理**: Markdown 3.5.1
- **安全**: Werkzeug 2.3.7 (用于密码哈希)
- **前端**: Bootstrap 5.3.0, Bootstrap Icons
- **Markdown实时预览**: marked.js (客户端)
- **Python版本**: 3.8+ (当前测试环境: Python 3.11.9)

## 项目结构

```
jiazhangshere/
├── app.py              # Flask应用主文件
├── models.py           # 数据库模型定义(已弃用)
├── models_init.py      # 数据库模型初始化文件
├── routes.py           # 路由和视图函数
├── update_db.py        # 数据库更新脚本
├── requirements.txt    # Python依赖
├── admin.txt           # 管理员用户名配置文件
├── IFLOW.md           # 项目说明文件 (本文件)
├── simple_test.py      # 简单测试脚本
├── test_app.py         # 应用测试脚本
├── static/             # 静态文件
│   └── style.css      # 自定义样式
├── templates/          # HTML模板
│   ├── admin/         # 管理后台模板
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── posts.html
│   │   └── users.html
│   ├── base.html      # 基础模板
│   ├── index.html     # 首页
│   ├── login.html     # 登录页面
│   ├── register.html  # 注册页面
│   ├── new_post.html  # 发帖页面
│   ├── post.html      # 帖子详情页
│   └── profile.html   # 用户主页
├── instance/          # 实例数据 (包含SQLite数据库)
│   └── parents_review.db
└── __pycache__/       # Python缓存文件
```

## 数据库模型

### User (用户模型)
- `id`: 用户ID (主键)
- `username`: 用户名 (唯一)
- `email`: 电子邮箱 (唯一)
- `password_hash`: 密码哈希
- `is_admin`: 是否为管理员
- `created_at`: 创建时间
- `posts`: 用户发表的帖子 (关系)
- `comments`: 用户发表的评论 (关系)

### Post (帖子模型)
- `id`: 帖子ID (主键)
- `title`: 帖子标题
- `content`: 帖子内容 (Markdown格式)
- `content_html`: 转换后的HTML内容
- `personality_traits`: 家人性格特征 (逗号分隔)
- `attitude`: 态度评分 (1-10分，默认5)
- `evaluation`: 评价评分 (1-10分，默认5)
- `patience`: 耐心评分 (1-10分，默认5)
- `communication`: 沟通能力评分 (1-10分，默认5)
- `responsibility`: 责任感评分 (1-10分，默认5)
- `understanding`: 理解能力评分 (1-10分，默认5)
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `user_id`: 作者ID (外键)
- `comments`: 帖子评论 (关系)

### Comment (评论模型)
- `id`: 评论ID (主键)
- `content`: 评论内容 (Markdown格式)
- `content_html`: 转换后的HTML内容
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `user_id`: 评论者ID (外键)
- `post_id`: 帖子ID (外键)

## 主要功能

### 用户功能
- 用户注册和登录
- 发表家长评测 (支持Markdown格式)
- 多维度评分系统 (态度、评价、耐心、沟通能力、责任感、理解能力)
- 查看评测列表和详情
- 发表评论
- 查看个人主页

### Markdown编辑器
- 三种编辑模式：编辑、预览、分屏
- 实时Markdown预览
- Markdown语法帮助

### 管理后台
- 仪表盘：显示网站统计数据
- 帖子管理：查看和删除帖子
- 用户管理：查看用户、设置/取消管理员权限、删除用户

### 管理员配置
- 管理员用户名通过 `admin.txt` 文件配置
- 应用启动时自动更新管理员权限
- 支持多个管理员用户

## 构建和运行

### 环境要求
- Python 3.8+
- pip

### 安装依赖
```bash
pip install -r requirements.txt
```

### 运行应用
```bash
python app.py
```

应用将在 http://127.0.0.1:5000 上运行。

### 数据库更新
如果数据库架构发生变化，可以运行更新脚本：
```bash
python update_db.py
```

该脚本会自动检查并添加缺失的数据库字段，包括：
- personality_traits 列
- is_admin 列
- 各种评分列 (attitude, evaluation, patience, communication, responsibility, understanding)

## 开发约定

### 代码结构
- 使用MVC架构模式
- 路由和视图函数在 `routes.py` 中定义
- 数据库模型在 `models_init.py` 中定义
- 模型初始化通过 `init_models()` 函数完成
- 模板文件放在 `templates` 目录中

### 权限控制
- 使用 `@admin_required` 装饰器限制管理员访问
- 用户登录状态通过session管理
- 管理员用户通过 `admin.txt` 文件配置

### 模板约定
- 使用Bootstrap 5作为UI框架
- 继承 `base.html` 作为基础模板
- 使用Bootstrap Icons作为图标库

### 数据库约定
- 使用Flask-SQLAlchemy ORM
- 模型类名使用大驼峰命名法
- 表名自动转换为小写加下划线
- 数据库文件存储在 `instance/parents_review.db`

## 管理员配置

### admin.txt 文件格式
```
# 管理员用户名配置文件
# 在此文件中添加管理员用户名，每行一个用户名
# 例如：
# admin
# superuser

admin
YlikoNeko
MCatMeow
```

### 管理员权限更新
应用启动时会自动执行以下操作：
1. 读取 `admin.txt` 文件中的管理员用户名
2. 检查数据库中对应的用户
3. 为匹配的用户设置管理员权限

## 部署注意事项

1. 在生产环境中，更改 `SECRET_KEY` 为安全的随机值
2. 考虑使用更强大的数据库（如PostgreSQL或MySQL）
3. 配置适当的文件上传限制（如果需要）
4. 设置适当的日志级别和日志轮转
5. 考虑使用WSGI服务器（如Gunicorn或uWSGI）而不是Flask开发服务器
6. 确保 `admin.txt` 文件权限设置正确，避免未授权访问

## 扩展建议

1. 添加用户头像上传功能
2. 实现帖子点赞功能
3. 添加邮件通知系统
4. 实现帖子搜索功能
5. 添加用户私信功能
6. 实现帖子分类和标签系统
7. 添加数据备份和恢复功能
8. 实现评分统计和可视化功能
9. 添加用户关注系统
10. 实现帖子举报功能

## 故障排除

### 常见问题
1. **导入错误**: 确保所有依赖已正确安装
2. **数据库连接错误**: 检查 `instance` 目录是否存在且有写入权限
3. **管理员权限问题**: 检查 `admin.txt` 文件格式和内容

### 测试
项目包含测试脚本：
- `simple_test.py`: 基础Python环境测试
- `test_app.py`: 应用组件测试

运行测试：
```bash
python simple_test.py
python test_app.py
```