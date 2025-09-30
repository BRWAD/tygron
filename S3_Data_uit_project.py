import os
from S2_connectie_project import load_session_info, get_overlays, download_geotiff_simple, get_timeframe_count
from S4_plots_maken import plot_geotiff

# print alle lagen 
if __name__ == "__main__":
	SESSION_ID, API_TOKEN = load_session_info()
	overlays = get_overlays(SESSION_ID, API_TOKEN)
	print("--- Overzicht van alle lagen ---")
	if overlays:
		for ov in overlays:
			print(f"ID: {ov['id']}, Naam: {ov['name']}, Type: {ov.get('overlayType','')}")
	else:
		print("Geen overlays gevonden.")
	
# lagen selecteren:

laag_id = 42  # Vervang door het gewenste laag ID


tf_count = get_timeframe_count(laag_id, API_TOKEN)
print(f"Aantal timeframes voor laag {laag_id}: {tf_count}")



# laag downloaden
download_dir = "downloads"
os.makedirs(download_dir, exist_ok=True)
bestandsnaam = os.path.join(download_dir, f"laag_{laag_id}.tif")
#download_geotiff_simple(laag_id, API_TOKEN, bestandsnaam, timeframe=0)

# laag plotten 
#plot_geotiff(bestandsnaam, output_png=os.path.join(download_dir, f"laag_{laag_id}_plot.png"))