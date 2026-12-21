
from flask import Flask, request, jsonify
from detector import predict

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict_traffic():

    data = request.get_json()
    query = data.get("query", "")

    if not query:
        return jsonify({"error": "Query vide"}), 400

    prediction = predict(query)

    return jsonify({
        "query": query,
        "prediction": str(prediction)
    })

if __name__ == "__main__":
    app.run(debug=True)
