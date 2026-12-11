
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash
from config import Config
from extensions import db, migrate

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)

import models
from models import User


# Hardcoded products
products = [
    {"id": 1, "name": "Wireless Mouse", "price": 150000},
    {"id": 2, "name": "Mechanical Keyboard", "price": 450000},
    {"id": 3, "name": "USB-C Hub", "price": 275000}
]


# Product routes
@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = next(
        (item for item in products if item["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"message": "Product not found"}), 404

    return jsonify(product)


# User routes
@app.route("/users", methods=["POST"])
def register_user():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Request body is required"}), 400

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({
            "message": "Username, email, and password are required"
        }), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "Email already registered"}), 409

    hashed_password = generate_password_hash(password)

    new_user = User(
        username=username,
        email=email,
        password_hash=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully",
        "user": {
            "id": str(new_user.id),
            "username": new_user.username,
            "email": new_user.email,
            "role": new_user.role
        }
    }), 201


@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.order_by(User.created_at).all()

    return jsonify([
        {
            "id": str(user.id),
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "created_at": user.created_at.isoformat()
        }
        for user in users
    ]), 200


@app.route("/users/<uuid:user_id>", methods=["GET"])
def get_user(user_id):
    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "id": str(user.id),
        "username": user.username,
        "email": user.email,
        "role": user.role,
        "created_at": user.created_at.isoformat()
    }), 200


# Database connection test
with app.app_context():
    with db.engine.connect():
        print("Database connection successful!")


if __name__ == "__main__":
    app.run(debug=True)
