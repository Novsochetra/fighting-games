"""The raiders' timber landing in the pale pocket of the chimney, the guide posts that run the whole way
up, and the small lit niche with its candles."""
import numpy as np

from pb_art import painting, trimmed
from pb_rides_draw import (BAMBOO, GOLD, HEMP, IRON, TIMBER, coloured, from_letters, lashing, rope, round_timber, set_on, stamp)
from pb_rides_matter import CREAM, OCHRE

# guide posts: their columns, and how thick
GUIDES, THICK = (271, 387), 7
FLAME = {'o': GOLD[1], 'f': GOLD[2], 'y': GOLD[3], 'w': GOLD[4], 'k': IRON[0], 'i': IRON[1], 'j': IRON[2], 'l': IRON[3], 'g': HEMP[2]}
LANTERN = ['...ggg...', '..g...g..', '..kkkkk..', '.kiijjlk.', '..kjjlk..', '.kyywwyk.', 'k.yfwwy.k', 'k.yffwy.k', 'k.yffwy.k', '.kyffyyk.', '..kjjlk..', '.kiijjlk.', '.kkkkkkk.']
CANDLE = ['.w.', '.y.', 'cCs', 'cCs', 'cCs', 'cCs', 'cCs']


def floor(wide, seed):
    """Boards on their edge: ends of every width, lit along the top, over one long round beam."""
    random = np.random.default_rng(seed)
    tones, x = np.full((6, wide), np.nan), 0
    while x < wide:
        board = min(int(random.integers(9, 18)), wide - x)
        own = random.normal(0, 0.4)
        tones[:, x:x + board] = np.array((6.4, 4.4, 3.8, 3.2, 2.4, 0.6))[:, None] + own + random.normal(0, 0.3, (6, board))
        tones[1:, x + board - 1] = 0.6
        x += board
    out = np.zeros((14, wide, 4), np.uint8)
    out[:6] = coloured(tones, TIMBER)

    return stamp(out, round_timber(wide - 6, 7, seed + 1, 3.0, upright=False), 3, 6)


def strut(across, down, thick=5):
    """A brace from under the floor's outer end back into the rock: `across` may lean either way."""
    wide = abs(across) + thick
    tones = np.full((down, wide), np.nan)
    for row in range(down):
        share = row / down
        start = round(share * abs(across)) if across > 0 else round((1 - share) * abs(across))
        tones[row, start:start + thick] = np.interp(np.arange(thick) / (thick - 1), (0, 0.3, 1), (4.6, 4.0, 1.4))
        tones[row, start + thick - 1] = 0.2
        tones[row, start] = 0.8

    return coloured(tones, TIMBER)


def sacks():
    """The guano sacks heaped at the foot of the painted station."""
    heap = np.asarray(trimmed(painting('hoist-stations', None, 24))).astype(int)[59:82, 37:72]
    red, blue = heap[..., 0], heap[..., 2]
    ys, xs = np.mgrid[0:23, 0:35]
    # a windlass stands behind them there: only what is of the heap's own colour, inside its slope, stays
    slope = (np.abs(xs - 19) < 6 + ys * 0.72) & (red > blue + 6)

    return np.where(slope[..., None], heap, 0).astype(np.uint8)


def landing(picture, left, right, row, inner):
    """A floor from `left` to `right` on row `row`, braced back into the rock on its `inner` side."""
    lean = 26
    for x in (left + 14, right - 44) if inner == 'left' else (left + 14, right - 44):
        set_on(picture, strut(-lean if inner == 'left' else lean, 34), x, row + 12)
    set_on(picture, floor(right - left, left), left, row)


def lantern(picture, x, row, drop=0):
    """A storm lantern on its cord, `drop` rows under what it hangs from."""
    if drop:
        stamp(picture, rope(drop, 2), x + 3, row - drop)

    return set_on(picture, from_letters(LANTERN, FLAME), x, row)


def post(picture, x, top, foot, thick=6, seed=3):
    set_on(picture, round_timber(foot - top, thick, seed, 3.7), x, top)

    return stamp(picture, lashing(thick, 3), x - 1, top + 5)


def guide_post(height, seed):
    """One squared post, pieced together: a slanted joint now and then, a rope wound where it holds."""
    random = np.random.default_rng(seed)
    out = np.zeros((height, THICK + 2, 4), np.uint8)
    stamp(out, round_timber(height, THICK, seed, 3.4), 1, 0)
    row = int(random.integers(20, 60))
    while row < height - 16:
        for step in range(THICK):
            out[row + step // 2, 1 + step, :3] = TIMBER[0]
            out[row + 1 + step // 2, 1 + step, :3] = TIMBER[5]
        stamp(out, lashing(THICK, int(random.integers(2, 5))), 0, row + 7)
        row += int(random.integers(76, 150))

    return out


def guides(picture, seed=5, first=0):
    """The two posts for the hoist to run between, from the Deep to the top, held off the rock by short
    beams: nothing across them anyone could climb."""
    random = np.random.default_rng(seed)
    for number, x in enumerate(GUIDES):
        row = int(random.integers(30, 80))
        while row < picture.shape[0] - 20:
            inward = -20 if number == 0 else THICK - 2
            set_on(picture, round_timber(22, 6, row, 3.0, upright=False), x + inward, row + 1)
            row += int(random.integers(150, 230))
        set_on(picture, guide_post(picture.shape[0], seed + number), x - 1, first)

    return picture


def niche(wide=44, tall=50):
    """A small arched hollow in the limestone, warm inside, with candles on its sill and a bowl of
    lotus buds between them."""
    y, x = np.mgrid[0:tall, 0:wide]
    middle, half = (wide - 1) / 2, wide / 2 - 6
    arch = tall - 12
    over = np.where(y < half * 1.25, ((x - middle) / half) ** 2 + ((y - half * 1.25) / (half * 1.15)) ** 2, np.abs(x - middle) / half)
    inside = (over < 1) & (y < arch)
    rim = (over < 1.42) & (y < arch) & ~inside
    glow = np.hypot(x - middle, (y - arch + 8) * 0.8)

    out = np.zeros((tall, wide, 4), np.uint8)
    back = 5.6 - glow / 6.2 - (x > middle + half * 0.55) * 0.7
    out[inside] = coloured(np.where(inside, back, np.nan), OCHRE)[inside]

    edge = np.interp(x - middle, (-half, 0, half), (6.6, 6.2, 3.4)) - np.where(over < 1.14, 2.6, 0)
    out[rim] = coloured(np.where(rim, edge, np.nan), CREAM)[rim]

    sill = np.full((8, wide), np.nan)
    sill[:] = np.array((7.4, 6.2, 5.2, 4.4, 3.8, 3.0, 2.2, 1.2))[:, None] + np.sin(np.arange(wide) / 2.2)[None] * 0.4
    out[arch:arch + 8] = coloured(sill, CREAM)

    inks = {**FLAME, 'c': CREAM[7], 'C': CREAM[8], 's': OCHRE[5]}
    for at, drop in ((10, 0), (14, 3), (27, 2), (31, 0), (22, 4)):
        stamp(out, from_letters(CANDLE[: 7 - drop], inks), at, arch - 7 + drop)
    stamp(out, from_letters(['.p.p.', 'pwpwp', '.gpg.', 'bbbbb', '.bbb.'], {'p': (236, 160, 150), 'w': (252, 226, 206), 'g': (96, 124, 74), 'b': BAMBOO[3]}), 17, arch - 5)

    return out
