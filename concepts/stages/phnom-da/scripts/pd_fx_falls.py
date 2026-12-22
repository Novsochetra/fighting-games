"""Falling water, drawn pixel by pixel: silty and pale, never a solid pillar. A see-through film with
the wall behind it, and over it strands of their own width and path, broken into bright lengths that
run down 12 rows a frame; a tile of 48 rows loops in four frames and tiles downward.

    runoff-mid-8, -12, -16-0   the moving water alone, 48 rows: the air's `loops` with `fall` run
                               the one picture down
    lip-8 .. lip-32            the three rows where it bends over its edge
    froth-20, -30, -52         the white at a foot, 7 to 14 tall, standing on its last row: for a
                               foot that rides the flood
    runoff-48, -64             a whole run-off 28 wide: lip, water 12 wide and foot in one picture
"""
import numpy as np

from pd_fx_tools import FRAMES, SPILL, long_runs, picture, wavy

TILE = 48
STEP = TILE // FRAMES
FILM = 105
HALF = 185


def lengthwise(seed, grain, frame, height):
    """A value for each row that slides down with the water and comes back every 48 rows."""
    line = np.roll(wavy((TILE, 1), 1, grain, seed)[:, 0], STEP * frame)

    return np.tile(line, height // TILE + 1)[:height]


def path(seed, height, sway):
    """The way a strand takes down the wall; it stands still while the water runs along it."""
    line = wavy((TILE, 1), 1, 26, seed)[:, 0]

    return np.tile(line * sway, height // TILE + 1)[:height]


def lay_strand(out, strand, frame, grain):
    """One strand of white water: thin ones break into lengths, broad ones hold together and carry
    their own fine grain, darker on the side away from the light."""
    x, wide, seed, span, flare = strand
    height, width = out.shape[:2]
    along = lengthwise(seed, 6, frame, height)
    swell = lengthwise(seed + 1, 9, frame, height)
    middle = x + path(seed + 2, height, 0.8) + flare * np.linspace(0, 1, height) ** 2

    for row in range(round(span[0] * height), round(span[1] * height)):
        reach = max(1, round(wide + swell[row] * 0.9))
        if reach == 1 and along[row] < -0.55:
            continue

        left = round(middle[row] - reach / 2)
        for column in range(max(left, 0), min(left + reach, width)):
            place = (column - left + 0.5) / reach
            light = 3.35 + along[row] * (0.7 if wide < 2.4 else 0.2) + grain[row, column] - (place > 0.7) * 0.9
            out[row, column] = (*SPILL[int(np.clip(round(light), 1, 4))], 255)


def strands_for(width, seed, whole=False):
    """Two or three broad strands, the broadest near the light on the left, thin ones crowded
    beside them and gaps between; in a whole fall some thin ones start late or give out early."""
    if width < 8:
        return [(width * 0.42, 2.3, seed * 7, (0, 1), 0), (width * 0.74, 1, seed * 7 + 5, (0.3, 1), 0)]

    found = []
    rng = np.random.default_rng(seed)
    x = rng.uniform(0.5, 1.5)
    while x < width - 1:
        share = x / width
        broad = rng.random() < 0.3 + 0.35 * np.exp(-(((share - 0.36) / 0.22) ** 2))
        wide = rng.uniform(2.2, 3.4 + min(width / 14, 3)) if broad and width > 9 else rng.uniform(0.7, 1.7)
        thin = wide < 1.7 and whole
        span = [(0, 1), (0, rng.uniform(0.4, 0.8)), (rng.uniform(0.05, 0.35), 1)][rng.integers(3) if thin else 0]
        spot = x + wide / 2
        flare = (spot / width - 0.5) * width * 0.16 if whole and width > 20 else 0
        found.append((spot, wide, seed * 7 + len(found) * 5, span, flare))
        x += wide + rng.choice([0.4, 1.2, 1.8, 3.2], p=[0.3, 0.35, 0.2, 0.15])

    return found


def film(width, height, frame, seed):
    """The thin water between the strands: see-through, ragged at its sides, brighter in lengths."""
    columns = np.arange(width)[None, :]
    left = np.clip(1 + lengthwise(seed + 90, 9, frame, height) * 1.6, 0, width / 4)[:, None]
    right = np.clip(1.4 + lengthwise(seed + 91, 9, frame, height) * 1.8, 0, width / 4)[:, None]
    inside = (columns >= left) & (columns <= width - 1 - right)
    grain = np.roll(wavy((TILE, width + 8), 2.2, 11, seed + 92), STEP * frame, axis=0)[:, :width]
    grain = np.tile(grain, (height // TILE + 1, 1))[:height]
    tone = np.where(grain > 0.35, 2, np.where(grain > -0.35, 1, 0))
    alpha = np.where(grain > 0.35, FILM + 45, np.where(grain > -0.6, FILM, FILM - 40)) * inside

    return np.dstack([np.array(SPILL, float)[tone], alpha])


def column(width, height, frame, seed=5, whole=False):
    out = film(width, height, frame, seed)
    long = 9 if width < 20 else 16
    grain = np.roll(wavy((TILE, width), 1.5, long, seed + 60), STEP * frame, axis=0)
    grain = np.tile(grain, (height // TILE + 1, 1))[:height]
    for strand in sorted(strands_for(width, seed, whole), key=lambda one: one[1]):
        lay_strand(out, strand, frame, grain)

    return out


def froth(width, height, frame, seed=9):
    """White water at a foot: a low heap of small round heads, each lit on its upper left, that
    rise and burst in turn, with froth pushed out along the base line. It stands on its last row."""
    rng = np.random.default_rng(seed)
    heads = []
    for _ in range(round(width * height / 13)):
        away = rng.normal(0, 0.3)
        life = np.sin(np.pi * ((rng.random() + frame / FRAMES) % 1))
        hump = max(1 - (away / 0.8) ** 2, 0) ** 1.5
        up = height * 0.7 * hump * rng.random() ** 1.5 * (0.7 + 0.3 * life)
        heads.append((up, (width - 1) / 2 * (1 + away), 0.8 + (1.2 + height / 11) * life * (1 - 0.6 * up / height)))

    out = np.zeros((height, width, 4))
    for up, x, reach in sorted(heads, reverse=True):
        if abs(x - width / 2) < width * 0.47 - reach:
            lay_head(out, x, height - 1 - up, reach)

    return throw_flecks(lay_base(out, frame, seed), frame, seed)


def lay_head(out, x, y, reach):
    height, width = out.shape[:2]
    top, bottom = max(int(y - reach), 0), min(int(y + reach) + 2, height)
    for row in range(top, bottom):
        for column in range(max(int(x - reach) - 1, 0), min(int(x + reach) + 2, width)):
            aside, down = column - x, row - y
            if aside**2 + down**2 <= reach**2 + 0.4:
                light = -(aside * 0.3 + down) / (reach + 0.5) - 0.3 * (row / height > 0.72)
                out[row, column] = (*SPILL[4 if light > 0.3 else 3 if light > -0.42 else 2], 255)


def lay_base(out, frame, seed):
    """Froth pushed out level to both sides along the base line."""
    height, width = out.shape[:2]
    across = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    for row, reach in ((height - 1, 0.86), (height - 2, 0.7)):
        line = wavy((1, width), 4, 1, seed + 30 + row + frame * 7)[0]
        lit = long_runs((line > across * 1.5 - 0.95)[None], 3)[0] & (across < reach) & (out[row, :, 3] == 0)
        out[row, lit] = (*SPILL[4 if row == height - 1 else 3], 255)

    return out


def throw_flecks(out, frame, seed):
    height, width = out.shape[:2]
    rng = np.random.default_rng(seed + 50)
    for i in range(max(3, width // 6)):
        age = (rng.random() + frame / FRAMES) % 1
        side = 1 if i % 2 else -1
        x = round((width - 1) / 2 + side * width * (rng.uniform(0.08, 0.2) + age * 0.26))
        y = round(height - 1 - height * rng.uniform(0.55, 0.9) * 4 * age * (1 - age))
        for row in (y, y + 1):
            if 0 <= x < width and 0 <= row < height and out[row, x, 3] == 0:
                out[row, x] = (*SPILL[4 if row == y else 3], 255 if row == y else HALF)

    return out


def lip(out):
    """The water bends over the edge it leaves: each strand lit on the bend, none of it in one bar."""
    solid = out[3, :, 3] == 255
    out[0] = 0
    out[1, ~solid] = 0
    out[0, solid] = (*SPILL[2], HALF)
    out[1, solid] = (*SPILL[4], 255)
    out[2, solid] = (*SPILL[3], 255)

    return out


def under(base, top, foot, left=0):
    """`top` laid over `base` so its last row is `foot`."""
    height, width = top.shape[:2]
    spot = base[foot - height + 1 : foot + 1, left : left + width]
    solid = top[..., 3] > 0
    spot[solid] = top[solid]

    return base


def whole(width, height, frame, seed=5, foot=None):
    """A fall `width` across and `height` tall that ends in white water on its last row."""
    foot_wide, foot_tall = foot or (width * 2 + 4, max(7, round(width * 0.6)))
    out = np.zeros((height, foot_wide, 4))
    left = (foot_wide - width) // 2
    out[:, left : left + width] = lip(column(width, height, frame, seed, whole=True))

    return picture(under(out, froth(foot_wide, foot_tall, frame, seed + 4), height - 1))


MIDDLES = ((8, 5), (12, 15), (16, 25))
LIPS = (*MIDDLES, (24, 35), (32, 45))
FEET = ((20, 7, 9), (30, 9, 19), (52, 14, 29))


def build():
    out = {f'runoff-mid-{width}-0': picture(column(width, TILE, 0, seed)) for width, seed in MIDDLES}
    out.update({f'lip-{width}': picture(lip(column(width, TILE, 0, seed))[:3]) for width, seed in LIPS})
    for frame in range(FRAMES):
        out.update({f'froth-{width}-{frame}': picture(froth(width, tall, frame, seed)) for width, tall, seed in FEET})
        out.update({f'runoff-{tall}-{frame}': whole(12, tall, frame, 15 + tall) for tall in (48, 64)})

    return out
