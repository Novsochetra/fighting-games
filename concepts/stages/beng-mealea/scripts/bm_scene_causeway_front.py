"""The dark plants before the road (`fx/moat-front-<kind>-0..5`): reeds and grass at the foot of the screen, against
the light, and three great lotus leaves with the sun on their rims, few and low, so the fight and the animals are always
over them. They bend in the wind from the water up."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of, pieces, shrunk, snapped, without_specks
from bm_kit_matter import ramp
from bm_scene_causeway_temple import light_of, onto_ramp

FRAMES = 6
DARK = ramp('#0f3034', '#143e40', '#1a4c48', '#24604c', '#3b7a4a', '#76983f')
SWING = (0, 0.7, 1, 0.3, -0.5, -0.7)
MARGIN = 3
# (its width, how many of its rows show over the screen's foot, how far its tip goes)
KINDS = dict(reeds=(30, 44, 2.4), grass=(34, 27, 1.8), short=(24, 17, 1.2), lotus=(58, 16, 0.6))
# the lotus: (from, to, its row, how deep, how high which end of it curls), the farthest one first
LEAVES = ((30, 52, 3, 3, 0), (0, 22, 6, 3, -3), (13, 49, 9, 4, 3))


def dark(picture, width):
    """A plant against the light: shades of one deep green, its rim just caught."""
    small = shrunk(onto(picture, palette_of([picture], 16)), width=width)
    pixels = np.asarray(small).copy()
    solid = pixels[..., 3] > 0
    pixels[..., :3] = onto_ramp(light_of(pixels), DARK, 20, 200)
    pixels[~solid] = 0

    return without_specks(Image.fromarray(pixels), 4)


def lotus():
    """Great leaves lying on the water, from their side as every other pad here: thin, the sun along the far rim, a lip
    that curls up at one end, its reflection under it in broken lines."""
    wide, tall, _ = KINDS['lotus']
    out = np.zeros((tall, wide, 4), np.uint8)
    for left, right, row, deep, lip in LEAVES:
        middle, half = (left + right) / 2, (right - left) / 2
        for x in range(left, right + 1):
            share = (x - middle) / half
            curl = round(max(0, share * np.sign(lip) - 0.72) / 0.28 * abs(lip))
            thick = max(1, round(deep * np.sqrt(max(0, 1 - share ** 2))))
            for down in range(thick):
                tone = (5, 4 if share < 0.35 else 3, 3, 2, 1)[min(4, down + (down > 0 and x % 9 == 4))]
                out[row - curl + down, x] = (*DARK[tone if down < thick - 1 or thick < 3 else 1], 255)

            out[row - curl + thick, x] = (*DARK[0], 255)
            if (x * 5 + row) % 11 > 3 and abs(share) < 0.9:
                out[row + deep + 2, x] = (*DARK[0], 255)

    return Image.fromarray(out)


def plant(kind):
    if kind == 'lotus':
        return lotus()

    reeds, _, rest = [picture for _, picture in pieces(snapped('moat-front'), share=0.002)]
    grass = rest.crop((66, 0, 106, rest.height))
    whole = dict(reeds=reeds, grass=grass, short=grass)[kind]

    return dark(whole, KINDS[kind][0])


def front(kind, frame):
    _, rows, reach = KINDS[kind]
    still = np.asarray(plant(kind))
    rows = min(rows, still.shape[0])
    out = np.zeros((rows, still.shape[1] + MARGIN * 2, 4), np.uint8)
    for y in range(rows):
        bent = (1 - y / rows) ** 1.5
        # a gust climbs the plant: its tip comes last
        swing = SWING[(frame - (y < rows * 0.4)) % FRAMES]
        by = MARGIN + round(swing * reach * bent)
        out[y, by:by + still.shape[1]] = still[y]

    return Image.fromarray(out)
