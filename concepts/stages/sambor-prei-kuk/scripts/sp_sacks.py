"""The raiders' hemp sacks, drawn pixel by pixel: full bags lying on one another, each round and heavy, lit from
the upper left, its folds drawn in from the tied ends and gone blue-teal where it turns away. The two frames that
break (`sprites/lake/sambor-prei-kuk-breakables.png`) and the heap that only lies about (`dress/rd-sacks.png`).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_sacks.py     lays those three in place, nothing else
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_basket import FOOT, INK, TALL, WIDE, grounded
from sp_dress_kit import grounded as stood, save, trimmed
from sp_edge import eased
from sp_sack_bag import laid, put, upright

RICE = np.array([(236, 222, 180), (206, 182, 134), (150, 124, 92)], float)
SHEET = art.GAME / 'sprites/lake/sambor-prei-kuk-breakables.png'
FIRST = 6


def whole():
    values = np.zeros((TALL, WIDE, 4))
    laid(values, (23, FOOT - 10, 18, 11))
    laid(values, (6, FOOT - 11, 20, 12))
    laid(values, (13, FOOT - 21, 21, 12), 0.8)
    grounded(values, 8, 38)

    return values


def broken():
    values = np.zeros((TALL, WIDE, 4))
    laid(values, (24, FOOT - 9, 18, 10))
    laid(values, (5, FOOT - 7, 20, 8), 1)
    # its side slashed: the rice runs out of it and heaps before the next
    chance = np.random.default_rng(8)
    for x in range(13, 37):
        across = (x - 24) / 12
        high = round(7.4 * (1 - across ** 2) + chance.uniform(-0.6, 0.6))
        for up in range(high):
            shade = across * 0.9 + (0.9 if up == 0 else -0.5 if up >= high - 2 else 0.2) + chance.uniform(-0.3, 0.3)
            put(values, x, FOOT - up, RICE[int(np.clip(round(shade + 0.6), 0, 2))])

        put(values, x, FOOT - max(0, high), INK)

    for x, y in ((9, 0), (38, 0), (41, 1), (43, 0), (39, 2)):
        put(values, x, FOOT - y, RICE[1])

    grounded(values, 7, 41)

    return values


def heap():
    """the raiders' store on the ground: two lying, one thrown over them, one stood against them"""
    values = np.zeros((30, 40, 4))
    laid(values, (18, 17, 18, 11))
    laid(values, (1, 16, 20, 12))
    laid(values, (5, 6, 19, 12), 0.8)
    upright(values, 31, 26)

    return trimmed(as_image(values))


def as_image(values):
    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def frames():
    return [as_image(eased(one, INK)) for one in (whole(), broken())]


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    for step, one in enumerate(frames()):
        sheet.paste(one, ((FIRST + step) * WIDE, 0))
    sheet.save(SHEET, optimize=True)
    save(stood(heap(), 'fo', 'rd-sacks'), 'rd-sacks')
