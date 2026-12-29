"""Small drawings for the rides, laid on a picture held as an array of pixels: letters, rounded limbs,
timbers seen from the side, ropes. Every colour is on one of the ramps below."""
import numpy as np

from pb_kit_cave_matter import noise, ramp

TIMBER = ramp('#17242a', '#28312f', '#433f35', '#625944', '#837658', '#a69670', '#c9b88c', '#ecdcae')
BAMBOO = ramp('#1f2a2a', '#4a3a28', '#7a5830', '#a87a3e', '#d09f55', '#ecc67c', '#fae6ac')
HEMP = ramp('#2a2a26', '#5e4028', '#92653a', '#c39252', '#eac884')
ROOT = ramp('#1a2829', '#33352f', '#534a3a', '#776650', '#9c8767', '#c1ab84', '#e4d2a6')
IRON = ramp('#14242b', '#24363d', '#3d5258', '#667a7c', '#a4b4ac')
GOLD = ramp('#5a3a24', '#a0602c', '#e08f36', '#f8c65c', '#fff0b4')


def stamp(picture, piece, left, top, behind=False):
    """One picture on another, cut at its edges; `behind` lays it only where nothing is yet."""
    height, width = picture.shape[:2]
    from_x, from_y = max(0, -left), max(0, -top)
    to_x, to_y = min(piece.shape[1], width - left), min(piece.shape[0], height - top)
    if to_x <= from_x or to_y <= from_y:
        return picture

    part = piece[from_y:to_y, from_x:to_x]
    spot = picture[top + from_y:top + to_y, left + from_x:left + to_x]
    solid = part[..., 3] > 0
    if behind:
        solid &= spot[..., 3] == 0
    spot[solid] = part[solid]

    return picture


def coloured(tones, colours):
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = colours[steps[solid]]
    out[solid, 3] = 255

    return out


def from_letters(rows, inks):
    out = np.zeros((len(rows), max(map(len, rows)), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in inks:
                out[y, x] = (*np.asarray(inks[letter]).astype(int), 255)

    return out


def shaded_under(picture, piece, left, top, by=0.62, down=2, right=2):
    """The shade a thing throws on the stone it stands before: a step down, never black."""
    solid = piece[..., 3] > 0
    ys, xs = np.nonzero(solid)
    ys, xs = ys + top + down, xs + left + right
    keep = (ys >= 0) & (ys < picture.shape[0]) & (xs >= 0) & (xs < picture.shape[1])
    ys, xs = ys[keep], xs[keep]
    keep = picture[ys, xs, 3] > 0
    ys, xs = ys[keep], xs[keep]
    picture[ys, xs, :3] = (picture[ys, xs, :3] * by + np.array((18, 34, 42)) * (1 - by) * 0.6).astype(np.uint8)

    return picture


def set_on(picture, piece, left, top):
    """A thing against a wall, with the shade it throws."""
    return stamp(shaded_under(picture, piece, left, top), piece, left, top)


def round_timber(long, thick, seed, base=3.6, upright=True):
    """A log seen from the side: lit along its left (or its top), grain down its length."""
    across = (np.arange(thick) + 0.5) / thick * 2 - 1
    tones = np.interp(across, (-1, -0.7, -0.2, 0.45, 1), (0.6, 2.2, 1.0, -0.8, -2.6))[None] + base
    grain = noise((max(16, thick * 2), max(long, 32)), (2, 17), seed)[:long, :thick]
    tones = tones + grain * 0.9
    tones[:, 0], tones[:, -1] = 0.6, 0.2

    return coloured(tones if upright else tones.T, TIMBER)


def rope(tall, wide=4, seed=0):
    """Two strands laid round each other."""
    row, column = np.mgrid[0:tall, 0:wide]
    turn = (column + row + seed) % 4
    tones = np.array((3.8, 3.0, 1.8, 0.8))[turn] - (column == wide - 1) * 0.9
    tones[:, 0] = np.where(turn[:, 0] == 0, 2, 0.4)

    return coloured(tones, HEMP)


def lashing(wide, turns=3):
    """Rope wound round a timber: turns of it side by side."""
    tones = np.zeros((turns * 2 + 1, wide + 2))
    for turn in range(turns):
        tones[turn * 2] = np.interp(np.arange(wide + 2) / (wide + 1), (0, 0.3, 1), (2.4, 4, 1.2))
        tones[turn * 2 + 1] = 0.6
    tones[-1] = 0.3

    return coloured(tones, HEMP)


def spline(points, step=0.5):
    """A smooth way through the points, the last number of each the limb's half width."""
    points = np.array(points, float)
    padded = np.vstack([2 * points[0] - points[1], points, 2 * points[-1] - points[-2]])
    out = []
    for i in range(1, len(padded) - 2):
        before, start, end, after = padded[i - 1:i + 3]
        count = max(2, int(np.hypot(*(end - start)[:2]) / step))
        for share in np.arange(count) / count:
            out.append(0.5 * (2 * start + (end - before) * share + (2 * before - 5 * start + 4 * end - after) * share**2
                              + (3 * start - before - 3 * end + after) * share**3))

    return np.array(out + [points[-1]])


def limb(tones, points, base=3.4, seed=1):
    """A root along `points` ([x, y, half width]): round, lit on its upper left, its bark in strands."""
    height, width = tones.shape
    way = spline(points)
    bark = noise((max(16, len(way)), 32), (22, 2.4), seed)
    for i, (x, y, half) in enumerate(way):
        ahead = way[min(i + 1, len(way) - 1)] - way[max(i - 1, 0)]
        aside = np.array([-ahead[1], ahead[0]]) / max(np.hypot(*ahead[:2]), 1e-6)
        facing = aside @ (-0.58, -0.81)
        aside, facing = (aside, facing) if facing >= 0 else (-aside, -facing)
        for offset in np.arange(-half, half + 0.26, 0.5):
            column, row = int(np.floor(x + aside[0] * offset)), int(np.floor(y + aside[1] * offset))
            if 0 <= column < width and 0 <= row < height:
                share = offset / max(half, 0.6)
                strand = bark[int((share + 1) * 7 + 3) % 32, i % bark.shape[1]] if half > 1.4 else 0
                tones[row, column] = base + share * 1.7 * min(1, facing * 1.6) + strand - (share < -0.72 and half > 1) * 1.4

    return tones
