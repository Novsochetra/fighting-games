"""The first art checkpoint (build spec 0.5): each kit's atlas at 4x, and under it a 384 x 96 test
strip laid from it the way the tile drawer lays a zone: a run of top, a 16 step, a 32 wall with
its faces, a gap with both caps, a floating ledge three wide with its underside and what hangs
from it, and a stair of four treads.

    python3 mock_kits.py <out file>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import kk_kits as tiles

B = 16
STRIP = (384, 96)
BASE = 72
SKY = (240, 196, 140, 255)
HERO = (36, 190, 89)
# the rise of each 16 w column; None is a gap
PROFILE = [0, 0, 0, 0, 0, 16, 16, 16, 48, 48, 48, None, None, 48, 48, 48, 8, 16, 24, 32, 32, 32, 32, 32]
LEDGE = (1, 3, 64)
# whether the kit being laid splits its fill row between its first and second course
SPLIT_FILL = [False]


def cell(atlas, column, row):
    return atlas.crop((column * B, row * B, column * B + B, row * B + B))


def lower(rise, other):
    return other is None or other < rise - 8


def top_cell(atlas, i, rise, left, right):
    if rise % B:
        return cell(atlas, i % 4, 6), 0
    if lower(rise, left):
        return cell(atlas, 0, 3), 0
    if lower(rise, right):
        return cell(atlas, 1, 3), 0
    if left is not None and left > rise + 8:
        return cell(atlas, 6, 3), 0
    if right is not None and right > rise + 8:
        return cell(atlas, 7, 3), 0

    return cell(atlas, (i * 5 + 3) % 8, 0), 0


def body_cell(atlas, i, course, depth_rise, rise, left, right):
    if lower(rise, left) and (left is None or depth_rise > left):
        return cell(atlas, 2 + course % 2, 3)
    if lower(rise, right) and (right is None or depth_rise > right):
        return cell(atlas, 4 + course % 2, 3)

    if course < 3:
        return cell(atlas, (i * 3 + course) % 4 + (4 if SPLIT_FILL[0] and course == 2 else 0), 1)

    return depth_shaded(cell(atlas, (i * 3 + course) % 8, 2), course)


def depth_shaded(picked, course):
    # the drawer's depth shade: from the third course down a step darker each, to 40 %
    steps = min(course - 2, 4)
    values = picked.copy()
    shade = Image.new('RGBA', values.size, (28, 35, 51, round(255 * 0.1 * steps)))
    shade.putalpha(Image.eval(values.getchannel('A'), lambda alpha: round(255 * 0.1 * steps) if alpha else 0))

    return Image.alpha_composite(values, shade)


def lay_column(strip, atlas, i):
    rise = PROFILE[i]
    if rise is None:
        return

    left = PROFILE[i - 1] if i else rise
    right = PROFILE[i + 1] if i + 1 < len(PROFILE) else rise
    surface = BASE - rise
    top, lift = top_cell(atlas, i, rise, left, right)
    strip.alpha_composite(top, (i * B, surface - lift))

    y, course = surface + (B // 2 if rise % B else B), 1
    while y < STRIP[1]:
        strip.alpha_composite(body_cell(atlas, i, course, BASE - y, rise, left, right), (i * B, y))
        y, course = y + B, course + 1


def lay_ledge(strip, atlas):
    first, count, rise = LEDGE
    y = BASE - rise
    for j in range(count):
        column = 4 if j == 0 else 7 if j == count - 1 else 5 + j % 2
        strip.alpha_composite(cell(atlas, column, 6), ((first + j) * B, y))
        if j % 3 != 2:
            strip.alpha_composite(cell(atlas, j, 5), ((first + j) * B, y + B))


def test_strip(atlas):
    strip = Image.new('RGBA', STRIP, SKY)
    for i in range(len(PROFILE)):
        lay_column(strip, atlas, i)
    lay_ledge(strip, atlas)
    ImageDraw.Draw(strip).rectangle((40, BASE - 30, 43, BASE - 1), fill=HERO)

    return strip


def checkpoint(kits, scale=4):
    gap = 12
    width = max(STRIP[0], 128) * 2
    height = (128 * scale + STRIP[1] * 2 + gap) * len(kits)
    out = Image.new('RGBA', (128 * scale + gap + width, height), (24, 26, 34, 255))
    y = 0
    for name, atlas in kits.items():
        SPLIT_FILL[0] = tiles.KIT_OPTIONS[name].get('fillCourses', False)
        out.alpha_composite(atlas.resize((128 * scale, 128 * scale), Image.Resampling.NEAREST), (0, y))
        big = test_strip(atlas).resize((STRIP[0] * 2, STRIP[1] * 2), Image.Resampling.NEAREST)
        out.paste(big, (128 * scale + gap, y + (128 * scale - STRIP[1] * 2) // 2))
        y += 128 * scale + gap

    return out.crop((0, 0, out.width, y))


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    checkpoint(tiles.kits()).save(out)
    print(out)
