
from flask import Flask, jsonify

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Wireless Mouse",
        "price": 150000
    },
    {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 450000
    },
    {
        "id": 3,
        "name": "USB-C Hub",
        "price": 275000
    }
]


@app.route("/")
def home():
    return "Flask is running"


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


if __name__ == "__main__":
    app.run(debug=True)
