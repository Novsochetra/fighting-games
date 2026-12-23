"""The front of the heap he falls onto: three treads of roof stones, each with a worn edge that shows where to
step, over blocks at every angle in the gallery's own slate; five of them have rolled on over the foot of the
gallery's wall, so the heap and the wall are one ruin. The drain in it stays open.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_heap.py
"""
import numpy as np

from bm_art import save
from bm_props_lines import grow
from bm_props_matter import Drawing, blank, lay
from bm_scene_pass_cellar import stone
from bm_scene_pass_ledges import moss
from bm_scene_pass_parts import lipped
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import painted

# its left edge in the zone, its width, the row of the screen its first row lies on
LEFT, WIDE, TOP, TALL = -44, 196, 148, 76
# the treads: (from, to, the row walked on)
TREADS = ((-44, 86, 152), (84, 102, 160), (100, 118, 168))
# the drain: its middle and its rows
DRAIN = (44, 26, 172, 212)
# what rolled on over the wall: (left, top, right, foot, how light)
ROLLED = ((103, 176, 134, 193, 0.46), (97, 190, 113, 209, 0.36), (115, 190, 149, 211, 0.42), (99, 205, 129, 226, 0.34), (131, 209, 150, 225, 0.3))


def body():
    """Where there is heap: under its treads, down to the screen's foot, and not in its drain."""
    x, y = np.arange(WIDE)[None] + LEFT, np.arange(TALL)[:, None] + TOP
    rows = np.full(WIDE, 999)
    for first, last, row in TREADS:
        rows = np.where((np.arange(WIDE) + LEFT >= first) & (np.arange(WIDE) + LEFT < last), np.minimum(rows, row), rows)

    middle, half, top, foot = DRAIN
    drain = (np.abs(x - middle) < half * np.clip((y - top + 6) / 14, 0, 1) ** 0.5) & (y >= top) & (y < foot)

    return (y >= rows[None] + 5) & (x < 104 - (y - 180) * 0.2) & ~drain


def treads(out):
    """Slabs of uneven length, lying where he walks: the worn edge is the lightest line of the heap."""
    random = np.random.default_rng(8)
    for first, last, row in TREADS:
        x = first - LEFT
        while x < last - LEFT:
            wide = int(random.integers(15, 29))
            end = min(last - LEFT, x + wide)
            end = last - LEFT if last - LEFT - end < 8 else end
            deep = int(random.integers(7, 12))
            stone(out, (x, row - TOP, end, row - TOP + deep), 0.52 + random.uniform(-0.05, 0.05), int(random.integers(99)))
            out.light[row - TOP, x:end - 1], out.light[row - TOP + 1, x:end - 1] = 0.93, 0.8
            x = end

    return out


def tilted(box, light, seed):
    """One of the vault's blocks as it came to rest, on a corner: its top in the light."""
    left, top, right, foot = box
    wide, tall = right - left, foot - top
    flat = blank(wide, tall)
    stone(flat, (0, 0, wide, tall), light, seed)

    out = blank(wide + 8, tall + 8)
    lean = (0.18, -0.22, 0.12, -0.15, 0.2)[seed % 5]
    y, x = np.mgrid[0:tall + 8, 0:wide + 8].astype(float)
    across, down = x - wide / 2 - 4, y - tall / 2 - 4
    column = (across * np.cos(lean) + down * np.sin(lean) + wide / 2).round().astype(int)
    row = (down * np.cos(lean) - across * np.sin(lean) + tall / 2).round().astype(int)
    held = (column >= 0) & (column < wide) & (row >= 0) & (row < tall)
    out.light[held], out.ink[held] = flat.light[row[held], column[held]], flat.ink[row[held], column[held]]

    edge = held & ~(np.roll(held, 1, 0) & np.roll(held, 1, 1) & np.roll(held, -1, 0) & np.roll(held, -1, 1))
    top_edge = held & ~np.roll(held, 1, 0)
    out.light[edge] = 0.05
    under = np.roll(top_edge, 1, 0) & held
    out.light[under] = 0.82

    return out


def heap():
    out = blank(WIDE, TALL)
    lay(out, rubble(WIDE, TALL, 27, where=body(), inside=0.75, base=0.46, bite=1.1, deep=0.06))
    lipped(out)
    treads(out)
    for i, (left, top, right, foot, light) in enumerate(ROLLED):
        lay(out, tilted((left, top, right, foot), light, i + 5), left - LEFT - 4, top - TOP - 4)

    # out from under the lowest tread, over what lies there
    for points, thick in ((((154, 26), (151, 38), (158, 50), (152, 62), (157, 76)), (3.4, 1.4)), (((157, 48), (166, 56), (169, 68)), (1.8, 1))):
        grow(out, points, thick, 5, base=0.5)

    moss(out, 9, much=0.5)
    over = np.arange(TALL)[:, None] + TOP < np.select([np.arange(WIDE) + LEFT < last for _, last, _ in TREADS], [row for *_, row in TREADS], 0)[None]

    return Drawing(np.where(over, np.nan, out.light), np.where(over, '', out.ink))


if __name__ == '__main__':
    print(save(painted(heap()), 'backdrops/beng-mealea/dress/pass-heap.png', most=60))
