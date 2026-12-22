"""The fig root that bursts up through the Fig Ruin's floor (`sprites/fx/spRootStrike.png`), drawn: a
knotted root of the ruin's own warm grey with an olive shade, lit from the upper left, heaving the paving
off itself, then up through it in a spray of broken slabs and dust, curling over at its tip, and down.
At the fighters' pixels (two to a road pixel), each frame standing on the strip's foot row with its
trunk on the anchor. (The painting `sp-root-strike` came out as a twisted horn and is not used.)

    python3 sp_zone_fig_root.py [--look]
"""
import math
import os
import sys

import numpy as np
from PIL import Image

import sp_art as art

FRAME = (56, 104)
FOOT = 100
AXIS = 28
# rise, burst, full height held while it strikes, and back down: 8 frames of 4 ticks
ORDER = [0, 1, 2, 3, 3, 3, 2, 0]
OUT = art.GAME / 'sprites/fx/spRootStrike.png'

EDGE = (34, 38, 36)
ROOT = [(58, 62, 44), (88, 90, 56), (124, 120, 86), (164, 156, 122), (200, 192, 154), (226, 218, 180)]
PAVE = [(214, 192, 152), (180, 162, 112), (140, 140, 86), (98, 100, 64)]
DUST = [(236, 220, 178), (196, 186, 150)]
# how tall it stands at each stage, and how far its broken slabs have flown
HEIGHTS = [12, 40, 82, 86]
LIGHT = np.array((-0.62, -0.78))


class Canvas:
    def __init__(self):
        self.shade = np.full((FRAME[1], FRAME[0]), np.nan)
        self.near = np.full((FRAME[1], FRAME[0]), np.inf)
        self.colour = np.zeros((FRAME[1], FRAME[0], 4), np.uint8)

    def stamp(self, x, y, radius, streak=0.0):
        # a round section of root: lit on its upper left, darker as it turns away
        for py in range(int(y - radius) - 1, int(y + radius) + 2):
            for px in range(int(x - radius) - 1, int(x + radius) + 2):
                dx, dy = px + 0.5 - x, py + 0.5 - y
                if 0 <= py < FRAME[1] and 0 <= px < FRAME[0] and dx * dx + dy * dy <= radius * radius:
                    lit = 0.52 + 0.8 * float(np.dot(LIGHT, (dx / radius, dy / radius * 0.3)))
                    lit -= streak if abs(dx / radius - 0.35) < 0.14 or abs(dx / radius + 0.3) < 0.1 else 0
                    # each pixel shaded by the section whose axis it lies nearest, so the round holds
                    if abs(dy) < self.near[py, px]:
                        self.near[py, px] = abs(dy)
                        self.shade[py, px] = lit

    def chip(self, x, y, wide, high):
        for py in range(y, y + high):
            for px in range(x, x + wide):
                tone = 0 if py == y else 1 if px < x + wide - 1 else 3
                self.dot(px, py, PAVE[tone if py < y + high - 1 else 2])

    def dot(self, x, y, colour):
        if 0 <= y < FRAME[1] and 0 <= x < FRAME[0]:
            self.colour[y, x] = (*colour, 255)

    def picture(self):
        out = self.colour.copy()
        root = ~np.isnan(self.shade)
        steps = np.clip((np.nan_to_num(self.shade) * len(ROOT)).astype(int), 0, len(ROOT) - 1)
        out[root] = [(*ROOT[step], 255) for step in steps[root]]
        solid = out[..., 3] > 0

        rim = np.zeros_like(solid)
        rim[1:] |= ~solid[1:] & solid[:-1]
        rim[:-1] |= ~solid[:-1] & solid[1:]
        rim[:, 1:] |= ~solid[:, 1:] & solid[:, :-1]
        rim[:, :-1] |= ~solid[:, :-1] & solid[:, 1:]
        out[rim] = (*EDGE, 255)

        return Image.fromarray(out, 'RGBA')


