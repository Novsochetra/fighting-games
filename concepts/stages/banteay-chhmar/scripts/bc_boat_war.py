"""The heroes' stone war boat, out of the gallery wall: a flame-crested serpent at her prow, its curled
tail astern, sixteen shields with their rowers along her side, the far gunwale's carved rail behind the
deck, and her cracks, which glow. `HULL` says where everything is, in the sprite's own pixels.
"""
import numpy as np
from PIL import Image

from bc_boat_tools import (Canvas, GLOW, MOSS, RUST, STONE, painted, rgba, save_boat, speckle, stone_of)

# the sprite: deck row `top`, the walked deck from column `left` for `deck` columns
HULL = {'left': 30, 'deck': 192, 'top': 64, 'width': 264, 'height': 86}
CELL = 12
# the oar ports along her side (render/scene/bc-boats/oars.js has the same)
PORTS = {'count': 7, 'first': 16, 'apart': 27, 'row': 9}
# which shield each of the sixteen cells carries, so no two neighbours and no run of them match
SHIELDS = [0, 1, 0, 2, 3, 0, 1, 4, 0, 2, 0, 3, 1, 0, 4, 2]
HEADS = [0, 1, 0, 0, 2, 1, 0, 2, 1, 0, 0, 1, 2, 0, 1, 0]
CRACKS = [[(52, 3), (54, 6), (53, 9), (56, 12)], [(118, 1), (116, 4), (119, 7), (118, 11), (121, 13)],
          [(176, 5), (179, 8), (177, 11)], [(231, 2), (229, -4), (233, -9), (231, -16)],
          [(16, 0), (13, -5), (15, -10)]]


def rail(source):
    """The far gunwale's rail from the painting, a step darker so that a fighter reads over it."""
    part = stone_of(source.crop((58, 38, 58 + CELL * 4, 47)), rust_keeps=False, shift=-1)

    return part


def cell(source, index):
    """One shield and its rower, as the painting has them, carved anew by the cell's own design."""
    part = Canvas(CELL, 20)
    part.paste(stone_of(source.crop((48, 46, 48 + CELL, 66)), rust_keeps=False), 0, 0)
    shield(part, SHIELDS[index])
    head(part, HEADS[index])

    return part.image()


def shield(part, design):
    dark, mid, light = STONE[2], STONE[5], STONE[8]
    if design == 1:
        for x, y in [(5, 9), (3, 11), (7, 11), (5, 13)]:
            part.rect(x, y, 2, 1, dark)
        part.rect(5, 11, 2, 1, light)
    if design == 2:
        part.rows(3, 8, ['.dddd.', 'd....d', 'd.ll.d', 'd.lm.d', 'd....d', '.dddd.'],
                  {'d': dark, 'l': light, 'm': mid})
    if design == 3:
        part.rows(6, 6, ['...dd', '..dd.', '.d...', 'd....', '.d...', '.d...'], {'d': STONE[1]})
    if design == 4:
        speckle(part, 1, 6, 8, 7, MOSS, 71, 0.55)


def head(part, kind):
    if kind == 1:
        # turned to look astern
        part.pixels[0:5] = part.pixels[0:5, ::-1].copy()
    if kind == 2:
        part.rect(5, 0, 2, 1, STONE[9])
        part.rect(4, 1, 4, 1, STONE[6])


def mid(source):
    part = Canvas(HULL['deck'], 20)
    for index in range(16):
        part.paste(cell(source, index), index * CELL, 0)

    return part.image()


def body():
    plain, crested = painted('warboat'), painted('warboat-b')
    canvas = Canvas(HULL['width'], HULL['height'])
    left, top = HULL['left'], HULL['top']
    gunwale = rail(plain)
    for x in range(left, left + HULL['deck'], gunwale.width):
        canvas.paste(gunwale.crop((0, 0, min(gunwale.width, left + HULL['deck'] - x), 9)), x, top - 9)

    # the tail and the neck overlap the deck's ends a little, behind the fighters
    canvas.paste(stone_of(crested.crop((0, 0, 33, 84))), 0, top - 62)
    canvas.paste(mid(plain), left, top + 2)
    neck = np.asarray(crested.crop((195, 0, 234, 84))).copy()
    neck[:60, :10] = 0
    canvas.paste(stone_of(Image.fromarray(neck)), left + HULL['deck'] - 1, top - 62)
    wet_foot(canvas)
    deck_lip(canvas)
    weather(canvas)
    canvas.outline(STONE[0])

    return canvas.image()


