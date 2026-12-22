"""The trunk nearest the eye where the ride starts, whose boughs hang over the first screen (raft-boughs): dark teal bark
with the sun along its left side, its roots gripping the bank's stones and its foot run off the bottom of the screen. The two
the scenes change behind are trees of other shapes: sp_zone_raft_forked.py and sp_zone_raft_strangler.py.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_trunks.py
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import finished, image
from sp_zone_raft_near import crown
from sp_zone_raft_plants import sedge
from sp_zone_raft_trunk_growth import fern, stub

HEIGHT = 216
# the bank's walk row: the roots leave the trunk here and come down over its lip
WALK = 184
BARK = [(12, 28, 36), (18, 40, 48), (28, 54, 60), (44, 74, 74), (84, 104, 86), (170, 164, 112)]
MOSS = [(52, 72, 48), (84, 100, 56), (122, 130, 72)]
SHADOW = (14, 26, 34)
SHADED = [(30, 48, 44), (56, 72, 48), (90, 98, 56), (132, 130, 74)]


def painted_row(out, y, left, right, seed):
    # one row across something round: the sun on its left, furrows that wander as they climb, a little of the
    # water's light on its far edge
    wide = right - left
    for x in range(max(0, left), min(out.shape[1], right)):
        across = (x - left + 0.5) / wide
        tone = 5 - 5.2 * across ** 0.55 if across < 0.86 else 1.4
        wander = 1.6 * np.sin(y / 19 + seed) + 0.8 * np.sin(y / 7.3 + seed * 2)
        furrow = np.sin((x - left) * 1.25 + wander * 1.6)
        tone += -1.1 if furrow < -0.72 else 0.7 if furrow > 0.84 else 0
        out[y, x] = (*BARK[int(np.clip(round(tone), 0, 5))], 255)


def stem(out, axis, wide, seed):
    for y in range(HEIGHT):
        share = y / HEIGHT
        half = (18 + (wide - 18) * share ** 2) / 2 + max(0, y - WALK + 12) * 0.16
        middle = axis + 2.5 * np.sin(y / 23 + seed)
        painted_row(out, y, round(middle - half), round(middle + half), seed)


def limb(out, axis, start, end, bend, seed):
    # a bough: from its row on the trunk out to its end, bowed upward, thinner as it goes
    reach = abs(end[0])
    for i in range(reach + 1):
        t = i / reach
        x, y = axis + round(end[0] * t), start + (end[1] - start) * t - bend * 4 * t * (1 - t)
        thick = 9 - 6 * t
        for row in range(round(y - thick), round(y + thick) + 1):
            if 0 <= row < HEIGHT and 0 <= x < out.shape[1]:
                share = max(0, (row - y + thick) / (2 * thick))
                tone = 4.6 - 4.4 * share ** 0.6 - (np.sin(row * 1.3 + x / 9 + seed) < -0.7)
                out[row, x] = (*BARK[int(np.clip(round(tone), 0, 5))], 255)


def root(out, start, end, thick, fall):
    """over the lip and down the stones: thick where it leaves the trunk, wandering a little, its top in the light,
    its own shadow lying on the stone along its underside. `fall` over 1 runs out first, under 1 drops first"""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0)) * 2
    points = [
        (x0 + (x1 - x0) * t + 1.5 * np.sin(t * 7 + x1), y0 + (y1 - y0) * t ** fall + 1.2 * np.sin(t * 9 + x1), max(0.8, thick * (1 - t) ** 0.8))
        for t in np.linspace(0, 1, steps)
    ]
    for shade in (True, False):
        for x, y, half in points:
            for row in range(round(y - half), round(y + half) + 1 + 2 * shade):
                if not (0 <= row < HEIGHT and 0 <= round(x) < out.shape[1]):
                    continue

                share = (row - y + half) / (2 * half + 1)
                tone = SHADOW if shade else BARK[int(np.clip(round(4 - 4 * share + (x1 < x0) * 0.6), 0, 5))]
                out[row, round(x)] = (*tone, 255)


def mossed(out, streaks, seed):
    # moss down the bark, thick at its middle, ragged at both sides: (x, first row, rows, wide)
    rng = np.random.default_rng(seed)
    for left, top, long, wide in streaks:
        for i in range(long):
            reach = wide * np.sin((i + 0.5) / long * np.pi) ** 0.6 + rng.uniform(-1.2, 0.8)
            for dx in range(round(reach)):
                if out[top + i, left + dx, 3] and rng.random() < 0.86:
                    out[top + i, left + dx] = (*MOSS[2 if dx < 1 else 1 if dx < reach * 0.6 else 0], 255)


def trunk(name, *, width, axis, wide, bough, crowns, roots, growth):
    # `crowns`: (x, how wide, how far down it hangs, seed), the last in front of the bough, over its end; `growth`: what grows on it
    out = np.zeros((HEIGHT, width, 4))
    seed = len(name)
    start, end, bend = bough
    limb(out, axis, start, end, bend, seed)
    # the far roots under the stem, the near ones over it
    for number, (dx, end_at, thick, fall) in enumerate(roots):
        if number == 2:
            stem(out, axis, wide, seed)

        root(out, (axis + dx, WALK - 4 + 3 * (number % 3)), (axis + end_at[0], end_at[1]), thick, fall)

    mossed(out, [(axis - wide // 2 + dx, *streak) for dx, *streak in ((3, 66, 26, 4), (2, 122, 34, 5), (1, 172, 20, 7))], seed)
    growth(out, axis)
    picture = Image.new('RGBA', (width, HEIGHT))
    for x, *leaves in crowns[:-1]:
        picture.alpha_composite(crown(*leaves), (x, 0))

    # grass in the shade between the roots, behind them, never on the bark
    for number, (dx, foot, tall) in enumerate(((-34, 216, 13), (-52, 209, 9), (38, 216, 11), (54, 214, 9))):
        grown = sedge(tall, seed + number, 13, SHADED)
        picture.alpha_composite(grown, (max(0, axis + dx - grown.width // 2), foot - grown.height))

    picture.alpha_composite(image(out))
    x, *leaves = crowns[-1]
    picture.alpha_composite(crown(*leaves), (x, 0))

    return finished(picture, name)


# (columns from the trunk's middle, its end, how thick, how it falls), the far ones first
NEAR_ROOTS = [
    (12, (52, 212), 5, 0.8), (-11, (-40, 206), 6, 1.4), (11, (33, 203), 6, 1.3), (6, (20, 226), 6, 1.2), (-8, (-18, 226), 5, 1.0),
]


def broken_bough(out, axis):
    stub(out, axis + 11, 112, 15)
    fern(out, axis + 14, 103, [(-9, 7), (15, 9), (9, 13), (-4, 11), (19, 5)])


if __name__ == '__main__':
    # it stands on its line in the scene, `axis` columns along its picture
    trunk('raft-trunk', width=240, axis=54, wide=32, bough=(58, (92, 12), 10), crowns=[(84, 150, 44, 31), (112, 70, 40, 32)], roots=NEAR_ROOTS,
          growth=broken_bough)
    print('raft-trunk')
