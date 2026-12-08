# the Lower Tiers' far tier pushed further toward the sky's blue, so the paving reads as
# the lightest band. It always starts from the round-2 picture (kept as
# out/tiers-far.round2.png the first time), so running it again changes nothing.
import shutil
import sys
from pathlib import Path

from PIL import Image

ASSETS = Path(sys.argv[1])
SKY = (110, 160, 196)
SHARE = 0.2

far = ASSETS / 'tiers-far.png'
kept = Path(__file__).resolve().parent.parent / 'out' / 'tiers-far.round2.png'
if not kept.exists():
    shutil.copy(far, kept)

image = Image.open(kept).convert('RGBA')
pixels = image.load()
for y in range(image.height):
    for x in range(image.width):
        red, green, blue, alpha = pixels[x, y]
        if alpha:
            pixels[x, y] = tuple(round(own + (sky - own) * SHARE) for own, sky in zip((red, green, blue), SKY)) + (alpha,)

image.save(far)
