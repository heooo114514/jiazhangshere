print("Starting test...")

try:
    from flask import Flask
    print("Flask imported successfully")
    
    app = Flask(__name__)
    print("Flask app created successfully")
    
    from flask_sqlalchemy import SQLAlchemy
    print("Flask-SQLAlchemy imported successfully")
    
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db = SQLAlchemy(app)
    print("SQLAlchemy initialized successfully")
    
    from models_init import init_models
    print("models_init imported successfully")
    
    User, Post, Comment = init_models(db)
    print("Models initialized successfully")
    
    print("All tests passed!")
    
except Exception as e:
    import traceback
    print(f"Error: {e}")
    traceback.print_exc()