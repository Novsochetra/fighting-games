"""The Bokor sky plates and each zone's far, middle, near and front layers (prompts.md for sizes,
build spec 0.4 and its "Changes" for the review's fixes).

A 21:9 painting scaled 0.3214 is 504 x 216 w. Far layers stand on row 170, middle ones on 182,
near ones on 189 (the road is row 184). Haze is laid on a piece's own pixels only, never as a pad
or a rectangle under it; the ground fog does that work in the game. Front pieces stand on the
layer's last row; the light is from the upper left, so a front piece's rim is on its left edges.
"""
from pathlib import Path

import numpy as np
from PIL import Image

import backdrops as pv
from bk_cut import AIR, array, fold, keyed, leaned, no_pink, painting, picture, resized, trimmed
from pv_cut import despeckled, hazed, sheet_pieces, strip

FAR_BASE = 170
MID_BASE = 182
NEAR_BASE = 189
FRONT_BASE = 215
FOG = (219, 229, 230)


def sky(name, violet_to=(60, 108, 132)):
    image = no_pink(painting(name).resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA'))
    values = np.asarray(image).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    violet = (blue > green + 12) & (red > green)
    values[violet, :3] = values[violet, :3] * 0.5 + np.array(violet_to) * 0.5

    return fold(Image.fromarray(values.astype(np.uint8), 'RGBA'), 48).convert('RGB')


ART = Path(__file__).resolve().parents[1] / 'art'


def plate(name, box=None):
    own = ART / f'{name}.png'
    image = Image.open(own).convert('RGB') if own.exists() else painting(name)
    image = image.crop(box) if box else image

    return fold(image.resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA'), 48).convert('RGB')


def finished(piece):
    return no_pink(despeckled(trimmed(piece), 12))


def column_cut(name, ranges, ground=0):
    image = np.asarray(keyed(name)).copy()
    solid = image[..., 3] > 0
    bottom = int(np.nonzero(solid.any(axis=1))[0].max())
    image[bottom - ground + 1:] = 0
    whole = Image.fromarray(image, 'RGBA')

    return [finished(whole.crop((left, 0, right, whole.height))) for left, right in ranges]


def pieces_of(name, join=3, drop=()):
    return [finished(piece) for i, (_, piece) in enumerate(sheet_pieces(name, join=join)) if i not in drop]


def tall(piece, height):
    return trimmed(resized(piece, height / piece.height))


def own_haze(image, amount, colour, ground=0.0, from_row=100, to_row=190):
    values = array(hazed(image, amount, colour, ground=ground, from_row=from_row, to_row=to_row))
    values[np.asarray(image)[..., 3] == 0] = 0

    return picture(values)


def laid(width, pieces_at, base, zone, haze, ground=0.0):
    layer = strip(width, [(piece, x, base) for piece, x in pieces_at])

    return fold(own_haze(layer, haze, AIR[zone], ground=ground), 48)


def ragged_ends(image, columns=40, seed=4):
    rng = np.random.default_rng(seed)
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    top = int(np.nonzero(solid.any(axis=1))[0].min())
    depth = values.shape[0] - top
    for side in (0, 1):
        for i in range(columns):
            x = i if side == 0 else values.shape[1] - 1 - i
            cut = int(depth * (1 - i / columns) * (0.7 + 0.3 * rng.random()))
            values[:top + cut, x] = 0

    return Image.fromarray(values, 'RGBA')


def far(name, zone, haze, height, mirrored=False):
    # a short strip runs on in its own mirror image, so it is wider than the screen
    land = trimmed(pv.grounded(despeckled(pv.solid_only(keyed(name)), 600)))
    band = no_pink(tall(land, height))
    at = [(band, 0, FAR_BASE)] + ([(pv.mirrored(band), band.width, FAR_BASE)] if mirrored else [])
    layer = strip(band.width * (2 if mirrored else 1), at)

    return fold(feathered(ragged_ends(own_haze(layer, haze, AIR[zone], ground=0.25, from_row=110, to_row=FAR_BASE))), 48)


def rimmed_front(pieces_at, width):
    dark = [(upper_left_lit(leaned(piece, (22, 40, 44), 0.35)), x) for piece, x in pieces_at]

    return fold(strip(width, [(piece, x, FRONT_BASE) for piece, x in dark]), 40)


def upper_left_lit(piece, step=1.2):
    values = np.asarray(piece.convert('RGBA')).astype(float)
    solid = values[..., 3] > 0
    left_open = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    top_open = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1, :]
    edge = left_open | top_open
    values[edge, :3] = np.minimum(values[edge, :3] * step, 255)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def skies():
    return {
        'back-road': sky('bk-sky-road'),
        'back-heath': sky('bk-sky-heath'),
        'back-roof': sky('bk-sky-roof'),
        'back-cellar': plate('back-cellar-calm'),
        # the designer's long back wall, a bay per room, drawn once
        'back-cellar-long': Image.open(ART / 'back-cellar-long.png').convert('RGB'),
    }


FEATHERED = ('road-far', 'heath-far')


def feathered(image, width=40):
    # a far ridge's left end shows inside the screen, so it fades into the haze instead of stepping
    values = array(image)
    values[:, :width, 3] *= np.linspace(0, 1, width)[None, :]

    return picture(values)


def layers():
    import bk_layers

    out = bk_layers.layers()

    out = {name: feathered(image) if name in FEATHERED else image for name, image in out.items()}
    out['heath-far'] = sunk(out['heath-far'])
    out['heath-near'] = without(out['heath-near'], 474, 512)

    return out


def sunk(image, width=120, depth=20):
    # so no upright step shows where the far ridge's left end fades
    values = array(image)
    out = values.copy()
    for x in range(width):
        drop = round(depth * (1 - x / width))
        out[:, x] = 0
        out[drop:, x] = values[:values.shape[0] - drop, x]
        out[:, x, 3] *= x / width

    return picture(out)


def without(image, left, right):
    # takes out the rose arch that read as a ladder
    values = array(image)
    values[:, left:right, 3] = 0

    return picture(values)
