"""The guano tub over the island's fighting floor: it sways on a frayed rope and lets grains fall, so one sees
that a blow brings it down. Also the rope cut, and the tub alone. The game stands the first two on the road,
the tub's foot 40 over it.

    python pb_zone_deep_tub.py             # writes dress/dp-tub-sway-0 to 7, dp-tub-torn, dp-tub-fall
"""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_zone_deep_lay import blank, lay
from pb_zone_deep_tones import luminance, pictured
from pb_zone_deep_wood import IRON, WOOD, rope

# from the fighting floor up to the roof over it
DROP, FOOT, WIDE = 112, 40, 61
# the ropes meet at the hook this many rows over the tub's rim
RIG = 37
FRAMES = 8
SWING = 2.6


def tub():
    values = np.asarray(Image.open(BACKDROPS / 'dress/dp-hung-tub.png').convert('RGBA')).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    step = np.digitize(luminance(values), (30, 48, 70, 92, 116, 142, 170))
    values[..., :3] = np.where((red > blue + 6)[..., None], WOOD[step], IRON[np.maximum(0, step - 1)])
    values[values[..., 3] < 128] = 0

    return values


def slung(height):
    """The tub on its two ropes, the right one worn half through a hand under the hook."""
    out, body = blank(WIDE, height), tub()
    middle = WIDE // 2
    lay(out, body[body.shape[0] - height:], middle - body.shape[1] // 2, 0)
    for dx, row, tone in ((7, 14, 7), (9, 13, 6), (10, 12, 5), (10, 16, 7), (12, 15, 6), (6, 18, 6), (5, 19, 5),
                          (8, 20, 7), (7, 21, 6), (12, 19, 6), (13, 18, 5)):
        out[row, middle + dx] = [*WOOD[tone], 255]

    return out


def swung(picture, lean):
    """Every row a little further aside than the one over it, whole pixels only."""
    out = np.zeros_like(picture)
    for row in range(picture.shape[0]):
        out[row] = np.roll(picture[row], round(lean * row / picture.shape[0]), axis=0)

    return out


def grains(out, frame):
    """What sifts out of it on the way to the floor, thin near the ground."""
    for number, (x, start) in enumerate(((20, 0), (31, 13), (39, 26), (27, 33), (35, 6), (24, 20), (42, 9))):
        row = (start + frame * FOOT // FRAMES) % FOOT
        if row < 30 or number % 2:
            out[DROP - FOOT + row:DROP - FOOT + row + 2, x] = [*WOOD[7 if number % 2 else 6], 255]

    return out


def main():
    hanging = slung(DROP - FOOT)
    for frame in range(FRAMES):
        out = blank(WIDE, DROP)
        lay(out, swung(hanging, SWING * np.sin(2 * np.pi * frame / FRAMES)), 0, 0)
        save(pictured(grains(out, frame)), f'dress/dp-tub-sway-{frame}.png')

    still = blank(WIDE, DROP)
    lay(still, hanging, 0, 0)
    save(pictured(still), 'dress/dp-tub-sway.png')

    torn = blank(WIDE, DROP)
    lay(torn, rope(26), WIDE // 2 - 1, 0)
    for dx, row in ((-2, 26), (-1, 27), (1, 28), (3, 26), (0, 25)):
        torn[row, WIDE // 2 + dx] = [*WOOD[6], 255]
    save(pictured(torn), 'dress/dp-tub-torn.png')
    save(pictured(tub()[RIG:]), 'dress/dp-tub-fall.png')


if __name__ == '__main__':
    main()
