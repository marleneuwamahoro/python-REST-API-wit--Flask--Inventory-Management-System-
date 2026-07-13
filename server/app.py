from flask import Flask, jsonify, request
from inventory import inventory
from api import fetch_product
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Inventory API"})

@app.route("/inventory", methods=["GET"])
def get_inventory():

    return jsonify(inventory), 200

@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data["product_name"],
        "brand": data["brand"],
        "price": data["price"],
        "stock": data["stock"],
        "barcode": data["barcode"]
    }

    inventory.append(new_item)

    return jsonify(new_item), 201


if __name__ == "__main__":
    app.run(debug=True)
