"""What the wind and the heat stir in the Ravine, frame by frame: the dust devil on its bed, and the tall dry
grass leaning and coming back. The sand that runs off its rims is in `sp_zone_ravine_sand.py`.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_layers_west_kit import image, rgba, toned, turned
from sp_zone_ravine_growth import tufts
from sp_zone_ravine_sand import sand_fall

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
SAND = np.array([(255, 230, 160), (244, 192, 106), (216, 150, 78)], float)
DEVIL = 20
# how far the grass leans in each of its frames, at its tips
LEANS = (0, 1, 2, 3)


def devil_row(values, row, foot, look):
    """One row of the funnel, `row` over its foot: a thread there, wide and thin at its top, the sand going
    round it as a lit band that is lost behind it."""
    turn, x, tall, strength = look
    rise = row / tall
    wide = round(3 + rise ** 1.5 * 15)
    middle = x + (0.6 + rise * 3.4) * np.sin(turn - row * 0.24) + rise * 5
    band = np.cos(turn * 2 - row * 0.42)
    for i in range(wide):
        across = 2 * i / max(1, wide - 1) - 1
        lit = abs(across - band) < 0.42 and np.sin(turn * 2 - row * 0.42) > -0.2
        shade = SAND[0] if lit else SAND[1] if across < 0.3 else SAND[2]
        solid = (1 if lit else 0.9 - 0.2 * rise) * strength * min(1, (1 - rise) * 5)
        at = round(middle + i - wide / 2)
        # it frays: grains missing along both its sides, more of them the higher
        frayed = abs(across) > 0.55 and (row * 7 + i * 5 + round(turn * 3)) % 9 < 2 + 4 * rise
        if 0 <= at < values.shape[1] and solid > 0.08 and not frayed:
            values[foot - row, at] = (*shade, round(255 * solid))


def dust_devil():
    """It grows from the ground up, walks a little way with the wind, and comes off the ground as it dies."""
    made = []
    for frame in range(DEVIL):
        values = np.zeros((56, 72, 4), float)
        tall = 50 * min(1, (frame + 2) / 7)
        lifted = max(0, frame - (DEVIL - 6)) * 7
        strength = min(1, (frame + 1) / 4, (DEVIL - frame) / 6)
        x, foot = 18 + frame * 1.6, 53
        for row in range(lifted, int(tall)):
            devil_row(values, row, foot, (frame * 1.15, x, tall, strength))

        for i in range(0 if lifted else 9):
            side, reach = (-1 if i % 2 else 1), 3 + (frame + i * 2) % 7
            at = round(x + side * reach)
            values[foot - i % 3:foot + 1, at:at + 2] = (*SAND[i % 2], round(190 * strength))

        made.append(image(values))

    # and then nothing
    made.append(image(np.zeros((56, 72, 4), float)))

    return made


def swaying(picture):
    whole = rgba(picture)
    height, width = whole.shape[:2]
    made = []
    for lean in LEANS:
        out = np.zeros((height, width + 6, 4), float)
        for y in range(height):
            over = round(lean * ((height - 1 - y) / height) ** 1.5 * 1.3)
            out[y, 1 + over:1 + over + width] = whole[y]

        made.append(image(out))

    return made


FALLS = {24: 3, 32: 4, 40: 5}


def build():
    falls = {f'ra-sand-{tall}': sand_fall(tall, seed) for tall, seed in FALLS.items()}
    painted = {name: Image.open(DRESS / f'{name}.png') for name in ('ra-grass', 'ra-thorn', 'ra-thorn-low')}
    others = {'ra-grass-b': turned(painted['ra-grass']), 'ra-thorn-low-b': turned(painted['ra-thorn-low']), **tufts()}
    # one that stands beside the bridge's pale post, and never outshines it
    others['ra-grass-dun'] = toned(turned(others['ra-grass-tall']), 0.72, 0.8)
    grass = {f'{name}-sway': swaying(one) for name, one in {**painted, **others}.items()}

    return {f'{name}-{i}': one for name, frames in {**falls, **grass, 'ra-devil': dust_devil()}.items() for i, one in enumerate(frames)}
