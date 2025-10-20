from flask import Flask, jsonify, request
import requests
import os

app = Flask(__name__)

INVENTORY_HOST = os.getenv("INVENTORY_HOST", "inventory_service")
INVENTORY_PORT = os.getenv("INVENTORY_PORT", "5001")

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    # Check stock from Inventory Service
    inventory_url = f"http://{INVENTORY_HOST}:{INVENTORY_PORT}/inventory/{product_id}"
    res = requests.get(inventory_url)
    if res.status_code != 200:
        return jsonify({"error": "Product not found"}), 404

    stock = res.json().get("quantity", 0)
    if stock < quantity:
        return jsonify({"error": "Insufficient stock"}), 400

    # Update stock
    update_res = requests.post(inventory_url, json={"quantity": stock - quantity})
    if update_res.status_code != 200:
        return jsonify({"error": "Failed to update stock"}), 500

    return jsonify({"message": f"Order placed for {quantity} of {product_id}"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)