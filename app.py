# app.py - The waiter that connects the webpage to the brain

from flask import Flask, request, jsonify, send_from_directory
from model import predict_student
import os

app = Flask(__name__)

# Serve the homepage
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# When the form is submitted, predict and send back results
@app.route("/predict", methods=["POST"])
def predict():
    data = request.json                  # get the student data
    result = predict_student(data)       # run the prediction
    return jsonify(result)               # send results back

if __name__ == "__main__":
    print("\n🎓 Student Performance Predictor is running!")
    print("👉 Open http://localhost:5000 in your browser\n")
    app.run(debug=True, port=5000)
