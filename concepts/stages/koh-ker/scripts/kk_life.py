"""Small life for Koh Ker's still dressing: the flames of its candles, lamps and cook fire flicker
in two frames, the second with each flame's tip a pixel higher and its body a step brighter, as
Preah Vihear's braziers do (build spec 0.8, review round 1).
"""
from pathlib import Path

import numpy as np
from PIL import Image

DRESS = Path(__file__).resolve().parent.parent / 'out/dress'
FLAMES = ['rd-candles', 'rd-lamp', 'rd-cookfire', 'mt-candles', 'tp-candles']


def flame_mask(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (values[..., 3] > 0) & (red > 200) & (green > 120) & (blue < 140)


def flickered(image):
    values = np.asarray(image).copy()
    flame = flame_mask(values)
    out = values.copy()
    for x in range(values.shape[1]):
        rows = np.nonzero(flame[:, x])[0]
        if len(rows) and rows[0] > 0:
            out[rows[0] - 1, x] = values[rows[0], x]
    out[flame, :3] = np.minimum(255, values[flame, :3].astype(int) + 18)

    return Image.fromarray(out, 'RGBA')


def flames():
    return {f'{name}-1': flickered(Image.open(DRESS / f'{name}.png').convert('RGBA')) for name in FLAMES}


def keyed_piece(name, index, height, box=None):
    import kk_key
    from kk_cut import despeckled, fold, resized, sheet_pieces, trimmed

    source = kk_key.keyed(name, box) if box else kk_key.keyed(name)
    found = trimmed(sheet_pieces(name, source=source)[index][1]) if index is not None else trimmed(source)
    piece = despeckled(trimmed(resized(found, height / found.height)), 4)

    return fold(piece, 24)


def bobbed(image):
    # the same piece a pixel lower: a leaf riding the water's swell
    out = Image.new('RGBA', (image.width, image.height + 1))
    out.alpha_composite(image, (0, 1))

    return out


def life():
    lotus = Image.open(DRESS / 'mt-lotus.png').convert('RGBA')
    still = Image.new('RGBA', (lotus.width, lotus.height + 1))
    still.alpha_composite(lotus, (0, 0))

    return {
        'mt-egret': keyed_piece('kk-life-birds', None, 22, (440, 400, 590, 700)),
        'mt-egret-up': keyed_piece('kk-life-birds', None, 20, (590, 400, 800, 700)),
        'mt-monitor': keyed_piece('kk-life-critters', 0, 7),
        'mt-lotus-0': still,
        'mt-lotus-1': bobbed(lotus),
        'shoring': keyed_piece('kk-tile-supports', None, 64, (0, 0, 422, 768)),
    }
