# the midday shadows and contact shadows made to read at a glance in the game. Reads the
# designer's cuts in out/dress/ and writes stronger copies into the game's dress folder, so it can
# run again at any time.
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / 'out' / 'dress'
GAME = Path(sys.argv[1])
BOOST = {'shade': 1.45, 'contact': 1.35}

for kind, factor in BOOST.items():
    for source in sorted(OUT.glob(f'{kind}-*.png')):
        image = Image.open(source).convert('RGBA')
        pixels = image.load()
        for y in range(image.height):
            for x in range(image.width):
                r, g, b, a = pixels[x, y]
                pixels[x, y] = (r, g, b, min(255, round(a * factor)))
        image.save(GAME / source.name)