def wet_foot(canvas):
    """Under the rowers' heads the hull is wet and in shade, three steps down, behind one clean
    moulding: a calm dark field for the pale oars to work against, a port over each oar's head."""
    left, top, deck = HULL['left'], HULL['top'], HULL['deck']
    foot = canvas.pixels[top + 12:]
    for step in range(1, len(STONE)):
        foot[(foot[..., :3] == rgba(STONE[step])[:3]).all(axis=2) & (foot[..., 3] > 0)] = rgba(STONE[max(1, step - 3)])
    canvas.rect(left, top + 12, deck, 1, STONE[7])
    canvas.rect(left, top + 13, deck, 1, STONE[2])
    for index in range(PORTS['count']):
        x, y = left + PORTS['first'] + index * PORTS['apart'], top + PORTS['row']
        canvas.rows(x - 4, y - 4, ['..hhhh..', '.hkkkkh.', 'hkkkkkkf', 'gkkkkkkf', '.gkkkkf.', '..ffff..'],
                    {'h': STONE[8], 'g': STONE[6], 'f': STONE[4], 'k': STONE[0]})


def deck_lip(canvas):
    """The walked edge: one bright line along the deck, chipped here and there, and its shade."""
    left, top, deck = HULL['left'], HULL['top'], HULL['deck']
    canvas.rect(left, top, deck, 1, STONE[9])
    canvas.rect(left, top + 1, deck, 1, STONE[7])
    canvas.rect(left, top + 2, deck, 1, STONE[3])
    for x, long in [(9, 3), (44, 2), (61, 5), (104, 2), (139, 4), (171, 2)]:
        canvas.rect(left + x, top, long, 1, STONE[6])

def weather(canvas):
    top = HULL['top']
    for x, y, width, height, seed in [(34, top + 6, 26, 10, 3), (150, top + 9, 22, 9, 9), (236, top - 30, 14, 20, 4),
                                      (8, top - 8, 12, 14, 8)]:
        speckle(canvas, x, y, width, height, RUST[1:3], seed, 0.22)
    for x, y, width, height, seed in [(96, top + 9, 18, 9, 5), (2, top - 26, 12, 10, 6), (228, top + 4, 16, 12, 2),
                                      (188, top - 9, 30, 5, 7)]:
        speckle(canvas, x, y, width, height, MOSS[1:], seed, 0.3)
    for crack in CRACKS:
        for start, end in zip(crack, crack[1:]):
            canvas.line((start[0], start[1] + top), (end[0], end[1] + top), STONE[1])


def glow():
    """Only what gives light, on the hull's own pixels: the cracks and the serpent's eye."""
    canvas = Canvas(HULL['width'], HULL['height'])
    top = HULL['top']
    for crack in CRACKS:
        for start, end in zip(crack, crack[1:]):
            canvas.line((start[0], start[1] + top), (end[0], end[1] + top), GLOW[1])
        canvas.dot(crack[1][0], crack[1][1] + top, GLOW[2])
    eye_x, eye_y = eye()
    canvas.rect(eye_x, eye_y, 2, 2, GLOW[2])
    canvas.dot(eye_x, eye_y, GLOW[3])

    return canvas.image()


def eye():
    """The crested serpent's eye, where the painting has its darkest spot inside the head."""
    return HULL['left'] + HULL['deck'] - 1 + 27, HULL['top'] - 62 + 29


def paint_war_boat():
    return save_boat(body(), 'bc-warboat.png'), save_boat(glow(), 'bc-warboat-glow.png')
