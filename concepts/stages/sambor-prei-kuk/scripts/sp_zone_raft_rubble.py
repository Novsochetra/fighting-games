"""How the Old Moat's laterite has come apart: walls whose ends break back course by course, slopes of blocks
slid down a step at a time, blocks lying loose in the water or on a lip, and an arch choked with what fell in it.
Called by sp_zone_raft_outline.py and sp_zone_raft.py.
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import rgba
from sp_zone_raft_mass import mass

# the kit's stone at this depth: a course of it, and the least that is left of a pier beside an opening
COURSE, KEPT = 9, 6


def ends(solid, side):
    # (column, first row, last row) of every upright edge taller than a course; side -1 the left, 1 the right
    edge = solid & ~np.roll(solid, -side, axis=1)
    for x in np.nonzero(edge.sum(axis=0) > COURSE)[0]:
        rows = np.nonzero(edge[:, x])[0]
        for run in np.split(rows, np.nonzero(np.diff(rows) > 1)[0] + 1):
            if len(run) > COURSE:
                yield x, run[0], run[-1]


def broken_back(solid, voids, seed):
    """no wall ends plumb: each course breaks off at a joint of its own, the top ones furthest back, and one here
    and there still sticks out"""
    rng = np.random.default_rng(seed)
    out = solid.copy()
    for side in (-1, 1):
        for x, top, foot in list(ends(solid & ~voids, side)):
            if voids[top:foot + 1, x + side].any():
                continue

            for number, row in enumerate(range(foot + 1, top, -COURSE)):
                rows = slice(max(top, row - COURSE), row)
                high = row - COURSE <= top + 2
                gone = int(rng.choice((0, 2, 4, 6) if not high else (5, 8, 11))) if number else 0
                room = np.nonzero(voids[rows][:, x - side * np.arange(26)].any(axis=0))[0]
                gone = min(gone, max(0, room[0] - KEPT)) if len(room) else gone
                for i in range(gone):
                    out[rows, x - side * i] = False

                if not gone and number and not high:
                    out[slice(rows.start + 1, row - 1), x + side * np.arange(1, 1 + int(rng.integers(1, 4)))[:, None]] = True

    return out


def slid(solid, left, right, tops, foot, seed):
    """a slope of blocks from one row to another, each on the one under it, never a ruled line"""
    rng = np.random.default_rng(seed)
    x = left
    while x < right:
        tread = int(rng.integers(6, 13))
        share = (x + tread / 2 - left) / (right - left)
        top = tops[0] + (tops[1] - tops[0]) * np.clip(share, 0, 1) + rng.integers(-3, 4)
        solid[max(0, round(top)):foot + 1, x:min(right, x + tread)] = True
        x += tread


def stone(wide, tall, tilt, seed):
    # one block by itself, knocked askew, its corners worn
    reach = wide + tall
    ys, xs = np.mgrid[0:reach, 0:reach].astype(float) - reach / 2 + 0.5
    turn = np.deg2rad(tilt)
    across, down = xs * np.cos(turn) + ys * np.sin(turn), ys * np.cos(turn) - xs * np.sin(turn)
    shape = (np.abs(across) < wide / 2) & (np.abs(down) < tall / 2) & (np.abs(across) + np.abs(down) < (wide + tall) / 2 - 1.5)

    return mass(shape, np.zeros_like(shape), seed=seed)


def strewn(picture, blocks, foot, lead):
    """loose blocks (middle x, rows its foot is over `foot`, wide, tall, tilt), the furthest first; what is under
    the water's row is cut off"""
    for number, (x, over, wide, tall, tilt) in enumerate(blocks):
        block = stone(wide, tall, tilt, seed=number * 7 + 3)
        block = block.crop(block.getbbox())
        top = foot + 1 - over - block.height
        seen = min(block.height, foot + 1 - top)
        picture.alpha_composite(block.crop((0, 0, block.width, seen)), (x + lead - block.width // 2, top))

    return picture


def choked(picture, voids, openings, foot, lead):
    """an arch filled up with what fell in it: dark stone at the back of it, a heap of blocks in its mouth"""
    values = rgba(picture)
    back = rgba(mass(voids, np.zeros_like(voids), seed=9))
    for left, wide, tall in openings:
        rows, columns = slice(foot + 1 - tall, foot + 1), slice(left + lead, left + lead + wide)
        inside = voids[rows, columns]
        dark = back[rows, columns, :3] * 0.34 + np.array((20.0, 36.0, 46.0)) * 0.6
        values[rows, columns, :3] = np.where(inside[..., None], dark, values[rows, columns, :3])

    out = Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')
    heaps = []
    for left, wide, tall in openings:
        middle = left + wide // 2
        heaps += [
            (middle - wide // 6, tall // 4 + 2, 11, 7, -14), (middle + wide // 5, tall // 4, 12, 8, 9),
            (middle - wide // 3, 0, 12, 8, 6), (middle + wide // 3, 0, 11, 9, -8), (middle, 0, 14, 8, 0),
        ]

    return strewn(out, heaps, foot, lead)
