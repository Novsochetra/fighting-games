"""What moves in the Moat and Causeway's court, frame by frame, out of its still pieces:

    dress/mo-candle-row-*.png   a row of offering candles, each flame on its own beat
    dress/mo-niche-*.png        the candle niche, its three flames
    dress/mo-culvert-flame-*.png   the flame of the candle in the culvert's niche
    dress/mo-pots-*.png         the pots of offerings, their sticks smoking
    dress/mo-incense-*.png      the round incense pot, a thread of smoke going up off it
    dress/mo-grass-sway-*.png, mo-reeds-sway-*.png, mo-creeper-*.png   leaning and coming back

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_stir.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb

DRESS = GAME / 'dress'
# a flame's rows from its tip down, by how it stands: `.` nothing, then deep, amber, gold and white
STANDS = [
    ['.a', 'da', 'ag', 'gw', 'ww'],
    ['..', 'a.', 'ag', 'gw', 'ww'],
    ['a.', 'ad', 'ga', 'wg', 'ww'],
    ['..', '.a', 'da', 'ag', 'gw'],
]
FLAME = {'d': '#c8602a', 'a': '#f09a38', 'g': '#ffcc6a', 'w': '#fff4cc'}
WAX, WICK = '#e8dcb8', '#5a4636'
SMOKE = ['#c8ccba', '#a4b0a6', '#84948e']
BREATHS = 8


def still(name):
    """a piece as it is, but for its blacks, which are the zone's dark clay"""
    values = np.asarray(Image.open(DRESS / f'{name}.png').convert('RGBA')).astype(np.float64)
    values[(values[..., 3] == 255) & (values[..., :3].max(axis=2) < 32), :3] = rgb('#3a2427')

    return values


def raised(values, rows):
    """the same picture with that many clear rows over it"""

    return np.vstack([np.zeros((rows, values.shape[1], 4)), values])


def flame(values, at, stand, rows=5):
    """`at` the left of its foot; `rows` of it, a small one without its tip's rows"""
    x, foot = at
    for i, line in enumerate(STANDS[stand % len(STANDS)][5 - rows:]):
        for dx, mark in enumerate(line):
            if mark != '.':
                values[foot - rows + 1 + i, x + dx] = (*rgb(FLAME[mark]), 255)


def smoke(values, root, tall, breath):
    """a thread that wavers more the higher it is, thins, and breaks up at its end"""
    x, foot = root
    for step in range(tall):
        share = step / tall
        across = round(share * 3.4 * np.sin(step / 3.6 - breath * 2 * np.pi / BREATHS) + share * 2)
        broken = (step + breath * 2) % 8 < share * 9 - 2.5
        row = foot - step
        if row >= 0 and not broken and 0 <= x + across < values.shape[1]:
            values[row, x + across] = (*rgb(SMOKE[min(2, int(share * 3.2))]), 255)


def candle_row(breath):
    """the painted candles were black at their wicks and their flames all one shape"""
    values = raised(still('of-candles'), 3)
    # x and the row the wax starts at, a stump or two burnt lower than the rest
    values[:9, :] = 0
    for i, (x, top) in enumerate([(6, 6), (10, 7), (14, 5), (18, 7), (21, 6), (25, 8)]):
        for row in range(top, 9):
            values[row, x:x + 2] = (*rgb(WAX), 255)
            values[row, x + 2] = (*rgb('#b8a888'), 255)

        values[top, x:x + 2] = (*rgb('#d0b888'), 255)
        flame(values, (x, top - 1), breath + i * 3 + i // 2, rows=4 if i % 2 else 5)

    return values


def niche(breath):
    values = still('mo-niche')
    # the painted flames first, back to the niche's dark
    values[7:12, 4:16] = (*rgb('#2a2630'), 255)
    values[12:14, 4:16] = (*rgb('#6c3a30'), 255)
    for i, (x, foot) in enumerate([(5, 9), (9, 8), (13, 10)]):
        for row in range(foot + 1, 14):
            values[row, x:x + 2] = (*rgb(WAX if row < 12 else '#c8a884'), 255)

        flame(values, (x, foot), breath + i * 2 + 1, rows=3)

    return values


# a broader one, seen across the water
BROAD = [
    ['.a.', '.g.', 'aga', 'gwg', '.w.'],
    ['...', '.a.', 'agd', 'gwg', '.w.'],
    ['a..', '.a.', 'agg', 'gwa', '.w.'],
    ['...', '..a', 'dga', 'gwg', '.w.'],
]


def culvert_flame(breath):
    values = np.zeros((5, 3, 4))
    for y, line in enumerate(BROAD[breath]):
        for x, mark in enumerate(line):
            if mark != '.':
                values[y, x] = (*rgb(FLAME[mark]), 255)

    return values


def pots(breath):
    values = raised(still('of-pots'), 18)
    # what the painting had over the bowl was neither flame nor smoke
    values[18:25, 9:21] = 0
    for x, top, lean in ((12, 20, -1), (15, 18, 0), (18, 21, 1)):
        for row in range(top, 25):
            values[row, x + (lean if row < (top + 25) // 2 else 0)] = (*rgb('#a07a50'), 255)

        ember = '#ffb050' if (breath + x) % 4 < 2 else '#e0702c'
        values[top, x + lean] = (*rgb(ember), 255)

    smoke(values, (15, 17), 17, breath)
    smoke(values, (19, 20), 12, breath + 3)
    values[21:28, 4:8] = 0
    for row in range(26, 31):
        values[row, 5:7] = (*rgb(WAX), 255)

    flame(values, (5, 25), breath // 2 + 1)

    return values


def incense(breath):
    values = raised(still('of-incense'), 22)
    values[22:25, 3:8] = 0
    smoke(values, (6, 24), 24, breath)
    smoke(values, (9, 28), 16, breath + 4)

    return values


def leaning(values, lean, *, hung=False, spare=3):
    """rows moved sideways, most at the free end: the top of what grows, the foot of what hangs"""
    height, width = values.shape[:2]
    out = np.zeros((height, width + 2 * spare, 4))
    for y in range(height):
        free = y / height if hung else (height - 1 - y) / height
        over = spare + round(lean * free ** 1.4)
        out[y, over:over + width] = values[y]

    return out


def saved(values, name):
    Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA').save(DRESS / f'{name}.png', optimize=True)


BREATHING = {
    'mo-candle-row': (candle_row, 4), 'mo-niche': (niche, 4), 'mo-culvert-flame': (culvert_flame, 4), 'mo-pots': (pots, BREATHS),
    'mo-incense': (incense, BREATHS),
}
SWAYING = {'mo-grass-sway': ('mo-grass', False), 'mo-reeds-sway': ('mo-reeds', False), 'mo-creeper': ('fall-32', True)}

if __name__ == '__main__':
    for NAME, (DRAWN, COUNT) in BREATHING.items():
        for FRAME in range(COUNT):
            saved(DRAWN(FRAME), f'{NAME}-{FRAME}')
    for NAME, (FROM, HUNG) in SWAYING.items():
        for FRAME in range(4):
            saved(leaning(still(FROM), FRAME * (0.9 if HUNG else 1.1), hung=HUNG), f'{NAME}-{FRAME}')
    print('stirred')
