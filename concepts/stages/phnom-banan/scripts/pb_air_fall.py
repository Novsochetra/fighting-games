"""Falling water as loops: a body that repeats downward, the lip it spills over and the foam where it
lands, 4, 8, 16 and 32 wide, `clear` (the river's channel, the springs and rimstone: jade and cream) and
`cold` (the fall under the hill: white and slate blue); and the drips: a bead that swells on the rock,
the drop, its little splash and its ring. Falls are from Neak Pean's np_air_water.py.

    air-fall-<tone>-<w>, -<w>-b   <w> x 48, repeated downward
    air-lip-<tone>-<w>-0..3       <w + 4> x 6       air-foam-<tone>-<w>-0..3   <w + 16> x 12
"""
import numpy as np

from pb_air_tools import inked, picture

TONES = {
    'clear': {'white': (252, 250, 232), 'pale': (206, 232, 202), 'body': (140, 192, 164), 'deep': (92, 150, 134), 'alpha': 160},
    'cold': {'white': (246, 252, 250), 'pale': (196, 226, 232), 'body': (130, 176, 192), 'deep': (84, 128, 152), 'alpha': 150},
}
WIDTHS = (4, 8, 16, 32)
TILE = 48


def stroke(out, x, y, length, colour, alpha):
    rows = np.arange(y, y + length) % out.shape[0]
    out[rows, x] = (*colour, alpha)


def fall(tone, width, seed=3):
    """Threads of water over a thin sheet, each column its own tone, long strokes of light running
    in a few of them; the outer columns torn, so it has no ruled side."""
    rng = np.random.default_rng(seed + width)
    body = tone['alpha']
    out = np.zeros((TILE, width, 4))
    tones = [(*tone['body'], body), (*tone['pale'], min(255, body + 40)), (*tone['deep'], body * 3 // 4), (*tone['body'], body)]
    at, last = 0, 0
    while at < width:
        wide = int(rng.integers(1, 4))
        last = (last + int(rng.integers(1, 4))) % 4
        out[:, at : at + wide] = tones[last]
        at += wide

    if width > 16:
        for gap in rng.choice(np.arange(4, width - 4), width // 14, replace=False):
            out[:, gap] = (*tone['deep'], body // 5)

    for x in rng.permutation(width)[: max(2, int(width * 0.5))]:
        top = int(rng.integers(TILE))
        stroke(out, x, top, int(rng.integers(10, 22)), tone['pale'], 235)
        stroke(out, x, top + 4, int(rng.integers(4, 10)), tone['white'], 252)

    for edge in (0, width - 1):
        top = int(rng.integers(TILE))
        out[:, edge] = (*tone['pale'], body * 0.55)
        for start in (top, top + 17, top + 31):
            stroke(out, edge, start, int(rng.integers(4, 12)), tone['white'], 220)
            stroke(out, edge, start + 12, 4, tone['deep'], 0)

    return picture(out)


def lip(tone, width, frame):
    """The water bending over its stone: a bright rounded edge a little wider than the fall."""
    full = width + 4
    out = np.zeros((6, full, 4))
    out[1, 2:-2] = (*tone['white'], 255)
    out[2, 1:-1] = (*tone['white'], 240)
    out[3, 1:-1] = (*tone['pale'], 225)
    out[4, 2:-2] = (*tone['pale'], 170)
    out[5, 2:-2:2] = (*tone['body'], 130)
    out[0, 3 + frame % 3 : full - 3 : 4] = (*tone['pale'], 190)
    out[2, 2 + (frame * 3) % 5 : full - 2 : 7] = (*tone['body'], 255)

    return picture(out)


def puff(out, cx, cy, radius, colour, alpha):
    y, x = np.mgrid[0 : out.shape[0], 0 : out.shape[1]]
    out[(x - cx) ** 2 + (y - cy) ** 2 <= radius**2] = (*colour, alpha)


def foam(tone, width, frame, seed=9):
    """Boiling white where a fall lands, its water line on row 8: round puffs that swell by turns and a
    few drops thrown clear."""
    full = width + 16
    out = np.zeros((12, full, 4))
    rng = np.random.default_rng(seed + width)
    count = max(3, width // 3)
    spots = 6 + (np.arange(count) + 0.5) * (full - 12) / count
    for i, spot in enumerate(spots):
        swell = (frame + i * 3) % 4
        radius = 1.0 + 0.55 * (swell in (1, 2)) + rng.uniform(0, 1.0)
        puff(out, spot, 8.6 - (swell == 2), radius + 0.8, tone['body'], 185)
        puff(out, spot, 8 - (swell == 2), radius, tone['pale'], 245)
        puff(out, spot - 0.6, 7.4 - (swell == 2), radius * 0.55, tone['white'], 255)

    for i in range(3 + width // 8):
        phase = (frame + i) % 4
        x = int((rng.uniform(0, 1) * (full - 4) + 2 + (phase - 1.5) * (1 if i % 2 else -1)) % full)
        y = int(5 - rng.uniform(0, 3) - (1, 3, 2, 0)[phase])
        out[max(0, y), x] = (*tone['white'], 230 if phase < 3 else 120)

    out[9, 2 + frame % 2 : -2 : 3] = (*tone['white'], 200)

    return picture(out)


DRIP = {'w': (240, 252, 248), 'p': (176, 216, 214), 'b': (108, 160, 172, 220)}
BEADS = [['.p.'], ['.p.', '.w.'], ['.p.', 'pwb', '.b.'], ['.p.', '.p.', 'pwb', 'pbb', '.b.']]
DROP = ['p', 'p', 'w', 'w', 'b']
PLIPS = [
    ['...w...', '..wpw..', '.bpppb.'],
    ['w.....w', '.p.w.p.', '..bpb..'],
    ['p.....p', '.......', '.bbbbb.'],
]


def drip_ring(frame):
    """A small ring that opens where a drop went in."""
    out = np.zeros((5, 21, 4))
    reach, fade = 3 + frame * 2.3, 230 - frame * 55
    for i in range(72):
        turn = i / 72 * 2 * np.pi
        x, y = int(round(10 + reach * np.cos(turn))), int(round(2 + min(2, 0.6 + frame * 0.6) * np.sin(turn)))
        out[y, x] = (*(DRIP['w'] if y >= 2 else DRIP['p']), fade if y >= 2 else fade * 0.55)

    return picture(out)


def build():
    out = {f'air-bead-{i}': inked(rows, DRIP) for i, rows in enumerate(BEADS)}
    out['air-drop'] = inked(DROP, DRIP)
    out |= {f'air-plip-{i}': inked(rows, DRIP) for i, rows in enumerate(PLIPS)}
    out |= {f'air-ripple-{i}': drip_ring(i) for i in range(4)}
    for name, tone in TONES.items():
        for width in WIDTHS:
            out[f'air-fall-{name}-{width}'] = fall(tone, width)
            out[f'air-fall-{name}-{width}-b'] = fall(tone, width, seed=17)
            for frame in range(4):
                out[f'air-lip-{name}-{width}-{frame}'] = lip(tone, width, frame)
                out[f'air-foam-{name}-{width}-{frame}'] = foam(tone, width, frame)

    return out
