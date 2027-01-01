"""The great slab over the buried machine as it leans under the Signal Tyrant: its painting turned a little, both ways and
twice as far, and each turn through Pixelize in the slab's own colours. Written to `dress/plat-slab-*.png`; prints the row
of its surface for each, for the backdrop's `decks` (`walk`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_slab.py
"""
import numpy as np
from PIL import Image

from platform_pieces import NEAR, PLATFORM, largest_of
from sd_art import BACKDROPS, CACHE, trimmed
from sd_one_sheet import pixelized

# its low end is so far down, as the fight's rules have it (sim/bosses/signal-tyrant/slab.js)
DROPS = {1: 5, 2: 10}
WIDE, SURFACE = 96, 4


def inks_of(picture):
    values = np.asarray(picture)
    seen = np.unique(values[values[..., 3] > 0][:, :3], axis=0)
    path = CACHE / 'plat-slab.hex'
    path.write_text('\n'.join('%02x%02x%02x' % tuple(colour) for colour in seen))

    return path


def turned(piece, angle):
    picture, (width, _) = piece
    scale = width / picture.width
    lying = trimmed(picture.rotate(angle, Image.Resampling.NEAREST, expand=True))

    return lying, (round(lying.width * scale), round(lying.height * scale))


if __name__ == '__main__':
    flat = Image.open(BACKDROPS / 'dress/plat-slab.png').convert('RGBA')
    file, box, scale, tone = NEAR['slab']
    piece = largest_of(Image.open(PLATFORM / f'{file}.png'), box, scale, tone)
    # the left end goes down when it turns against the clock
    turns = [(side, lean, way * np.degrees(np.arctan2(DROPS[lean], WIDE)))
             for side, way in (('left', 1), ('right', -1)) for lean in DROPS]
    done = pixelized('plat-slab-turned', [turned(piece, angle) for *_, angle in turns], inks_of(flat))
    for (side, lean, _), picture in zip(turns, done):
        picture = trimmed(picture)
        picture.save(BACKDROPS / f'dress/plat-slab-{side}-{lean}.png', optimize=True)
        walk = round(picture.height / 2 - (flat.height / 2 - SURFACE) + -(-DROPS[lean] // 2))
        print(side, lean, picture.size, 'walk', walk)
