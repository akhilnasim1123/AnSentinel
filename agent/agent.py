import psutil
import requests
import time

API_URL = "http://127.0.0.1:8000/api/metrics/"
SERVER_TOKEN = "asjdh8723hjasdh8723"

while True:
    data = {
        "token": SERVER_TOKEN,
        "cpu": psutil.cpu_percent(),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
    }

    try:
        response = requests.post(API_URL, json=data)
        print("Sent:", data, "Status:", response.status_code)
    except Exception as e:
        print("Error:", e)

    time.sleep(5)
