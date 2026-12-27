from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import os


application = Flask(__name__)
app = application

scaler = StandardScaler()

ridge_model = pickle.load(open('models/ridge.pkl', 'rb'))
StandardScaler = pickle.load(open('models/scaler.pkl', 'rb'))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST", "GET"])
def predict():

    if request.method == "POST":

        Temperature = float(request.form.get('Temperature'))
        RH = float(request.form.get('RH'))
        Ws = float(request.form.get('Ws'))
        Rain = float(request.form.get('Rain'))
        FFMC = float(request.form.get('FFMC'))
        DMC = float(request.form.get('DMC'))
        ISI = float(request.form.get('ISI'))
        Classes = float(request.form.get('Classes'))
        Region = float(request.form.get('Region'))

        new_data_scaled = StandardScaler.transform([[
            Temperature, RH, Ws, Rain, FFMC,
            DMC, ISI, Classes, Region
        ]])

        result = ridge_model.predict(new_data_scaled)[0]

        data = {
            "Temperature": Temperature,
            "RH": RH,
            "Ws": Ws,
            "Rain": Rain,
            "FFMC": FFMC,
            "DMC": DMC,
            "ISI": ISI,
            "Classes": "Fire" if Classes == 0 else "Not Fire",
            "Region": "Northeast of Algeria" if Region == 0
                      else "Sidi Bel-Abbes",
            "FWI": round(float(result), 2)
        }

        return render_template("home.html", data=data)

    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
