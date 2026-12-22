"""The moat's near egret, which takes off when the shell gives way. dress/egret-wade-0..2.png are the wading bird
(`egret-0..2`) in a picture as large as its wings need; egret-off-0.png has them thrown up over the water, and
egret-off-1..4.png beat them, facing right, in the same colours. All stand on the middle of the picture's foot.

    python3 sp_zone_moat_birds.py
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from sp_zone_moat_lib import GAME, rgb, stored

SIZE = (42, 38)
LIGHT, CREAM, SHADE, DEEP, EDGE = '#fdfbe4', '#f4edcb', '#c3d2bd', '#8fb5a8', '#1f5473'
BILL, BILL_LOW, LEG = '#e9a02c', '#b2521c', '#2a1620'

# the near wing's outline from its shoulder, beat by beat: up, half down, down, half up; then the far one's
NEAR = [
    [(23, 21), (16, 21), (10, 12), (6, 3), (11, 4), (17, 9), (22, 15)],
    [(23, 21), (15, 22), (7, 17), (1, 12), (8, 12), (16, 14), (22, 17)],
    [(23, 21), (15, 22), (10, 28), (7, 35), (13, 32), (19, 27), (23, 23)],
    [(23, 21), (15, 22), (8, 23), (2, 25), (7, 20), (15, 18), (22, 18)],
]
FAR = [
    [(22, 19), (26, 20), (29, 12), (29, 4), (25, 8), (22, 14)],
    [(22, 19), (26, 20), (31, 14), (34, 8), (28, 10), (23, 15)],
    [(22, 21), (26, 21), (29, 26), (29, 31), (25, 28), (22, 24)],
    [(22, 19), (26, 20), (32, 19), (36, 16), (29, 15), (23, 16)],
]


def layer(points):
    image = Image.new('L', SIZE, 0)
    ImageDraw.Draw(image).polygon(points, fill=255)

    return np.asarray(image) > 0


def lay(out, mask, tone):
    out[mask] = (*rgb(tone), 255)


def wing(out, points, tones):
    """light along its leading edge, its long feathers in shade, their tips parted"""
    light, body, feathers = tones
    mask = layer(points)
    depth = ndimage.distance_transform_edt(mask)
    xx, yy = np.meshgrid(np.arange(SIZE[0]), np.arange(SIZE[1]))

    lay(out, mask, body)
    lead = mask & ~np.roll(mask, 1, 0)
    lay(out, mask & (depth < 2.2) & np.roll(mask, 2, 0) & ~np.roll(mask, -2, 0), feathers)
    lay(out, lead, light)

    trailing = mask & ~np.roll(mask, -1, 0) & ~lead
    lay(out, mask & (depth < 6) & ((xx + yy) % 4 == 0) & np.roll(trailing, -2, 0), feathers)
    out[trailing & (xx % 4 == 1)] = 0


def flying(beat):
    out = np.zeros((SIZE[1], SIZE[0], 4), np.uint8)
    canvas = Image.fromarray(out, 'RGBA')
    draw = ImageDraw.Draw(canvas)
    draw.line([(15, 23), (8, 25), (4, 25)], fill=LEG)
    draw.line([(15, 24), (9, 26), (5, 27)], fill=LEG)

    out = np.asarray(canvas).copy()
    wing(out, FAR[beat], (SHADE, DEEP, DEEP))
    body = layer([(13, 23), (17, 20), (25, 19), (30, 20), (31, 22), (27, 25), (19, 26), (14, 25)])
    lay(out, body, CREAM)
    lay(out, body & ~np.roll(body, 1, 0), LIGHT)
    lay(out, body & ~(np.roll(body, -1, 0) & np.roll(body, -2, 0)), DEEP)

    head(out, (29, 16))
    wing(out, NEAR[beat], (LIGHT, CREAM, SHADE))

    return edged(out)


def head(out, at):
    """drawn back on its folded neck, as it flies"""
    x, y = at
    for dy, row in enumerate(('.ccc.....', 'cclcboo..', 'cccckoooo', '.ccss....', 'ccs......', 'ccs......')):
        for dx, mark in enumerate(row):
            tone = {'c': CREAM, 'l': LIGHT, 's': DEEP, 'b': BILL, 'o': BILL, 'k': LEG}.get(mark)
            if tone:
                out[y + dy, x + dx] = (*rgb(tone), 255)

    out[y + 2, x + 6:x + 9, :3] = rgb(BILL_LOW)


def leaping():
    """its legs still in the water, its neck out and both wings up"""
    canvas = Image.new('RGBA', SIZE)
    draw = ImageDraw.Draw(canvas)
    draw.line([(19, 29), (17, 33), (18, 37)], fill=LEG)
    draw.line([(21, 29), (22, 33), (20, 37)], fill=LEG)

    out = np.asarray(canvas).copy()
    wing(out, [(x + 1, y + 5) for x, y in FAR[0]], (SHADE, DEEP, DEEP))

    body = layer([(12, 30), (15, 27), (22, 23), (27, 22), (28, 25), (24, 29), (17, 31)])
    lay(out, body, CREAM)
    lay(out, body & ~np.roll(body, 1, 0), LIGHT)
    lay(out, body & ~(np.roll(body, -1, 0) & np.roll(body, -2, 0)), DEEP)

    neck = layer([(25, 24), (27, 18), (29, 15), (31, 16), (30, 20), (28, 25)])
    lay(out, neck, CREAM)
    head(out, (29, 12))
    wing(out, [(x + 1, y + 5) for x, y in NEAR[0]], (LIGHT, CREAM, SHADE))

    return edged(out)


def wading(index):
    bird = Image.open(GAME / 'dress' / f'egret-{index}.png').convert('RGBA')
    canvas = Image.new('RGBA', SIZE)
    canvas.paste(bird, ((SIZE[0] - bird.width) // 2, SIZE[1] - bird.height))

    return canvas


def edged(out):
    """the wading bird's thin blue line, on its shaded side only"""
    solid = out[..., 3] > 0
    pale = solid & (out[..., 1] > 150)
    rim = ~solid & (np.roll(np.roll(pale, 1, 0), 1, 1) | np.roll(pale, 1, 0))
    rim[0] = rim[:, 0] = False
    out[rim] = (*rgb(EDGE), 255)

    return out


if __name__ == '__main__':
    for INDEX in range(3):
        stored(wading(INDEX), GAME / 'dress' / f'egret-wade-{INDEX}.png')
    for INDEX, PICTURE in enumerate([leaping(), *(flying(beat) for beat in range(4))]):
        stored(Image.fromarray(PICTURE, 'RGBA'), GAME / 'dress' / f'egret-off-{INDEX}.png')
