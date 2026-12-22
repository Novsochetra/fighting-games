"""The cross brace of the raiders' trestle: the painter lost one of its four arms in flat dark, so both boards are laid
again between the posts, grey and grained as the posts are, lit along their upper edge. Called by sp_decks.py.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_decks_brace.py     rebuilds the two trestles, no other deck
"""
import math

import numpy as np
from PIL import Image

LIT, PALE, GREY, COOL, SHADE = (147, 130, 102), (129, 117, 96), (84, 91, 81), (67, 68, 69), (53, 43, 31)
# down a board's face, from its upper edge to the line under it; the one behind stands a tone darker
NEAR = [LIT, PALE, PALE, GREY, PALE, GREY, COOL, SHADE]
FAR = [PALE, GREY, GREY, COOL, GREY, COOL, COOL, SHADE]
# the row under the beam, the posts' width and where the right one starts, from the picture's right side
UNDER, POST, RIGHT_POST = 12, 8, 12


def put(values, x, y, colour):
    if 0 <= y < values.shape[0]:
        values[y, x] = (*colour, 255)


def board(values, span, rows, tones):
    """one board from post to post; its grain runs with it, and breaks off here and there"""
    left, right = span
    for x in range(left, right):
        share = (x - left) / (right - 1 - left)
        top = round(rows[0] + (rows[1] - rows[0]) * share) - 4
        for i, tone in enumerate(tones):
            grain = math.sin(x * 0.7 + i * 2.6) > 0.62 and 0 < i < len(tones) - 1
            put(values, x, top + i, tones[min(i + 1, len(tones) - 2)] if grain else tone)


def shadow(values, span, rows):
    """what the near board throws on the far one, just under where they cross"""
    middle = sum(span) // 2
    for x in range(middle - 2, middle + 7):
        for y in range(rows[0], rows[1]):
            if values[y, x, 3] and tuple(values[y, x, :3]) != SHADE:
                values[y, x, :3] = COOL


def braced(image):
    values = np.asarray(image.convert('RGBA')).copy()
    height, width = values.shape[:2]
    span = (POST + 2, width - RIGHT_POST)

    # its right post was lost in the same dark under the beam
    upper = values[21:21 + 9, width - RIGHT_POST:width - 3].copy()
    values[UNDER:, span[0]:span[1]] = 0
    values[UNDER:UNDER + 9, width - RIGHT_POST:width - 3] = upper
    values[UNDER:UNDER + 2, width - RIGHT_POST:width - 3] = (*SHADE, 255)
    red = (values[..., 0] > values[..., 1] + 36) & (values[..., 3] > 0) & (values[..., 0] < 130)
    values[red, :3] = SHADE
    far = values.copy()

    board(values, span, (16, 36), FAR)
    shadow(values, span, (20, 34))
    board(values, span, (36, 16), NEAR)

    # the beam's shade lies on their heads
    for x in range(*span):
        for y in range(UNDER, UNDER + 2):
            if values[y, x, 3] and not far[y, x, 3]:
                values[y, x, :3] = COOL

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    from sp_decks import LEGGED, legged
    from sp_zone_forest_ink import saved

    for name in ('sp-trestle-48', 'sp-trestle-64'):
        saved(np.asarray(legged(*LEGGED[name])), f'decks/{name}.png')
