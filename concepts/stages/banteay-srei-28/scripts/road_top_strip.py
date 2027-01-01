"""Sets the two painted rows of road slabs end to end, for the tile maker's long top (`ground/road-top-strip.png`)."""
from pathlib import Path

import numpy as np
from PIL import Image

GROUND = Path(__file__).resolve().parents[1] / 'chatgpt/ground'
MAGENTA = (255, 0, 255)
EDGE = 40
# the tile maker shrinks a block painted whole but takes a long top as it is, and keeps 15 pixels of it: this fits the slabs
# and the clay under them in there
BLOCK_SCALE = 0.6

sheet = Image.open(GROUND / 'road-top-2.png').convert('RGB')
pixels = np.asarray(sheet).astype(int)
solid = ~((pixels[..., 0] > pixels[..., 1] + 90) & (pixels[..., 2] > pixels[..., 1] + 90))
full = np.nonzero(solid.mean(1) > 0.5)[0]
gap = np.nonzero(np.diff(full) > 40)[0][0]
feet = (full[gap], full[-1])

rows = [sheet.crop((0, foot - 150, sheet.width, foot + EDGE)) for foot in feet]
strip = Image.new('RGB', (sheet.width * 2, rows[0].height), MAGENTA)
for i, row in enumerate(rows):
    strip.paste(row, (i * sheet.width, 0))

size = tuple(round(side * BLOCK_SCALE) for side in strip.size)
strip = strip.resize(size, Image.Resampling.BOX)
strip.save(GROUND / 'road-top-strip.png')
print(strip.size, feet)
