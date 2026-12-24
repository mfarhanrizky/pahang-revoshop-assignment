
from dotenv import load_dotenv
load_dotenv()

from flask import Flask
from config import Config
from extensions import db, migrate, jwt
from models import User, Product, Order, OrderItem, Category
from routes import (
    user_bp,
    auth_bp,
    category_bp,
    product_bp,
    order_bp,
    order_items_bp
)

app = Flask(__name__)
app.config.from_object(Config)

jwt.init_app(app)
db.init_app(app)
migrate.init_app(app, db)

app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(category_bp)
app.register_blueprint(product_bp)
app.register_blueprint(order_bp)
app.register_blueprint(order_items_bp)


@app.route("/")
def home():
    return "Server is running!"


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
