from flask import Flask, jsonify, request
from inventory import inventory
from api import fetch_product
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Inventory API"})
if __name__ == "__main__":
    app.run(debug=True)
