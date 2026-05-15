from flask import Flask, request, jsonify, render_template
import numpy as np
import joblib

# Load model
model = joblib.load("model.pkl")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/predict")
def predict_page():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    required_fields = [
        "age",
        "glucose_level",
        "blood_pressure",
        "bmi",
        "previous_admissions",
    ]

    missing = [field for field in required_fields if field not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    features = np.array([[
        data["age"],
        data["glucose_level"],
        data["blood_pressure"],
        data["bmi"],
        data["previous_admissions"],
    ]])

    prediction = model.predict(features)[0]
    probability = float(model.predict_proba(features)[0][1])

    return jsonify({
        "prediction": int(prediction),
        "risk_probability": round(probability, 2),
        "message": "High Risk" if probability > 0.5 else "Low Risk",
    })

if __name__ == "__main__":
    app.run(debug=True)
