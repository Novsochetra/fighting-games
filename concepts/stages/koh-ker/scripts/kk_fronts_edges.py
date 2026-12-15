"""Front layers of dry grass for the Upper Tiers and the Summit
(nothing in them stands on nothing), a broken left edge for the bare tiers' paving, and an earth
face to lay over the Moat's bank, so the causeway's masonry starts as a built thing.
Writes `out/sheets/upper-front.png`, `summit-front.png`, `out/dress/top-edge.png`, `top-edge-r.png`
(its mirror) and `moat-bank.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))

import pv_cut  # noqa: E402
from pv_cut import resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT  # noqa: E402
from kk_ramps import RAMPS, in_ramps, rgb  # noqa: E402
from kk_paths import SHEETS  # noqa: E402
from kk_stairs import lip  # noqa: E402
from kk_under import CELL, cells, toned, wall  # noqa: E402

pv_cut.keyed = kk_key.keyed
RIM = rgb(RAMPS['light'][1])
HEIGHT = 216


def near(image, dark=0.5):
    # nearer than the fighters: dark toward the storm's slate, a pale gold rim on its left edges
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    values[..., :3] = (values[..., :3] * dark + np.array(rgb(RAMPS['slate'][0])) * 0.2).astype(np.uint8)
    thick = ndimage.binary_erosion(solid, iterations=1)
    left_open = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1] & np.pad(thick, ((0, 0), (0, 1)))[:, 1:]
    values[left_open, :3] = RIM

    return Image.fromarray(values, 'RGBA')


# the top sheet's dry grass, small tuft and dead twigs, in its reading order
CLUMPS = {'tp-grass': 0, 'tp-tuft': 1, 'tp-twigs': 6}


def clump(name, tall):
    # cut again from the painting at the size it is shown, so its grain is the game's own (a small
    # piece blown up three times had pixels three times too fat)
    piece = sheet_pieces('kk-dress-top-nature', None, 5)[CLUMPS[name]][1]

    return near(in_ramps(trimmed(resized(piece, tall / piece.height)), 0.5, 16), 0.62)


def front(width, spots):
    # dry grass standing up from the screen's foot, each clump cut by it, all leaning left
    out = Image.new('RGBA', (width, HEIGHT))
    for x, name, tall, sunk in spots:
        piece = clump(name, tall)
        out.alpha_composite(piece, (x, HEIGHT - piece.height + sunk))

    return out


def top_edge(kit='kk-top', wide=18, tall=72):
    # where the paving was torn away: each course ends at its own length, a block or two hangs on
    # lower and further out, the kit's teeth at its foot; its right side stands on the paving's face
    rng = np.random.default_rng(12)
    out = Image.new('RGBA', (wide, tall))
    body = wall(kit, wide, tall, 3)
    for i, y in enumerate(range(0, tall, 8)):
        reach = int(rng.integers(6, 15)) if i else 12
        out.alpha_composite(body.crop((wide - reach, y, wide, min(tall, y + 8))), (wide - reach, y))
        out.alpha_composite(toned(body.crop((0, y, 2, min(tall, y + 8))), 1.2), (wide - reach, y))
    out.alpha_composite(lip(kit, 12), (wide - 12, 0))
    loose = toned(body.crop((0, 0, 7, 6)), 0.9)
    out.alpha_composite(loose, (1, 19))
    out.alpha_composite(loose.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (0, 44))

    return out


def bank(kit='kk-road', width=128, rows=4):
    # the road's own earth and turf lip, to lie over the bank's face from its walk line down
    out = Image.new('RGBA', (width, rows * CELL))
    out.alpha_composite(wall(kit, width, rows * CELL, 7))
    deep = [toned(cell, 0.82) for cell in cells(kit, 2)]
    for x in range(0, width, CELL):
        out.alpha_composite(cells(kit, 0)[(x // CELL) * 3 % 8], (x, 0))
        out.alpha_composite(deep[(x // CELL) * 5 % 8], (x, (rows - 1) * CELL))

    return out


def edges():
    # cut from the kits alone, so they can be cut again without the paintings
    edge = top_edge()

    return {'top-edge': edge, 'top-edge-r': edge.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 'moat-bank': bank()}


def main():
    upper = front(2000, [(300, 'tp-grass', 50, 14), (540, 'tp-tuft', 34, 6), (830, 'tp-grass', 38, 6), (1130, 'tp-twigs', 40, 10),
                         (1400, 'tp-grass', 54, 18), (1640, 'tp-tuft', 36, 4)])
    summit = front(1100, [(250, 'tp-grass', 50, 16), (900, 'tp-tuft', 34, 6)])
    upper.save(SHEETS / 'upper-front.png')
    summit.save(SHEETS / 'summit-front.png')

    made = edges()
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    edge, earth = made['top-edge'], made['moat-bank']
    sheet = Image.new('RGBA', (1000, 330), (150, 196, 222, 255))
    sheet.alpha_composite(upper.crop((250, 150, 1250, 216)), (0, 0))
    sheet.alpha_composite(edge.resize((edge.width * 3, edge.height * 3), Image.Resampling.NEAREST), (20, 90))
    sheet.alpha_composite(earth.resize((earth.width * 3, earth.height * 3), Image.Resampling.NEAREST), (120, 90))
    sheet.save(HERE.parent / 'review/fronts-edges.png')
    print(upper.size, summit.size, edge.size, earth.size)


if __name__ == '__main__':
    main()
