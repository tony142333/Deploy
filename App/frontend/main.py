from flask import Flask
import requests

app = Flask(__name__)

BACKEND_URL = "http://127.0.0.1:60001/api"

@app.route("/")
def home():
    backend_time = "N/A"
    try:
        response = requests.get(BACKEND_URL, timeout=1)
        if response.status_code == 200:
            data = response.json()
            backend_time = data['server_time']
    except:
        backend_time = "Connection Error"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta http-equiv="refresh" content="1">
        <title>Blue-Green Deploy Project</title>
    </head>
    <body style="background-color:blue; color:white; font-family:sans-serif; display:flex; justify-content:center; align-items:center; height:100vh; margin:0;">
        <div style="border:5px solid white; padding:50px; text-align:center; min-width: 400px;">
            <h1>Frontend: BLUE VERSION</h1>
            <hr style="border: 1px solid white;">
            <h2>Backend Time: <span style="font-family: monospace; font-size: 1.5em;">{backend_time}</span></h2>
            <p>Status: Monitoring Backend on Port 60001...</p>
        </div>
    </body>
    </html>
    """, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=60000)