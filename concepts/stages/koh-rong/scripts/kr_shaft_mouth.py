"""The lamp lift's shaft mouth in the lighthouse yard: the top of the ride's own shaft picture,
the columns the lift sinks through, so the lift goes down inside the shaft from the ride's first
tick and the ride's shaft carries straight on from it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 kr_shaft_mouth.py <game folder>
"""
import sys
from pathlib import Path

from PIL import Image

GAME = Path(sys.argv[1])
ROOT = GAME / 'assets/backdrops/koh-rong'
# the lift stands on screen columns 272..352 as its ride starts; a little rock either side
LEFT, RIGHT, ROWS = 256, 368, 216

# the wall's breaks show the dark rock behind them here too, as they do on the ride
shaft = Image.open(ROOT / 'shaft-back.png').convert('RGBA')
shaft.alpha_composite(Image.open(ROOT / 'shaft-rock.png').convert('RGBA'))
mouth = shaft.crop((LEFT, 0, RIGHT, ROWS))
# its rim darkens into the yard's rock, so it reads as a hole cut in the ground
for x in range(mouth.width):
    for y in range(4):
        r, g, b, a = mouth.getpixel((x, y))
        mouth.putpixel((x, y), (r // 3, g // 3, b // 3, a))
mouth.save(ROOT / 'dress/shaft-mouth.png')
print(ROOT / 'dress/shaft-mouth.png', mouth.size)
