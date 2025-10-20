from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory inventory: product_id -> quantity
inventory = {
    "product_1": 10,
    "product_2": 5
}

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route("/inventory/<product_id>", methods=["GET"])
def check_stock(product_id):
    quantity = inventory.get(product_id)
    if quantity is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"product_id": product_id, "quantity": quantity})

@app.route("/inventory/<product_id>", methods=["POST"])
def update_stock(product_id):
    data = request.json
    quantity = data.get("quantity")
    if quantity is None:
        return jsonify({"error": "Quantity required"}), 400
    inventory[product_id] = quantity
    return jsonify({"product_id": product_id, "quantity": quantity})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)