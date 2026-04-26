from flask import Flask, request, jsonify

import joblib

import pandas as pd

# Create Object
app = Flask(__name__)

# Load the trained model
model = joblib.load("random_forest_model.pkl")

@app.route("/predict", methods=["POST"])  
def predict():
    """Make a prediction using the trained model."""
    data = request.json

    input_df = pd.DataFrame([
        {"total_bill": data["total_bill"],
        "sex": data["sex"],
        "smoker": data["smoker"],
        "day": data["day"],
        "time": data["time"],
        "size": data["size"]}
    ])

    prediction = model.predict(input_df)[0]
    return jsonify({"prediction": prediction})

if __name__ == "__main__":
    app.run(debug=True)