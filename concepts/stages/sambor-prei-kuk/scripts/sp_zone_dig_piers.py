"""The Dig's bare piers and the course of laterite over them, laid by sp_zone_dig_masonry.py.

hoist_pier, heap_pier   the brick piers of the zone's middle layer, by the hoist and by the landing heap, whole from their
                        foot to as far over the zone's top as its rides go (sp_zone_dig_layers.py, sp_ride_wells.py)
block_pier              its two of laterite
footing_pier            a pier the temple stands on, as the fall passes it (sp_ride_diggings.py)
laterite                what lies on those piers (sp_ride_fall.py)

Run for a look at all of them: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_piers.py <out.png>
"""
import sys
from functools import lru_cache

import numpy as np
from PIL import Image

from sp_zone_dig_masonry import Bond, Masonry, outlined
from sp_zone_dig_vines import vine

FAR = ['#121a20', '#1b2125', '#262324', '#322722', '#413026', '#523c2d', '#674c37', '#7f6148', '#97775a']
WARM = ['#18242b', '#28302f', '#42302d', '#5c3b32', '#754b3a', '#8c5f46', '#a47755', '#bd926a', '#d2ae84']
EARTHEN = ['#121b21', '#20272b', '#362a2b', '#472f2d', '#573831', '#694539', '#7d5645', '#936b56', '#a98369']
FAR_EARTHEN = ['#10181e', '#171d22', '#211e20', '#2b2222', '#372824', '#453128', '#563e32', '#6a4f3f']
PALE = [(150, 154, 132), (104, 112, 98), (56, 70, 70)]
# a root in the open day, which would bleach a pale one to a bolt of lightning
BARK = [(74, 70, 56), (52, 54, 48), (30, 38, 40)]

# rows of a middle pier that show in the zone, over the steps of its foot
SHOWN = 180
# rows over them: as far up as the hoist's way goes on (sp_ride_hoist.low_way), and the fall's landing
OVER = 252
# the far beam goes in behind it there: no brick is gone from that length of its edge
BEAM = [(OVER + 54, OVER + 76)]


def far_pier(wide, light, seed, streaks, left=5):
    pier = Masonry(Bond(5, (8, 13), FAR, light, seed=seed), (OVER + SHOWN, wide + 6))
    pier.worn(0.05)
    pier.stained(streaks)
    pier.toothed('left', left, BEAM)
    pier.toothed('right', 4, BEAM)

    return outlined(pier.picture())


@lru_cache(maxsize=None)
def hoist_pier():
    """Day comes down to the right of it: its left side is the cool one."""
    light = [(0, 0.12), (0.1, 0.2), (0.2, 0.44), (0.6, 0.6), (0.86, 0.52), (1, 0.34)]
    streaks = [(18, 40, 4, 90), (40, 150, 3, 70), (26, 262, 5, 60), (12, 330, 3, 50), (44, 300, 3, 80)]
    values = far_pier(50, light, 43, streaks)
    vine(values, [(38, 150), (33, 190), (37, 236), (31, 280), (34, 322)], BARK, 3, 4)
    vine(values, [(33, 196), (24, 226), (20, 268)], BARK, 2, 5)
    vine(values, [(14, 0), (18, 40), (13, 84), (16, 120)], BARK, 2, 7)

    return values


@lru_cache(maxsize=None)
def heap_pier():
    light = [(0, 0.3), (0.12, 0.56), (0.5, 0.52), (0.8, 0.3), (1, 0.1)]
    streaks = [(10, 210, 4, 80), (28, 280, 4, 70), (20, 350, 3, 50)]
    # the great root stands against its left side
    values = far_pier(40, light, 47, streaks, 1)
    vine(values, [(30, 170), (34, 230), (29, 262), (32, 300)], PALE, 2, 9)

    return values


