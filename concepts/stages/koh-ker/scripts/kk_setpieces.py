"""Koh Ker's set pieces that stand behind the fighters as dressing (build spec 2.3, 2.4, 3, 4.2,
4.3, 7.2): the Red Gate and its near jambs, the summit's gantry crane and its near braces, the
derrick, the hoist's foot, treadwheel and head, the great stair, and the things that are alive
(oxen, spout, egret, lizard, gecko, squirrel). Writes `out/dress/<name>.png` at game size and a
contact sheet, `review/setpieces-sheet.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import despeckled, frames, resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_dress import OUT, REVIEW, contact  # noqa: E402
from kk_ramps import in_ramps  # noqa: E402

pv_cut.keyed = kk_key.keyed
# how much darker a piece drawn in front of the fighters is
NEAR_SHADE = 0.3


def biggest(image):
    # the picture's one great piece, without loose specks of key round it
    values = np.asarray(image).copy()
    labels, count = ndimage.label(values[..., 3] > 0, structure=np.ones((3, 3)))
    sizes = ndimage.sum(labels > 0, labels, range(1, count + 1))
    values[labels != 1 + int(np.argmax(sizes))] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def tall(image, height):
    return trimmed(resized(image, height / image.height))


def shaded(image, amount=NEAR_SHADE):
    values = np.asarray(image).astype(float)
    values[..., :3] *= 1 - amount

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def columns(image, spans):
    # only these column spans of a piece kept: what of it is drawn in front of the fighters
    values = np.asarray(image).copy()
    keep = np.zeros(image.width, bool)
    for left, right in spans:
        keep[left:right] = True
    values[:, ~keep] = 0

    return Image.fromarray(values, 'RGBA')


def red_gate():
    # the sapling on the broken top runs out of the painting: the gate ends at its brick
    gate = biggest(kk_key.keyed('kk-red-gate-b', (0, 62, 1368, 768)))

    return in_ramps(tall(gate, 112), 0.5, 48)


def summit_crane():
    return in_ramps(tall(biggest(pv_cut.sheet_pieces('kk-summit-crane-b', join=14)[0][1]), 154), 0.5, 40)


def single(sheet, height, box=None, join=12, colours=40):
    found = sheet_pieces(sheet, box, join)
    piece = max(found, key=lambda item: item[1].width * item[1].height)[1]

    return in_ramps(tall(despeckled(piece, 12), height), 0.5, colours)


def strip_of(sheet, height, count, box=None, join=6):
    found = [piece for _, piece in sheet_pieces(sheet, box, join)][:count]
    cells = [in_ramps(tall(piece, height), 0.5, 32) for piece in found]

    return cells


def gate_jambs(gate):
    # the doorway's two colonettes from their capitals down, the part of the gate the heroes pass behind
    values = np.asarray(columns(gate, [(20, 33), (55, 68)])).copy()
    values[:66] = 0

    return shaded(Image.fromarray(values, 'RGBA'))


def crane_guys(crane):
    # the crane's two guy ropes and their stone weights, the part of it nearer than the fighters
    values = np.asarray(crane).copy()
    ys, xs = np.mgrid[0:crane.height, 0:crane.width]
    left = xs < np.maximum(51 - (ys - 60) * 0.42, np.where(ys >= 130, 24, 0))
    right = xs > 220 + (ys - 60) * 0.22
    values[~((left | right) & (ys >= 58))] = 0

    return shaded(despeckled(Image.fromarray(values, 'RGBA'), 30))


def stair():
    # the painting cuts the pyramid's stepped flanks at its two edges: only the stair between its
    # balustrades is kept, down to their end blocks, without the strip of ground painted under it
    image = trimmed(resized(kk_key.keyed('kk-grand-stair'), 100 / 768))
    values = np.asarray(image).copy()
    ys, xs = np.mgrid[0:image.height, 0:image.width]
    flight = (xs >= 32 - ys * 16 / 140) & (xs <= 71 + ys * 15 / 140) & (ys < 142)
    blocks = (ys >= 142) & (ys < 166) & (xs >= 9) & (xs <= 94)
    values[~(flight | blocks)] = 0

    return in_ramps(trimmed(Image.fromarray(values, 'RGBA')), 0.5, 48)


def halves(image):
    # two things painted side by side with a clear column between them
    solid = (np.asarray(image)[..., 3] > 0).any(axis=0)
    middle = image.width // 2
    clear = [x for x in range(middle - 30, middle + 30) if not solid[x]]
    cut = clear[len(clear) // 2] if clear else middle

    return [trimmed(image.crop((0, 0, cut, image.height))), trimmed(image.crop((cut, 0, image.width, image.height)))]


def pieces():
    out = {'red-gate': red_gate(), 'summit-crane': summit_crane()}
    out['red-gate-jambs'] = gate_jambs(out['red-gate'])
    out['summit-crane-guys'] = crane_guys(out['summit-crane'])
    out['derrick'] = single('kk-derrick', 110, (0, 0, 1568, 600))
    out['hoist-foot'] = single('kk-hoist-foot', 44, join=40)
    out['treadwheel'] = single('kk-treadwheel', 64)
    out['hoist-head'] = single('kk-hoist-head', 68, (60, 0, 1010, 455), join=10)
    out['grand-stair'] = stair()
    oxen = strip_of('kk-life-oxen', 44, 1, join=40)[0]
    for i, cell in enumerate(halves(oxen)):
        out[f'oxen-{i}'] = cell
    for i, cell in enumerate(strip_of('kk-life-spout', 30, 4, join=3)):
        out[f'spout-{i}'] = cell

    return out


def main():
    made = pieces()
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')
    contact(made, scale=3).save(REVIEW / 'setpieces-sheet.png')
    print({name: piece.size for name, piece in made.items()})


if __name__ == '__main__':
    main()
