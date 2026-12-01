from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask('motor_app')

MODEL_PATH = os.path.join(os.getcwd(), 'motor_ai_model.pkl')
model = joblib.load(MODEL_PATH)

@app.route('/')
def home():
    return "✅ Motor AI Cloud Server is Running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    temp_c = float(data.get('temp_c', 25.0))
    current_a = float(data.get('current_a', 0.5))
    vib_val = float(data.get('vibration', 0.0))
    
    air_temp = 300.0
    proc_temp = temp_c + 273.15
    torque = current_a * 40.0
    rpm = 1500.0 - (vib_val * 100.0)
    
    temp_diff = proc_temp - air_temp
    power = torque * (rpm * 2 * np.pi / 60)
    
    features = np.array([[air_temp, proc_temp, rpm, torque, temp_diff, power]])
    prediction = model.predict(features)
    pred_val = int(prediction[0])
    
    status = "Abnormal (Alert!)" if pred_val == 1 else "Normal"
    return jsonify({
        "status": status,
        "failure": pred_val
    })
