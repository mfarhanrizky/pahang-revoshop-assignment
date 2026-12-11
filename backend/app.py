
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify
from config import Config
from extensions import db, migrate

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)

products = [
    {"id": 1, "name": "Wireless Mouse", "price": 150000},
    {"id": 2, "name": "Mechanical Keyboard", "price": 450000},
    {"id": 3, "name": "USB-C Hub", "price": 275000}
]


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


with app.app_context():
    with db.engine.connect():
        print("Database connection successful!")


if __name__ == "__main__":
    app.run(debug=True)
