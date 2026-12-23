"""The water buffalo that wallows in the moat: she breathes, flicks an ear, and now and then sinks till
only her back, eyes and horns are left. Drawn whole to her chest and cut off by the water."""
import numpy as np
from PIL import Image

from bm_inks import BARK, IRON, LOTUS, WATER
from bm_life_buffalo_rows import BODY, EARS, HEAD, HORN
from bm_life_grid import grid, key, parted, placed, ringed

GREEN = (IRON[1] + 2 * WATER['moat'][2]) / 3
INKS = key(**{
    '0': IRON[0], '1': IRON[1], '2': IRON[2], '3': IRON[3], '4': IRON[4], 'h': BARK[3], 'H': BARK[4], 'j': GREEN, 'm': BARK[1],
    'A': LOTUS[1], 'B': LOTUS[2], 'C': LOTUS[3], 'D': LOTUS[4], 'e': LOTUS[4], 'w': WATER['moat'][6], 'v': WATER['moat'][5],
    'u': WATER['moat'][3],
})
FRAME = (56, 26)
# the row of her picture where the water starts
WATERLINE = 22


def drawn(text):
    return grid(text, INKS)


def skull(ear):
    """Her head, the far horn behind it in shade, the ear and the near horn over it, each with its line."""
    shaded = grid(HORN, {**INKS, 'D': INKS['B'], 'C': INKS['A'], 'B': INKS['A'], 'A': INKS['m']})
    head = ringed(placed((34, 27), [(shaded, 5, 2), (drawn(HEAD), 9, 8)]), INKS['0'], INKS['1'])
    head = parted(head, drawn(EARS[ear]), (7, 14), INKS['0'])
    horn = ringed(drawn(HORN), INKS['0'], INKS['m'])

    return placed((36, 29), [(head, 0, 0), (horn, 0, 2)])


def risen(breath, ear, head_down=0):
    """The dry beast: her back a row higher as she breathes in, her head on its own height."""
    body = placed((56, 32), [(ringed(drawn(BODY), INKS['0'], INKS['1']), 0, 8 - breath)])

    return placed((56, 32), [(body, 0, 0), (skull(ear), 21, -2 + head_down)])


def ripples(pixels, turn):
    """The water that parts round her: short strokes close to her hide that bow down under her chest and
    her chin, a second, looser row under them, and nothing near the picture's sides."""
    left, right = 4, FRAME[0] - 4
    for x in range(left, right):
        bow = round(1.2 * np.sin(np.pi * np.clip((x - 24) / 30, 0, 1)))
        near_end = min(x - left, right - 1 - x)
        stroke = (x + 2 * turn) % 23
        if stroke in (6, 7, 15, 16, 17, 22) or (near_end < 5 and stroke % 2):
            continue

        pixels[WATERLINE + bow, x] = (*INKS['w' if near_end > 7 and stroke not in (5, 8, 14, 18) else 'v'], 255)
        if (x - 3 * turn) % 17 < 6 and near_end > 8:
            pixels[WATERLINE + bow + 2, x] = (*INKS['u'], 255)


def in_water(beast, sunk, turn):
    """Cut off at the water, `sunk` rows deeper than she lies, with the ripple she makes."""
    pixels = np.zeros((FRAME[1], FRAME[0], 4), np.uint8)
    shown = np.asarray(beast)[:WATERLINE + 1 - sunk]
    pixels[sunk:WATERLINE + 1, :min(FRAME[0], shown.shape[1])] = shown[:, :FRAME[0]]
    ripples(pixels, turn)

    return Image.fromarray(pixels)


def pictures():
    """0, 1 breathing out and in; 2, 3 an ear; 4 to 6 sinking, her nose last to go under."""
    lying = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 2, 0, 0), (0, 0, 0, 3), (0, 0, 0, 6), (0, 2, -1, 9)]

    return {'buffalo': [in_water(risen(breath, ear, head), sunk, i) for i, (breath, ear, head, sunk) in enumerate(lying)]}
