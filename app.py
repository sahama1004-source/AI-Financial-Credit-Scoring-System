
from flask import Flask, render_template, request
import joblib
import numpy as np
import os

app = Flask(__name__)

model = joblib.load("models/xgboost_model.pkl")
scaler = joblib.load("models/scaler.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = [
            float(request.form["RevolvingUtilizationOfUnsecuredLines"]),
            float(request.form["age"]),
            float(request.form["NumberOfTime30-59DaysPastDueNotWorse"]),
            float(request.form["DebtRatio"]),
            float(request.form["MonthlyIncome"]),
            float(request.form["NumberOfOpenCreditLinesAndLoans"]),
            float(request.form["NumberOfTimes90DaysLate"]),
            float(request.form["NumberRealEstateLoansOrLines"]),
            float(request.form["NumberOfTime60-89DaysPastDueNotWorse"]),
            float(request.form["NumberOfDependents"])
        ]

        input_data = np.array(features).reshape(1, -1)
        scaled_data = scaler.transform(input_data)
        prediction = model.predict(scaled_data)[0]
        probability = model.predict_proba(scaled_data)[0][1] * 100

        if prediction == 1:
            result = "High Credit Default Risk"
        else:
            result = "Low Credit Default Risk"

        return render_template(
            "index.html",
            prediction=result,
            probability=round(probability, 2)
        )

    except Exception as e:
        return render_template("index.html", error=str(e))

if __name__ == "__main__":
    app.run(debug=True)
