from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Waitress Web App!"})

@app.route('/api/data')
def get_data():
    return jsonify({"data": "This is some sample data."})