"""Sand ramps for the beach's walked steps, cut from the beach kit's own cells, so an 8 px riser
reads as a slope of sand and not a box.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 kr_ramps.py <game folder>

writes dress/ramp-up.png (rising to the right) and dress/ramp-down.png, 16 x 8 each, and the
gully's sides, ramp-down-24 (24 x 24) and ramp-up-32 (32 x 32): the kit's top lip along the slope
and its fill under it.
"""
import sys
from pathlib import Path

from PIL import Image

GAME = Path(sys.argv[1])
KIT = GAME / 'assets/backdrops/koh-rong/kit-kr-beach.png'
OUT = GAME / 'assets/backdrops/koh-rong/dress'
LIP = 1


def ramp(rising, W=16, H=8):
    kit = Image.open(KIT).convert('RGBA')
    top = kit.crop((16, 0, 32, 16))
    fill = kit.crop((16, 16, 32, 32))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for x in range(W):
        share = (x + 1) / W if rising else (W - x) / W
        height = max(1, round(share * H))
        for row in range(height):
            y = H - 1 - row
            depth = height - 1 - row
            # one lit row along the slope, then the sand's own strata (round 3: a pale wedge)
            source = top.getpixel((x % 16, 1)) if depth < LIP else fill.getpixel((x % 16, (depth * 3 + 4) % 16))
            out.putpixel((x, y), source[:3] + (255,))
    return out


OUT.mkdir(parents=True, exist_ok=True)
ramp(True).save(OUT / 'ramp-up.png')
ramp(False).save(OUT / 'ramp-down.png')
ramp(False, 24, 24).save(OUT / 'ramp-down-24.png')
ramp(True, 32, 32).save(OUT / 'ramp-up-32.png')
print(OUT)
