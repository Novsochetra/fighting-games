"""Fire in two sizes, four frames each, standing on the last row with its root in the middle
column, so a frame may be laid on any wick. Drawn as they are, or added.

    flame-candle-0..3   7 x 11    candles, oil lamps
    flame-torch-0..3    17 x 24   torches, the hoist's signal; the painted flame, its tones filled in
    ember-0..3          24 x 34   sparks that rise off a fire
"""
import numpy as np

from pd_art import painting, pieces
from pd_fx_tools import FRAMES, array, drawn, picture

RED = (176, 44, 20)
RUST = (222, 78, 24)
AMBER = (246, 146, 36)
GOLD = (255, 200, 84)
CREAM = (255, 240, 184)
KEY = {'r': RED, 'o': RUST, 'a': AMBER, 'g': GOLD, 'c': CREAM, 'b': (74, 96, 122)}

CANDLE = [
    ['...o...', '...o...', '..oa...', '..oao..', '..aga..', '.oagao.', '.oagao.', '.ogcgo.', '..gcg..', '..aca..', '...b...'],
    ['.......', '....o..', '...oa..', '...ao..', '..oaao.', '..agao.', '.oagao.', '.ogcgo.', '.ogcgo.', '..aca..', '...b...'],
    ['...o...', '...oo..', '...ao..', '..oaa..', '..aga..', '..agao.', '.oggao.', '.ogcgo.', '..gcg..', '..aca..', '...b...'],
    ['.......', '..o....', '..ao...', '..oao..', '..oaa..', '.oagao.', '.oagao.', '.ogcgo.', '.ogcgo.', '..aca..', '...b...'],
]


def tones(piece):
    """The painting's three flat tones as five: a dark edge outside, gold between amber and cream."""
    pixels = array(piece)
    light = pixels[..., 0] * 0.3 + pixels[..., 1] * 0.59 + pixels[..., 2] * 0.11
    solid = pixels[..., 3] > 0
    kind = np.where(~solid, 0, np.where(light > 200, 4, np.where(light > 130, 3, 2)))
    near = [np.roll(kind, step, axis) for axis in (0, 1) for step in (1, -1)]
    core = np.max(near, axis=0)
    gold = (kind == 3) & (core == 4)
    colours = np.array([(0, 0, 0), RED, RUST, AMBER, CREAM], float)[kind]
    colours[gold] = GOLD

    return np.dstack([colours, np.where(solid, 255, 0)])


def painted():
    sheet = np.asarray(painting('fx-flame', None, 16, False)).copy()
    dark = sheet[..., :3].astype(int).sum(-1) < 150
    sheet[dark] = 0
    found = pieces(picture(sheet), gap=2, rows=True)

    return [tones(flame) for flame in found[:4]]


def set_on(pixels, width, height, root=None):
    """The flame on a canvas of its own, its root (the middle of its lowest rows) at the middle."""
    solid = pixels[-3:, :, 3].any(axis=0)
    middle = root if root is not None else round(np.flatnonzero(solid).mean())
    out = np.zeros((height, width, 4))
    for y, x in zip(*np.nonzero(pixels[..., 3])):
        row, column = height - pixels.shape[0] + y, x - middle + width // 2
        if 0 <= row and 0 <= column < width:
            out[row, column] = pixels[y, x]

    return out


def embers(frame, seed=3):
    out = np.zeros((34, 24, 4))
    rng = np.random.default_rng(seed)
    for i in range(9):
        age = (rng.random() + frame / FRAMES) % 1
        x = 12 + rng.uniform(-4, 4) + np.sin(age * 5 + i) * 4 * age
        y = round(33 - age * 32)
        if age < 0.95:
            tone = CREAM if age < 0.3 else GOLD if age < 0.55 else AMBER if age < 0.8 else RED
            out[y, int(np.clip(round(x), 0, 23))] = (*tone, 255)

    return out


def build():
    small = painted()
    out = {}
    for frame in range(FRAMES):
        out[f'flame-candle-{frame}'] = drawn(CANDLE[frame], KEY)
        out[f'flame-torch-{frame}'] = picture(set_on(small[frame], 17, 24))
        out[f'ember-{frame}'] = picture(embers(frame))

    return out
