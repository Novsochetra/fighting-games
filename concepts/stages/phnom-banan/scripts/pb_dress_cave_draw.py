"""Pixels drawn by hand for the cave and summit dressing: letters to pictures, poles, ropes, blocks."""
import numpy as np
from PIL import Image, ImageDraw

from pb_dress_cave_tools import INK, canvas

BAMBOO = [(44, 32, 24), (100, 72, 36), (158, 116, 52), (208, 166, 84), (242, 212, 132)]
TIMBER = [(24, 26, 32), (52, 42, 36), (86, 66, 48), (124, 98, 66), (168, 140, 94)]
IRON = [(16, 26, 34), (36, 52, 62), (64, 82, 90), (104, 122, 124), (164, 176, 166)]
ROPE = [(108, 80, 46), (196, 164, 100)]


def inked(rows, colours):
    """A picture from rows of letters; '.' is clear."""
    out = canvas(max(len(row) for row in rows), len(rows))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out.putpixel((x, y), (*colours[letter], 255))

    return out


def dot(out, x, y, colour):
    if 0 <= x < out.width and 0 <= y < out.height:
        out.putpixel((int(x), int(y)), (*colour, 255))


def bar(out, box, colour):
    left, top, right, bottom = box
    if right > left and bottom > top:
        ImageDraw.Draw(out).rectangle([left, top, right - 1, bottom - 1], fill=(*colour, 255))


def line(out, start, end, colour):
    ImageDraw.Draw(out).line([start, end], fill=(*colour, 255))


def steps_between(start, end):
    (x0, y0), (x1, y1) = start, end
    count = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for step in range(count):
        share = step / max(count - 1, 1)
        yield step, round(x0 + (x1 - x0) * share), round(y0 + (y1 - y0) * share)


def pole(out, start, end, ramp=BAMBOO, thick=3, nodes=9):
    """A pole `thick` wide, lit on its upper left, dark under, with its joints."""
    steep = abs(end[1] - start[1]) >= abs(end[0] - start[0])
    pick = {2: [3, 1], 3: [4, 2, 0], 4: [4, 3, 2, 0], 5: [4, 3, 2, 1, 0]}[thick]
    for step, x, y in steps_between(start, end):
        for i, tone in enumerate(pick):
            joint = nodes and step % nodes == nodes // 2 and i < thick - 1
            dot(out, x + i if steep else x, y if steep else y + i, ramp[1] if joint else ramp[tone])


def lashing(out, x, y, size=4, ramp=BAMBOO):
    for i in range(size):
        dot(out, x + i, y + i, ramp[4] if i % 2 == 0 else ramp[1])
        dot(out, x + size - 1 - i, y + i, ramp[3] if i % 2 == 0 else ramp[0])


def rope(out, start, end, sag=0, colours=ROPE):
    (x0, y0), (x1, y1) = start, end
    count = int(max(abs(x1 - x0), abs(y1 - y0))) * 2 + 1
    for step in range(count):
        share = step / max(count - 1, 1)
        x = round(x0 + (x1 - x0) * share)
        y = round(y0 + (y1 - y0) * share + sag * 4 * share * (1 - share))
        dot(out, x, y, colours[0 if (x + y) % 3 == 0 else 1])


def block(out, box, ramp, seed=1, chips=0):
    """A dressed stone or plank: lit top and left, shaded foot and right, a few pits."""
    x0, y0, x1, y1 = box
    bar(out, box, ramp[2])
    bar(out, (x0, y0, x1, y0 + 1), ramp[4])
    bar(out, (x0, y0, x0 + 1, y1), ramp[3])
    bar(out, (x1 - 1, y0 + 1, x1, y1), ramp[1])
    bar(out, (x0, y1 - 1, x1, y1), ramp[0])

    rng = np.random.default_rng(seed)
    for _ in range((x1 - x0) * (y1 - y0) // 22):
        x = int(rng.integers(x0 + 1, max(x0 + 2, x1 - 2)))
        y = int(rng.integers(y0 + 1, max(y0 + 2, y1 - 2)))
        dot(out, x, y, ramp[1] if rng.random() < 0.6 else ramp[3])

    for x, y in ((x0, y0), (x1 - 1, y0), (x0, y1 - 1), (x1 - 1, y1 - 1))[:chips]:
        out.putpixel((x, y), (0, 0, 0, 0))


def contact(out, share=0.55):
    """A dark contact line along the foot."""
    values = np.asarray(out).copy()
    foot = values[-1, :, 3] > 0
    values[-1, foot, :3] = (values[-1, foot, :3] * (1 - share) + np.array(INK) * share).astype(np.uint8)

    return Image.fromarray(values)
