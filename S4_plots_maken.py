import rasterio
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.colors import ListedColormap, BoundaryNorm

def plot_geotiff(tiff_bestand, output_png=None, kleurvakken=None):

    if kleurvakken is None:
        kleurvakken = [
            (0, 0.10, 'green'),
            (0.10, 0.20, 'orange'),
            (0.20, 0.70, 'red'),
        ]
    with rasterio.open(tiff_bestand) as src:
        img = src.read(1)
        # alles ≤0 en >0.7 wordt transparant
        img = np.where((img <= 0) | (img > 0.7), np.nan, img)
        # boundaries en kleuren uit kleurvakken halen
        bounds = [vak[0] for vak in kleurvakken] + [kleurvakken[-1][1]]
        colors = [vak[2] for vak in kleurvakken]
        cmap = ListedColormap(colors)
        norm = BoundaryNorm(bounds, cmap.N)
        plt.figure(figsize=(8, 6))
        plt.imshow(img, cmap=cmap, norm=norm)
        plt.title(f"Modulaire plot van {tiff_bestand}")
        plt.colorbar(label='Waarde', boundaries=bounds)
        plt.xlabel('X')
        plt.ylabel('Y')
        # Overzicht printen
        print("Kleurvakken overzicht:")
        for vak in kleurvakken:
            print(f"{vak[2]}: {vak[0]} tot {vak[1]}")
        if output_png:
            plt.savefig(output_png)
            print(f"Afbeelding opgeslagen als {output_png}")
        plt.show()