def limb(canvas, points, radii, streak=0.0):
    for (x0, y0), (x1, y1), (r0, r1) in zip(points, points[1:], zip(radii, radii[1:])):
        steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * 2))
        for i in range(steps):
            t = i / steps
            canvas.stamp(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r0 + (r1 - r0) * t, streak)


def trunk(canvas, height):
    # it bends as it comes up, swells at two knots, and curls over at its tip
    count = max(3, height // 6)
    points, radii = [], []
    for i in range(count + 1):
        t = i / count
        bend = 5 * math.sin(t * 2.6) - 3 * t
        points.append((AXIS + bend + (6 * t ** 3 if height > 60 else 0), FOOT - height * t))
        knots = 1.8 * math.exp(-((t - 0.32) / 0.07) ** 2) + 1.4 * math.exp(-((t - 0.63) / 0.06) ** 2)
        radii.append(max(1.6, 5.5 * (1 - t) ** 0.45 + 2.4 + knots * (height > 30)))

    limb(canvas, points, radii, streak=0.3)
    if height > 60:
        tip = points[-1]
        hook = [tip, (tip[0] + 4, tip[1] - 3), (tip[0] + 8, tip[1] - 1), (tip[0] + 9, tip[1] + 4)]
        limb(canvas, hook, [2.4, 2.2, 1.8, 1.2], streak=0.2)
        for at, reach, lift in ((count // 2, 10, 9), (count // 3, -9, 6)):
            root = points[at]
            limb(canvas, [root, (root[0] + reach * 0.6, root[1] - lift), (root[0] + reach, root[1] - lift + 3)], [2.6, 1.6, 0.9])


def buttresses(canvas, spread):
    for side, reach, rise in ((-1, 1.0, 6), (1, 0.85, 5), (-1, 0.55, 3), (1, 0.45, 2)):
        foot = (AXIS + side * spread * reach, FOOT)
        limb(canvas, [(AXIS + side * 3, FOOT - rise), (AXIS + side * spread * reach * 0.6, FOOT - 2), foot], [3.4, 2.4, 1.0])


def slabs(canvas, stage):
    # the paving it heaves: lifted off it, then thrown, then lying broken either side
    lifts = [[(14, 92, 8, 3), (34, 93, 9, 3)], [(6, 62, 6, 3), (40, 54, 5, 3), (18, 74, 4, 2), (44, 80, 6, 3)],
             [(2, 90, 6, 3), (46, 92, 6, 3), (40, 70, 4, 2)], [(4, 96, 7, 3), (45, 96, 6, 3)]][stage]
    for x, y, wide, high in lifts:
        canvas.chip(x, y, wide, high)

    for x, y in ([(10, 96), (44, 95), (20, 90)] if stage < 2 else [(12, 97), (40, 97)]):
        canvas.dot(x, y, DUST[0])
        canvas.dot(x + 1, y, DUST[1])
        canvas.dot(x, y - 1, DUST[1])


def stage(index):
    canvas = Canvas()
    buttresses(canvas, 10 + index * 3)
    trunk(canvas, HEIGHTS[index])
    picture = canvas.picture()
    front = Canvas()
    slabs(front, index)
    picture.alpha_composite(Image.fromarray(front.colour, 'RGBA'))

    return picture


def strip():
    frames = Image.new('RGBA', (FRAME[0] * len(ORDER), FRAME[1]))
    stages = [stage(index) for index in range(4)]
    for slot, index in enumerate(ORDER):
        frames.alpha_composite(stages[index], (slot * FRAME[0], 0))

    return frames


def main():
    frames = strip()
    if os.environ.get('LOOK'):
        look = Image.new('RGBA', frames.size, (60, 70, 74, 255))
        look.alpha_composite(frames)
        look.resize((frames.width * 3, frames.height * 3), Image.Resampling.NEAREST).save(os.environ['LOOK'])

    if '--look' not in sys.argv:
        frames.save(OUT, optimize=True)

    print(OUT if '--look' not in sys.argv else 'looked', frames.size)


if __name__ == '__main__':
    main()
