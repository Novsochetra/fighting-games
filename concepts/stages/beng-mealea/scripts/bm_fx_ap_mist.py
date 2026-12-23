"""The mist that comes up over the court when the Ap is half beaten: two rows of low banks that tile sideways
and slide by each other. Each is a run of small humps, no two alike and here and there none at all, lit on
their backs and dithered into the shade under them, and it ends on the floor in loose wisps, never in a line.
`FLOOR` is the row of each that lies on the floor's top row (render/fx/ap-mist.js)."""
import numpy as np
from PIL import Image

from bm_ap_inks import COLOURS, FACE_INKS
from bm_fx_tools import rough
from bm_glow import threshold

WIDE = 512
BODY, BACK = COLOURS[FACE_INKS[1]], COLOURS[FACE_INKS[2]]
# how high it is, the row on the floor, how far apart two humps are, how wide and how high each is, how much
# of it is there, and how many wisps trail from it
BANKS = {
    'ap-mist-far': dict(high=26, floor=20, apart=(8, 19), half=(8, 17), rise=(6, 13), cover=0.62, wisps=16, seed=5),
    'ap-mist-near': dict(high=22, floor=10, apart=(10, 27), half=(7, 15), rise=(3, 7), cover=0.7, wisps=34, seed=11),
}
FLOOR = {name: bank['floor'] for name, bank in BANKS.items()}
# how strongly it covers what is behind it
COVER = 150


def humps(dice, bank):
    """How high the bank stands over the floor in each column."""
    x = np.arange(WIDE)
    top = np.zeros(WIDE)
    at = 0
    while at < WIDE - bank['apart'][0]:
        half, rise = dice.uniform(*bank['half']), dice.uniform(*bank['rise'])
        off = np.abs((x - at + WIDE / 2) % WIDE - WIDE / 2) / half
        top = np.maximum(top, rise * np.clip(1 - off ** 2, 0, 1) ** 0.8)
        # now and then the bank opens
        at += dice.uniform(*bank['apart']) * (1.9 if dice.random() < 0.16 else 1)

    return top


def trailing(dice, bank, cover):
    """The wisps it ends in: flat threads that thin to both ends, fewer the lower they lie."""
    low = bank['high'] - bank['floor'] - 1
    for _ in range(bank['wisps']):
        row = bank['floor'] + 1 + int(low * dice.random() ** 1.6)
        start, long = dice.integers(WIDE), dice.integers(10, 34)
        along = np.linspace(-1, 1, long)
        columns = (start + np.arange(long)) % WIDE
        for down, thick in ((0, 1), (1, 0.45)):
            if row + down < bank['high']:
                thread = 0.95 * thick * np.clip(1.3 * (1 - np.abs(along) ** 1.5), 0, 1)
                cover[row + down, columns] = np.maximum(cover[row + down, columns], thread)


def bank_of(bank):
    dice = np.random.default_rng(bank['seed'])
    size = bank['high'], WIDE
    rows = np.arange(bank['high'])[:, None]
    top = humps(dice, bank)
    # the air in it lies in level layers, and the wind has torn them
    torn = rough(WIDE, bank['high'], (34, 2.6), bank['seed'])
    # how far under its back each pixel is, and how far over its ragged foot
    under = rows - (bank['floor'] - top)[None]
    over = bank['floor'] + 1.6 * rough(WIDE, 1, (19, 1), bank['seed'] + 1) - rows
    solid = np.clip(under / 4 + 0.25, 0, 1) * np.clip(over / 4 + 0.3, 0, 1) * (top > 0.6)
    cover = np.clip(solid * (bank['cover'] + 0.62 * torn), 0, 1)
    trailing(dice, bank, cover)

    grid = threshold(*size)
    lit = np.clip(1.15 - under / 5, 0, 1) * (rows <= bank['floor'])
    out = np.zeros((*size, 4), np.uint8)
    out[..., :3] = np.where((lit > np.roll(grid, 1, axis=1))[..., None], BACK, BODY)
    out[..., 3] = np.where(cover > grid, COVER, 0)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def pictures():
    return {name: bank_of(bank) for name, bank in BANKS.items()}
