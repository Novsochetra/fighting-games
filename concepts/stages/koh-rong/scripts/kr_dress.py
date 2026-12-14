"""The small things on Koh Rong's tiles: the eight sheets of twelve (`kr-tile-*-dress-a`/`-b`)
cut into `dress/<zone>-<n>.png` at world size, each sheet at its own scale (prompts.md, "Small
things on the tiles"), with the flames of the lit ones found for their glow. The village's
household sheet came on a red ground, not magenta: it is keyed by its own red.
"""
import numpy as np

from kr_cut import array, resized, sheet_pieces, trimmed
from kr_props import finished

# sheet, zone, world pixels a painting pixel, the pieces a different scale suits
SHEETS = [
    ('kr-tile-beach-dress-a', 'beach', 0.055, {}),
    ('kr-tile-beach-dress-b', 'beach', 0.06, {}),
    ('kr-tile-village-dress-a', 'village', 0.065, {}),
    ('kr-tile-pier-dress-a', 'pier', 0.05, {5: 0.11, 10: 0.11, 6: 0.045}),
    ('kr-tile-pier-dress-b', 'pier', 0.05, {}),
    ('kr-tile-hill-dress-a', 'hill', 0.06, {6: 0.09}),
    ('kr-tile-hill-dress-b', 'hill', 0.06, {}),
]


TWIN_POSTS = ('kr-tile-village-dress-a', 6)


def sheet(name):
    return [piece for _, piece in sheet_pieces(name, join=4)]


def flames(piece):
    # where a lamp's flame is: its warm brightest pixels' middle, for the glow drawn over it
    values = array(piece)
    warm = (values[..., 0] > 200) & (values[..., 1] > 140) & (values[..., 2] < 140) & (values[..., 3] > 0)
    if warm.sum() < 2:
        return None

    ys, xs = np.nonzero(warm)

    return [int(xs.mean()), int(ys.mean())]


def pieces():
    out, lit = {}, {}
    counts = {}
    for name, zone, scale, special in SHEETS:
        for index, piece in enumerate(sheet(name)):
            # the two lantern posts were painted touching, one over the other: the lower, lit one
            piece = trimmed(piece.crop((0, piece.height // 2, piece.width, piece.height))) if (name, index) == TWIN_POSTS else piece
            number = counts.get(zone, 0)
            counts[zone] = number + 1
            sized = finished(trimmed(resized(piece, special.get(index, scale))), zone, 0.06)
            out[f'{zone}-{number}'] = sized
            flame = flames(sized)
            if flame:
                lit[f'{zone}-{number}'] = flame

    return out, lit
