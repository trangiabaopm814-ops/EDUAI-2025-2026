from flask import Flask
from database import db
from routes import init_routes

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///edu_ai.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'your_secret_key'  # Thay bằng key bí mật thực tế

db.init_app(app)

with app.app_context():
    db.create_all()  # Tạo database nếu chưa có

init_routes(app)

if __name__ == '__main__':
    app.run(debug=True)