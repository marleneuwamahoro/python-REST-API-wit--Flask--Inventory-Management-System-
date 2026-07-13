from flask import Flask, jsonify, request
from server.inventory import inventory
from server.api import fetch_product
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
@app.route("/inventory/<int:id>", methods=["GET"])
def get_item(id):
    item = next((i for i in inventory if i["id"] == id), None)

    if item:
        return jsonify(item), 200

    return jsonify({"message": "Item not found"}), 404
@app.route("/inventory/<int:id>", methods=["PATCH"])
def update_item(id):

    data = request.get_json()

    item = next((i for i in inventory if i["id"] == id), None)

    if not item:
        return jsonify({"message": "Not found"}), 404

    if "price" in data:
        item["price"] = data["price"]

    if "stock" in data:
        item["stock"] = data["stock"]

    return jsonify(item), 200

@app.route("/inventory/<int:id>", methods=["DELETE"])
def delete_item(id):

    item = next((i for i in inventory if i["id"] == id), None)

    if not item:
        return jsonify({"message": "Not found"}), 404

    inventory.remove(item)

    return jsonify({"message": "Deleted"}), 200

@app.route("/search/<barcode>")
def search(barcode):

    product = fetch_product(barcode)

    return jsonify(product)
if __name__ == "__main__":
    app.run(debug=True)
