from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/api")
def api():
    return jsonify({
        "status": "success",
        "version": "1.0",
        "server_time": datetime.now().strftime("%H:%M:%S"), # Adds HH:MM:SS
        "data": "Hello from the Backend!"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=60001)