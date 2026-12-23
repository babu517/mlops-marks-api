from flask import Flask, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

classes = ["setosa", "versicolor", "virginica"]

@app.route("/")
def home():
    return {"message": "Iris ML API is running!"}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    features = np.array(data["features"]).reshape(1, -1)
    pred = model.predict(features)[0]
    return {"prediction": classes[pred]}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