@lru_cache(maxsize=None)
def block_pier(wide, seed):
    """One of great laterite blocks, its corners knocked off."""
    light = [(0, 0.5), (0.12, 0.62), (0.5, 0.48), (0.8, 0.3), (1, 0.14)]
    pier = Masonry(Bond(13, (15, 25), FAR_EARTHEN, light, 0.5, 0.07, seed, 2), (SHOWN, wide + 6))
    pier.worn(0.04)
    pier.stained([(8, 20, 5, 60), (wide - 12, 70, 4, 70)])
    for side in ('left', 'right'):
        pier.toothed(side, 4, [(48, 78)])

    return outlined(pier.picture())


def footing_pier(wide, height, seed):
    """Lit on its upper left, cool to the right, the facing gone from it in places, a fig's roots over it, on two steps
    of laterite that lie out from it."""
    light = [(0, 0.72), (0.1, 0.68), (0.45, 0.54), (0.75, 0.34), (1, 0.14)]
    tall = height - 26
    body = Masonry(Bond(7, (12, 19), WARM, light, 0.6, seed=seed), (tall, wide + 8))
    body.worn(0.09)
    body.stained([(wide // 3, 8, 5, 60), (wide * 2 // 3, tall // 3, 4, 70), (8, tall // 2, 3, 50)])
    body.toothed('left', 4)
    body.toothed('right', 6)
    face = outlined(body.picture())
    rng = np.random.default_rng(seed)
    first = int(rng.integers(wide // 2, wide))
    vine(face, [(first, 0), (first - 8, 30), (first - 3, 66), (first - 14, 104), (first - 10, 140)], PALE, 3, seed)
    vine(face, [(first - 6, 34), (first - 18, 58), (first - 21, 92)], PALE, 2, seed + 1)

    out = np.zeros((height, wide + 32, 4))
    for reach, top in ((6, tall), (0, tall + 13)):
        step = Masonry(Bond(13, (17, 27), EARTHEN, light, 0.5, 0.06, seed + reach, 2), (13, wide + 32 - 2 * reach))
        step.toothed('right', 3)
        out[top:top + 13, reach:reach + step.width] = outlined(step.picture())

    out[:tall, 12:12 + face.shape[1]] = np.where(face[..., 3:] > 0, face, out[:tall, 12:12 + face.shape[1]])
    # it stands on them: their tops lie in its shade to the right
    out[tall:tall + 2, 14 + wide // 2:14 + wide + 8, :3] *= 0.55

    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8), 'RGBA')


def laterite(width, height, seed):
    """Great blocks full of pores, whole at its top; the last course and a half has gone in pieces."""
    wall = Masonry(Bond(18, (22, 38), EARTHEN, [(0, 0.44), (0.45, 0.62), (1, 0.42)], 0.5, 0.07, seed, 2), (height, width))
    wall.worn(0.05)
    for number, top, left, right in wall.bricks:
        if number < 2 and wall.random.random() < (0.62, 0.24)[number]:
            wall.solid[max(0, top):top + 18, left:right] = False

    values = wall.picture()
    solid = values[..., 3] > 0
    under = solid & ~np.pad(solid, ((0, 2), (0, 0)))[2:]
    under[-2:] = False
    values[under, :3] *= 0.5

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def main():
    pieces = [Image.fromarray(np.clip(one(), 0, 255).round().astype(np.uint8), 'RGBA') for one in (hoist_pier, heap_pier)]
    pieces += [footing_pier(60, 202, 3), footing_pier(30, 142, 5), laterite(300, 104, 9)]
    sheet = Image.new('RGBA', (sum(piece.width + 10 for piece in pieces), OVER + SHOWN), (44, 52, 56, 255))
    x = 0
    for piece in pieces:
        sheet.alpha_composite(piece, (x, sheet.height - piece.height))
        x += piece.width + 10

    sheet.resize((sheet.width * 3, sheet.height * 3), 0).save(sys.argv[1])


if __name__ == '__main__':
    main()
