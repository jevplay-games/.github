"""Draw the profile's masthead and nine game tiles into profile/assets/play/.

    python3 -m pip install pillow numpy
    python3 profile/assets/play/src/build.py

Everything is drawn in code on a small pixel grid, then enlarged by whole pixels. pix.py is the
canvas, jev.py holds Jev and shared pieces, hero.py the masthead, tiles.py the nine scenes.
Titles use Inter Bold and VT323 from ../../src/fonts. Made with Pillow 13.0.0 and NumPy 2.5.3.

hero.png  424 x 123 art pixels at 6x = 2544 x 738 (3x of 848 x 246 CSS px)
tiles     137 x  65 art pixels at 8x = 1096 x 520 (4x of 274 x 130 CSS px)
"""
from pathlib import Path

import hero
import tiles

OUT = Path(__file__).resolve().parent.parent


def save(img, name):
    img.save(OUT / name, optimize=True)
    print(f"{name:20} {img.width} x {img.height}  {(OUT / name).stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    save(hero.render(6), "hero.png")
    for name, title, ground, scene in tiles.SCENES:
        save(tiles.tile(title, ground, scene, 8), f"{name}.png")
