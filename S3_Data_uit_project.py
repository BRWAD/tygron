# get_tygron_data.py

from S2_connectie_project import load_session_info, get_areas, get_overlays

def layers(session_id, api_token):
    overlays = get_overlays(session_id, api_token)
    if not overlays:
        print("Geen overlays gevonden.")
        return
    print("\n--- Overlays (layers) ---")
    for idx, ov in enumerate(overlays):
        print(f"{idx+1}: ID: {ov['id']}, Naam: {ov['name']}, Type: {ov.get('overlayType','')}")
    keuze = input("\nSelecteer een layer nummer: ")
    try:
        keuze_idx = int(keuze) - 1
        if 0 <= keuze_idx < len(overlays):
            gekozen = overlays[keuze_idx]
            print("\nGekozen layer details:")
            for k, v in gekozen.items():
                print(f"{k}: {v}")
        else:
            print("Ongeldige keuze.")
    except ValueError:
        print("Ongeldige invoer.")

def main():
    SESSION_ID, API_TOKEN = load_session_info()
    if not SESSION_ID or not API_TOKEN:
        print("Geen geldige sessie gevonden. Draai eerst tygronscript.py!")
        return
    print("--- Gebieden (areas) ---")
    areas = get_areas(SESSION_ID, API_TOKEN)
    if areas:
        print(f"Aantal gebieden: {len(areas)}")
        for area in areas:
            print(f"ID: {area['id']}, Naam: {area['name']}")
    layers(SESSION_ID, API_TOKEN)

if __name__ == "__main__":
    main()
