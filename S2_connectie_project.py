from tygronsdk import TygronSession

def get_timeframe_count(laag_id, api_token):
    """
    Geeft het aantal timeframes van een overlay terug.
    """
    url = f"https://engine.tygron.com/api/session/overlay.timeframes?id={laag_id}&token={api_token}"
    response = requests.get(url)
    if response.status_code == 200:
        try:
            timeframes = response.json()
            return len(timeframes)
        except Exception as e:
            print(f"Fout bij parsen van timeframes JSON: {e}")
            return 0
    else:
        print(f"Fout bij ophalen timeframes: {response.status_code} {response.text}")
        return 0
def download_geotiff_simple(laag_id, api_token, bestandsnaam, timeframe=0):
    """
    Download een GeoTIFF van een overlay naar de downloads map.
    """
    url = f"https://engine.tygron.com/api/session/overlay.geotiff?id={laag_id}&timeframe={timeframe}&token={api_token}"
    print(f"Download URL: {url}")
    response = requests.get(url)
    print(f"Response status: {response.status_code}")
    if response.status_code == 200:
        with open(bestandsnaam, "wb") as f:
            f.write(response.content)
        print(f"TIFF-bestand opgeslagen als {bestandsnaam}")
        return True
    else:
        print(f"Fout bij downloaden TIFF: {response.status_code} {response.text}")
        return False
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

