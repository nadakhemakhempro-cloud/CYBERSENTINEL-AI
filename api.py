
from flask import Flask, request, jsonify
from detector import predict

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict_traffic():

    data = request.get_json(silent=True) or {}

    query = data.get("query", "")

    if not isinstance(query, str) or not query.strip():
        return jsonify({"error": "Query vide ou invalide"}), 400

    prediction = predict(query)

    return jsonify({
        "query": query,
        "prediction": prediction
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
