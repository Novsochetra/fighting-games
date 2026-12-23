"""What time does to a stone: a corner knocked off, the line round it lost where the light falls, a stain
run down its face, moss sat on its shoulder. Everything carved goes through here, so nothing looks new."""
import numpy as np

from bm_kit_matter import noise
from bm_pieces import labelled
from bm_props_matter import blank, cleared_at

STONES = ('stone', 'odd_stone')
LINE_LIGHT = 0.13


def solid_in(out):
    return ~np.isnan(out.light)


def shifted(mask, down, right):
    """The mask moved, clear where it came from."""
    out = np.zeros_like(mask)
    height, width = mask.shape
    out[max(0, down):height + min(0, down), max(0, right):width + min(0, right)] = \
        mask[max(0, -down):height - max(0, down), max(0, -right):width - max(0, right)]

    return out


def beside(mask):
    """The pixels next to a mask, up, down, left and right."""
    return shifted(mask, 1, 0) | shifted(mask, -1, 0) | shifted(mask, 0, 1) | shifted(mask, 0, -1)


def bitten(out, gone):
    """`gone` taken away: raw pale stone where the break looks up, a dark line where it does not."""
    gone = gone & solid_in(out)
    cleared_at(out, gone)
    solid = solid_in(out)
    raw = solid & beside(gone)
    up = raw & shifted(gone, 1, 0)
    inner = solid & beside(raw) & ~raw
    out.light[inner] = np.clip(out.light[inner] + 0.12, 0.2, 1)
    out.light[raw] = 0.1
    out.light[up] = 0.88

    return out


def uncrumbed(out, least=12):
    """No crumb left in the air after a break."""
    labels, count = labelled(solid_in(out))
    for label in range(1, count + 1):
        if (labels == label).sum() < least:
            cleared_at(out, labels == label)

    return out


def chipped(out, *corners, seed=1):
    """Corners knocked off: each is (x, y, how far the break reaches)."""
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:out.height, 0:out.width]
    for left, top, reach in corners:
        jag = random.uniform(-0.8, 0.8, out.height)[:, None] + random.uniform(-0.4, 0.4, out.width)[None]
        bitten(out, np.abs(x - left) + np.abs(y - top) * 1.15 < reach + jag)

    return uncrumbed(out)


def sunlit(out, seed, share=0.6, only=STONES):
    """The dark line round a stone lost, in runs, where its edge looks up or to the left."""
    solid, line = solid_in(out), out.light <= LINE_LIGHT
    mine = line & np.isin(out.ink, only)
    along = noise((max(out.width, 16), max(out.height, 16)), (6, 5), seed)[:out.height, :out.width]
    top = mine & solid & ~shifted(solid, 1, 0) & (along * 0.9 < share * 2 - 1)
    side = mine & solid & ~shifted(solid, 0, 1) & ~top & (along * 0.9 < share * 1.6 - 1)
    under, right = np.roll(out.light, -1, 0), np.roll(out.light, -1, 1)
    out.light[top] = np.nan_to_num(under[top], nan=0.7).clip(0.6, 1)
    out.light[side] = np.nan_to_num(right[side], nan=0.5).clip(0.42, 0.8)

    return out


def stained(out, x, top, long, seed=1, wide=3, only=STONES):
    """Wet run down a face, thinning as it goes."""
    random = np.random.default_rng(seed)
    edges = np.cumsum(random.choice((-1, 0, 0, 1), long)).clip(-1, 1)
    for step in range(long):
        reach = max(1, round(wide * (1 - step / long * 0.8)))
        for column in range(max(0, x + int(edges[step])), min(out.width, x + int(edges[step]) + reach)):
            row = top + step
            if row < out.height and out.ink[row, column] in only and out.light[row, column] > LINE_LIGHT:
                out.light[row, column] = max(0.16, out.light[row, column] - 0.17)

    return out


def overgrown(out, spot, reach, seed, ink='moss', only=STONES):
    """One patch of moss over whatever is carved there, the carving still showing under it."""
    y, x = np.mgrid[0:out.height, 0:out.width]
    rough = noise((max(out.width, 16), max(out.height, 16)), (4, 4), seed)[:out.height, :out.width]
    far = np.hypot((x - spot[0]) / reach[0], (y - spot[1]) / reach[1]) + rough * 0.35
    mine = (far < 1) & np.isin(out.ink, only)
    out.ink[mine] = ink
    out.light[mine] = np.clip(out.light[mine] * 0.86 + 0.06, 0, 0.92)

    return out


def first_solid(out, x):
    rows = np.flatnonzero(solid_in(out)[:, x])

    return rows[0] if len(rows) else None


# down from the top of a moss cushion
MOSS_LIGHT = (0.96, 0.84, 0.66, 0.48, 0.34, 0.22, 0.2, 0.18)


def shouldered(out, left, wide, seed, deep=3, ink='moss', hang=3, tufts=True):
    """A moss cushion sat on whatever top it finds from `left` on: thick in its middle, tufts breaking
    its line, strands hanging down the face."""
    random = np.random.default_rng(seed)
    swell = np.sin((np.arange(wide) + 0.5) / wide * np.pi) ** 0.6
    for i in range(wide):
        x = left + i
        top = first_solid(out, x) if 0 <= x < out.width else None
        if top is None:
            continue

        thick = 1 + round(swell[i] * deep * random.uniform(0.6, 1.1)) + (int(random.integers(1, hang + 1)) if i % 4 == 2 else 0)
        up = 1 if tufts and top > 0 and random.random() < 0.4 else 0
        for step, y in enumerate(range(top - up, min(out.height, top + thick))):
            if y >= top and np.isnan(out.light[y, x]):
                break

            dim = 0.14 if (x * 3 + y * 5 + seed) % 7 == 0 else 0
            out.ink[y, x], out.light[y, x] = ink, MOSS_LIGHT[min(step, 7)] - dim

    return out


def slid(piece, drop):
    """A slab tilted down to its right: columns moved, so no line of it blurs."""
    out = blank(piece.width, piece.height + drop)
    for x in range(piece.width):
        down = round(x * drop / (piece.width - 1))
        out.light[down:down + piece.height, x], out.ink[down:down + piece.height, x] = piece.light[:, x], piece.ink[:, x]

    return out


def swapped(out):
    """The same thing cut from the wall's odd stones, and its odd ones from the common stone."""
    common, odd = out.ink == 'stone', out.ink == 'odd_stone'
    out.ink[common], out.ink[odd] = 'odd_stone', 'stone'

    return out
