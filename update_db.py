import sqlite3
import os

# 数据库文件路径
db_path = os.path.join('instance', 'parents_review.db')

# 连接到数据库
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 检查personality_traits列是否已存在
cursor.execute("PRAGMA table_info(post)")
post_columns = [column[1] for column in cursor.fetchall()]

if 'personality_traits' not in post_columns:
    # 添加personality_traits列
    cursor.execute("ALTER TABLE post ADD COLUMN personality_traits VARCHAR(200)")
    print("成功添加personality_traits列到post表")
else:
    print("personality_traits列已存在")

# 检查is_admin列是否已存在
cursor.execute("PRAGMA table_info(user)")
user_columns = [column[1] for column in cursor.fetchall()]

if 'is_admin' not in user_columns:
    # 添加is_admin列
    cursor.execute("ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0")
    print("成功添加is_admin列到user表")
    
    # 设置第一个用户为管理员
    cursor.execute("SELECT id FROM user LIMIT 1")
    first_user = cursor.fetchone()
    if first_user:
        cursor.execute("UPDATE user SET is_admin = 1 WHERE id = ?", (first_user[0],))
        print(f"已设置用户ID {first_user[0]} 为管理员")
else:
    print("is_admin列已存在")

# 检查新的评分字段是否已存在
new_rating_columns = [
    ('attitude', '态度评分'),
    ('evaluation', '评价评分'),
    ('patience', '耐心评分'),
    ('communication', '沟通能力评分'),
    ('responsibility', '责任感评分'),
    ('understanding', '理解能力评分')
]

for column_name, description in new_rating_columns:
    if column_name not in post_columns:
        # 添加评分列，默认值为5
        cursor.execute(f"ALTER TABLE post ADD COLUMN {column_name} INTEGER DEFAULT 5")
        print(f"成功添加{description}({column_name})列到post表")
    else:
        print(f"{description}({column_name})列已存在")

# 提交更改并关闭连接
conn.commit()
conn.close()

print("数据库更新完成")