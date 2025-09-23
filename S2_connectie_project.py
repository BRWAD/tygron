# tygron_api.py
"""
Herbruikbare functies voor Tygron API data ophalen.
"""
import requests
import json
import os

BASE_URL = "https://engine.tygron.com/api"

def load_session_info(path="session_info.json"):
    if os.path.exists(path):
        with open(path, "r") as f:
            info = json.load(f)
            return info.get("SESSION_ID", ""), info.get("API_TOKEN", "")
    return "", ""

def get_areas(session_id, api_token):
    url = f"{BASE_URL}/session/items/areas/?f=JSON&token={api_token}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print("Fout bij ophalen gebieden:", response.status_code, response.text)
        return None

def get_overlays(session_id, api_token):
    url = f"{BASE_URL}/session/items/overlays/?f=JSON&token={api_token}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print("Fout bij ophalen overlays:", response.status_code, response.text)
        return None
