from flask import Flask, jsonify, render_template
from analysis.stats import Stats
from utils.controller import MonitorController

app = Flask(__name__)
stats = Stats()

@app.route("/")
def index():
    return render_template("dashboard.html")

@app.route("/stats")
def get_stats():
    return jsonify(stats.summary())

@app.route("/status")
def status():
    return {"monitoring": MonitorController.is_active()}

def run_dashboard():
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
