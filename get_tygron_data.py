# get_tygron_data.py
from tygron_api import load_session_info, get_areas, get_overlays

def main():
    """
    Voorbeeldscript om data uit een Tygron sessie te halen via tygron_api.py.
    """
    session_id, api_token = load_session_info()
    print(f"Session ID: {session_id}")
    print(f"API Token: {api_token}")
    areas = get_areas(session_id, api_token)
    print("Areas:", areas)
    overlays = get_overlays(session_id, api_token)
    print("Overlays:", overlays)

if __name__ == "__main__":
    main()


def main():
    session_id, api_token = load_session_info()
    print(f"Session ID: {session_id}")
    print(f"API Token: {api_token}")
    areas = get_areas(session_id, api_token)
    print("Areas:", areas)
    overlays = get_overlays(session_id, api_token)
    print("Overlays:", overlays)


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    SESSION_ID, API_TOKEN = load_session_info()
    if not SESSION_ID or not API_TOKEN:
        print("Geen geldige sessie gevonden. Draai eerst tygronscript.py!")
    else:
        print("--- Gebieden (areas) ---")
        areas = get_areas(SESSION_ID, API_TOKEN)
        if areas:
            print(f"Aantal gebieden: {len(areas)}")
            for area in areas:
                print(f"ID: {area['id']}, Naam: {area['name']}")
        print("\n--- Overlays (layers) ---")
        overlays = get_overlays(SESSION_ID, API_TOKEN)
        if overlays:
            print(f"Aantal overlays: {len(overlays)}")
            for ov in overlays:
                print(f"ID: {ov['id']}, Naam: {ov['name']}, Type: {ov.get('overlayType','')}")
