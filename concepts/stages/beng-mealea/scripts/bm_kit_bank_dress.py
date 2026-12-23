"""What the zone's builder sets by hand on the old bank: the shore of fallen laterite in front of the place where
the river comes in under it, and grass that hangs longer than the kit's own.

    python bm_kit_bank_dress.py          # into the game, dress/moat-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_inks import LEAF, WATER
from bm_kit_atlas import stacked
from bm_kit_bank import GREEN, SOIL, STONES
from bm_kit_bank_laterite import block, lump, stone_tones
from bm_kit_grass import tufts
from bm_kit_heap_pack import Field, grown
from bm_kit_matter import calmed, noise, paint

FACE = dict(base=2.95, own=0.5, round=0.7, rough=0.4, grain=(3.4, 2.6), fine=0.05, edge=2.0, broken=0.55, low=1.0, gap=0.4, sunk=0.4, faint=0.55)
ROOM = 30
# the shore: lumps as they rolled down, the last ones first, (row, column, wide, tall, angle, a cut block or not,
# how dark). Its last row is the screen's own foot, its first two over the walk line of a low bank
SHORE = (
    (28, 60, 11, 6, 8, False, 0.9), (26, 49, 15, 10, -9, False, 0.5), (18, 42, 9, 6, 12, False, 0.5), (27, 34, 19, 12, 6, True, 0.4),
    (17, 31, 14, 9, 17, True, 0.1), (11, 22, 11, 8, -14, False, 0.1), (24, 17, 18, 13, -8, False, 0.3), (15, 11, 17, 11, 9, True, 0),
    (26, 4, 10, 9, 4, False, 0.5), (6, 9, 10, 7, 20, False, -0.1),
)
REEDS = ((53, 24, 0.3), (56, 18, -0.2), (57, 27, 0.5), (47, 14, -0.4))
# grass over the kerb, (how wide, how long each of its locks is)
SHAGS = {'shag-0': (18, (5, 9, 14, 11, 6)), 'shag-1': (11, (4, 12, 7)), 'shag-2': (27, (4, 8, 6, 13, 17, 10, 5))}


def shore():
    width, random = 70, np.random.default_rng(11)
    field = Field((width + 20, ROOM + 20))
    for row, column, wide, tall, angle, cut, _ in SHORE:
        field.put((block if cut else lump)(wide, tall, angle, random), (row + 10, column + 10))

    tones = stone_tones(field, dict(FACE, base=3.1, edge=1.8), 12)
    dark = np.array([stone[-1] for stone in SHORE])[np.maximum(field.labels, 0)]
    rows = np.arange(ROOM + 20)[:, None] - 10
    solid = field.labels >= 0
    # the lower a stone lies, the wetter and the darker it is
    tones = calmed(np.where(solid, np.maximum(tones - dark - np.clip(rows - 18, 0, 12) * 0.06, 0.4), np.nan))
    # what lies open between two lumps is dark: only the outline of the whole heap is seen against the water
    inside = np.logical_or.accumulate(solid, 0) & np.logical_or.accumulate(solid[:, ::-1], 1)[:, ::-1] & (rows < ROOM)
    joints = (grown(solid) | inside) & ~solid
    art = stacked(paint(np.where(joints, 0.2, np.nan), STONES), paint(tones, STONES))[10:10 + ROOM, 10:10 + width]

    return stacked(waterline(art), art, blades(width))


def waterline(art):
    """Where the lumps stand in the water: a pale line that breaks off now and then, and a darker one under it."""
    solid = art[..., 3] > 0
    height, width = solid.shape
    out = np.full((height, width), np.nan)
    for row in range(10, height):
        ends = np.flatnonzero(solid[row])
        if len(ends) and ends[-1] + 3 < width and row % 7 not in (3, 4):
            out[row, ends[-1] + 1:ends[-1] + 2 + row % 3] = 5 if row % 7 < 2 else 3

    return paint(out, WATER['moat'])


def blades(width):
    """Reeds that grow at the edge of it, each one stroke that bends over."""
    out = np.full((ROOM, width), np.nan)
    for x, tall, lean in REEDS:
        for step in range(tall):
            share = step / tall
            column = round(x + lean * 9 * share ** 2.2)
            row = ROOM - 1 - step
            if 0 <= column < width:
                out[row, column] = 1.6 + share * 3.2
                if share < 0.55 and column + 1 < width:
                    out[row, column + 1] = 0.9

    return paint(out, LEAF['moat'])


def shag(width, locks, seed):
    """A tussock on the edge: its locks down the face, the longest in the middle, its short blades up."""
    random = np.random.default_rng(seed)
    out = np.full((40, width), np.nan)
    apart = width / len(locks)
    for i, long in enumerate(locks):
        middle = (i + 0.5) * apart + random.uniform(-0.5, 0.5)
        lean = random.uniform(-0.12, 0.16)
        for step in range(long):
            share = step / long
            half = max(0.5, apart * 0.75 * (1 - share ** 1.6))
            for x in range(int(np.ceil(middle + lean * step - half)), int(middle + lean * step + half) + 1):
                if 0 <= x < width:
                    side = (x - middle - lean * step) / half
                    out[16 + step, x] = np.interp(share, (0, 0.3, 1), (4.9, 3.5, 1.4)) - max(0, side) * 0.9 + random.uniform(-0.3, 0.3)

    spots = [int((i + 0.5) * apart) for i in range(0, len(locks), 2)]

    return paint(tufts(out, dict(blades=(3, 5), tall=(2, 5), spread=1.8, tip=4.8, root=1), seed + 1, False, spots), GREEN)


def clod():
    """Earth with a lump in it that came down with its turf still on."""
    field = Field((40, 30))
    random = np.random.default_rng(4)
    for row, column, wide, tall in ((15, 14, 12, 8), (18, 23, 8, 6)):
        field.put(lump(wide, tall, random.uniform(-8, 8), random), (row, column))

    solid = field.labels >= 0
    mound = grown(solid, 2)
    soil = np.where(mound & (np.arange(30)[:, None] > 11), 2 + noise((40, 32), (7, 4), 5)[:30] * 0.8, np.nan)
    art = stacked(paint(calmed(soil), SOIL), paint(calmed(np.where(solid, stone_tones(field, dict(FACE, base=2.9), 6), np.nan)), STONES))
    turf = np.full((30, 40), np.nan)
    for x in range(8, 28):
        top = 10 + round(abs(x - 17) * 0.12)
        long = 3 + int(random.choice((0, 1, 2, 3)))
        turf[top:top + long, x] = np.linspace(4.8, 1.4, long)

    return stacked(art, paint(turf, GREEN))


def pieces():
    made = {name: shag(*plan, 30 + i) for i, (name, plan) in enumerate(SHAGS.items())}

    return {**made, 'bank-foot': shore(), 'clod': clod()}


def trimmed(art):
    rows, columns = np.nonzero(art[..., 3])

    return Image.fromarray(art[rows.min():rows.max() + 1, columns.min():columns.max() + 1])


if __name__ == '__main__':
    for name, art in pieces().items():
        picture = trimmed(art)
        save(picture, f'backdrops/beng-mealea/dress/moat-kit-{name}.png', 24)
        print(name, picture.size)
