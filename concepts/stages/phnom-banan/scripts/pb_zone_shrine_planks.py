"""The planks of the cliff path, in the lake's three frames: whole, cracked and shaking, and coming
down. The raiders' plank sheet without its loose sticks: what holds these stays in the rock."""
import numpy as np
from PIL import Image, ImageDraw

from pb_art import GAME
from pb_zone_shrine_wood import binding, dot

LAKE = GAME / 'sprites/lake'
FRAME = 66
STICKS = [
    (0, [(8, 16), (24, 16), (24, 87), (8, 87)]), (0, [(48, 16), (64, 16), (64, 87), (48, 87)]),
    (1, [(6, 18), (22, 18), (22, 87), (6, 87)]), (1, [(48, 16), (64, 16), (64, 87), (48, 87)]),
    (2, [(15, 28), (20, 26), (35, 44), (30, 50)]), (2, [(54, 30), (62, 30), (62, 55), (54, 55)]),
]
CRACKS = [(11, 8), (12, 9), (12, 10), (13, 11), (12, 12), (31, 8), (30, 9), (30, 10), (29, 11), (30, 12), (31, 13), (54, 9), (55, 10), (54, 11), (53, 12)]
SPLINTERS = [(12, 14, 'lit'), (12, 15, 'mid'), (30, 15, 'lit'), (29, 16, 'mid'), (29, 17, 'deep'), (54, 14, 'lit')]


def bare():
    sheet = Image.open(LAKE / 'pb-planks.png').convert('RGBA')
    gone = Image.new('L', sheet.size)
    for frame, corners in STICKS:
        ImageDraw.Draw(gone).polygon([(x + frame * FRAME, y) for x, y in corners], fill=255)

    values = np.asarray(sheet).copy()
    values[np.asarray(gone) > 0] = 0

    return values


def planks():
    out = bare()
    for x in (5, 57):
        binding(out, x, 12, 4, 5)

    for x, y in CRACKS:
        dot(out, FRAME + x, y, 'edge')

    for x, y, ink in SPLINTERS:
        dot(out, FRAME + x, y, ink)

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    planks().save(LAKE / 'pb-cliff-planks.png', optimize=True)
