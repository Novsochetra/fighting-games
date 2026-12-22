"""The eight-sided tower over the court, the last screen's focal point, as a layer of its own so it keeps
its own colours: from the painting its near piece is cut from (`tower-octagon.png`), each tier a
clear line, its left side in the sun and its right one in solid blue-teal shade, leaves cut in its
lintel, a lamp burning inside its door.

    moat-tower.png        as wide as the tower, its foot in the near layer's own grass
    moat-tower-late.png   the same, pixel on pixel, in the first of the ravine's hot dust and its lamp out: it shows as the
                          road leaves by the north gate, so the gate's door is the one lit door there. It stays red
                          brick with a side in shade: the road's own light lies over it too (`sunGold`)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_tower.py [late]

`late` makes only the second, from the first as it lies in the game. The near piece waits in ../spare/dress.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sp_art import onto, save
from sp_layers_west_kit import FOLDER, hazed, image, lead, rgba
from sp_layers_west_moat import SKY, undergrowth
from sp_zone_moat_lib import GAME, rgb

SPARE = Path(__file__).resolve().parents[1] / 'spare/dress'
# the near layer's own numbers: where the tower stands along it, and the row its walls stand on
AT, FOOT, NEAR_WIDTH, HEIGHT = 458, 170, 900 + lead(0.45), 216
SUN, COOL = np.array((1.1, 1.0, 0.9)), np.array((0.44, 0.66, 0.82))
# where the sunlit sides end, by row: up the tiers, then down the body past the door's right jamb
TURNS = [(0, 74), (18, 80), (34, 84), (52, 86), (70, 86), (74, 90), (160, 90)]
LINTEL, DOOR = (55, 86, 74, 97), (57, 102, 70, 139)
# its own colours by day and in the dust, held, so what is redrawn in its door changes no other stone of it
TONES = """313939 394041 3a454c 405f69 424d54 44483f 4f5659 5b4b40 6a5a44 6a5f4a 6e524a 7d715b 84584a 998669 9b6655 b09a76
b97858 c2a782 c78966 d4b891 e1895e e1b585 e4a071 ead0a0 ecca9a efe8b5 ffc860"""
LATE_TONES = """3b4646 3f4a4a 434b4f 455052 465357 595345 49575d 6c5848 4f5c62 785d49 596467 7d5c4e 4c6972 86614f 826a4f 946550 8c775d
917a5e a46e58 a97159 be7e5b a58969 c98b66 b59974 b89973 df8c60 c6a47d e19e6f dfaf80 d4b38b e8c192 ead9a7"""
LEAF = ['#6a5a44', '#b08a5e', '#d0aa74', '#ead0a0']


def checked(shape):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]

    return (((xx % 2) * 2 + (yy % 2) * 3) % 4 + 0.5) / 4


# the tiers a Brick Hod stands before on his trestle, by where each ends: how much of their red is left and how much
# of the day's haze lies on them, so his orange load is not lost on them
TIERS = [(34, 0.74, 0.08), (52, 0.74, 0.08), (74, 0.86, 0.04)]
DAY = np.array((214, 200, 168))


def paled(values, past):
    top = 0
    for bottom, red, share in TIERS:
        rows = values[top:bottom, :, :3]
        grey = rows.mean(axis=2, keepdims=True)
        pale = (grey + (rows - grey) * red) * (1 - share) + DAY * share
        rows[:] = np.where(past[top:bottom, :, None], rows, pale)
        top = bottom


def lit(values):
    """two sides of one solid thing, a two pixel dither where it turns"""
    height, width = values.shape[:2]
    rows, turns = zip(*TURNS)
    turn = np.interp(np.arange(height), rows, turns)[:, None]
    past = (np.arange(width)[None] - turn) / 3 + 0.5 > checked((height, width))
    grey = values[..., :3].mean(axis=2, keepdims=True)
    warm = np.clip(grey + (values[..., :3] - grey) * 1.02, 0, 255) * SUN

    # the shade keeps its courses: less colour, all of the drawing
    cool = np.clip(grey + (values[..., :3] - grey) * 0.75, 0, 255) * COOL
    contrast = np.where(past[..., None], cool, (warm - 118) * 1.14 + 116)
    values[..., :3] = np.clip(contrast, 14, 250)
    paled(values, past)

    return values


def leaf_lintel(values):
    """one stem winding along the lintel, bare: small marks in a row read as letters, and two over a bend as a face"""
    left, top, right, bottom = LINTEL
    values[top:bottom, left:right, :3] = rgb(LEAF[1])
    values[top, left:right, :3] = rgb(LEAF[3])
    values[bottom - 1, left:right, :3] = rgb(LEAF[0])
    middle = (top + bottom) // 2
    for x in range(left + 1, right - 1):
        wave = middle + round(1.8 * np.sin((x - left) * 0.72 + 0.6))
        values[wave, x, :3] = rgb(LEAF[3])
        values[wave + 1, x, :3] = rgb(LEAF[0])


# the passage's far side is boarded up: the columns between its boards, and the row a rail's shade lies on
SEAMS, RAIL = (4, 9), 24


def lamplit(values):
    """a passage and not a box: boards in whole tones, dark at the foot, amber round the lamp that hangs in it"""
    left, top, right, bottom = DOOR
    ramp = [rgb(tone) for tone in ('#2a2430', '#4a2a28', '#7a3a20', '#b8642a', '#f0a040')]
    for x in range(left, right):
        board = sum(x - left > seam for seam in SEAMS)
        across = (2, 7, 12)[board] - 7
        for y in range(top, bottom):
            # one tone a board and not one a pixel: the light steps down each of them at its own height
            reach = np.hypot(across * 1.25, (y - top - 13 - (0, 2, -1)[board]) * 0.7)
            step = int(np.clip((20 - reach) / 5, 0, 3)) - (x - left in SEAMS or y - top == RAIL)
            values[y, x, :3] = ramp[max(0, step)]

    values[top:bottom, right - 2:right, :3] = np.minimum(255, values[top:bottom, right - 2:right, :3] * 1.35)
    for dy, tone in enumerate(('#fff0b0', '#ffc860', '#ffb050', '#e08a30')):
        values[top + 10 + dy, 64 - (dy > 1):65 + (dy > 0), :3] = rgb(tone)

    # it hangs on a cord from the lintel
    values[top:top + 9, 64, :3] = rgb(LEAF[0])
    values[top + 14, 62:67, :3] = rgb(LEAF[2])


def court_tower():
    cut = Image.open(SPARE / 'tower-octagon.png').convert('RGBA')
    # its lowest courses stand in the grass
    values = rgba(cut.crop((0, 0, cut.width, 149)))
    values = lit(values)
    leaf_lintel(values)
    lamplit(values)

    tower = image(values)
    haze = hazed(tower, SKY, 0.13, foot=0.08)
    out = Image.new('RGBA', (cut.width, HEIGHT))
    out.alpha_composite(haze, (0, FOOT + 3 - tower.height))

    grass = undergrowth(NEAR_WIDTH, FOOT, seed=17, share=0.16, tall=(7, 17), every=6)
    left = AT + lead(0.45)
    near = Image.new('RGBA', (cut.width, HEIGHT))
    near.alpha_composite(grass.crop((left, 0, left + cut.width, grass.height)), (0, 216 - grass.height))
    out.alpha_composite(near)

    return out


# the dust the ravine blows over it, thicker the lower
DUST, SHADED_DUST = np.array((214, 150, 104)), np.array((128, 152, 156))
DUSTY = (0.12, 0.26)
# its door by day: the lintel's shade over the head of three boards, and one tone a board under it
SHUT = ('#33343c', '#54443f', '#6e5145', '#7d5b49')


def shut(door):
    """the boards that close the passage, unlit: the shade of the lintel comes down each to its own height"""
    tall, wide = door.shape[:2]
    for x in range(wide):
        board = sum(x > seam for seam in SEAMS)
        for y in range(tall):
            step = (y > 4) + (y > (15, 12, 9)[board]) + (board == 0 and y > 19)
            door[y, x, :3] = rgb(SHUT[0 if x in SEAMS or y == RAIL else step])

        door[RAIL - 1, x, :3] = rgb(SHUT[3 if x not in SEAMS else 1])


def in_the_dust(tower):
    values = rgba(tower)
    left, top, right, bottom = DOOR
    down = FOOT + 3 - 149
    shut(values[top + down:bottom + down, left:right])
    # in steps of whole courses, so its colours stay few
    share = np.interp(np.arange(HEIGHT) // 24 * 24, (down, FOOT), DUSTY)[:, None, None]
    cool = values[..., 2:3] > values[..., :1]
    values[..., :3] += (np.where(cool, SHADED_DUST, DUST) - values[..., :3]) * share * (values[..., 3:] > 0)

    return image(values)


def in_tones(picture, tones):
    return onto(picture, np.array([rgb(f'#{tone}') for tone in tones.split()], np.uint8))


if __name__ == '__main__':
    if sys.argv[1:] == ['late']:
        done = Image.open(GAME / 'moat-tower.png').convert('RGBA')
    else:
        done = in_tones(court_tower(), TONES)
        save(done, f'{FOLDER}/moat-tower.png', 32)
    late = in_tones(in_the_dust(done), LATE_TONES)
    save(late, f'{FOLDER}/moat-tower-late.png', 32)
    print('moat-tower', done.size, 'moat-tower-late', late.size)
