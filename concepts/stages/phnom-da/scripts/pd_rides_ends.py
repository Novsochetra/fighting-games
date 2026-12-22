"""The two ends of a ride's shaft, cut from its own wall so its stones run on: the hole it shows in
the ground of the zone over it, its mouth in the roof of the zone under it, and the
rock the water of the zone over it lies on."""
import numpy as np

from pd_kit_cave import ROCK
from pd_kit_drips import spikes
from pd_kit_matter import noise
from pd_rides_lip import mossed
from pd_rides_matter import edges


def hole(shaft, picture, solid):
    """The open middle and its rim; the zone's own ground stands round it."""
    rows = picture[: shaft.over].copy()
    rows[solid[: shaft.over]] = 0
    columns = np.flatnonzero((rows[..., 3] > 0).any(0))
    half = max(shaft.deck - columns[0], columns[-1] + 1 - shaft.deck)

    return rows[:, shaft.deck - half : shaft.deck + half]


def mouth(shaft, picture, framed, place, sides):
    """The shaft's back wall runs on down past the top of the screen and breaks off along whole
    stones hung with drips, so the way is there before the ride is, and the ride goes on from it."""
    span = slice(shaft.foot, shaft.height)
    rows, tall = picture[span].copy(), shaft.height - shaft.foot
    down, across = (place[key][span] for key in ('y', 'x'))
    wave = noise((shaft.width, 8), (30, 8), 14)[0][np.clip(across, 0, shaft.width - 1).astype(int)]
    kept = framed[span] & (down - shaft.foot < 24 + wave * 15)
    rows[~kept] = 0
    ends = edges(kept)
    rows[ends['left'] | ends['right'], :3] = ROCK[0]

    drips, _ = spikes((256, 32), 41)
    for y, x in zip(*np.nonzero(ends['under'])):
        column = drips[4:, x % 256]
        there = np.flatnonzero(~np.isnan(column))
        there = there[y + 1 + there < tall]
        steps = np.clip((column[there] - 1.1).round().astype(int), 0, 6)
        rows[y + 1 + there, x, :3], rows[y + 1 + there, x, 3] = ROCK[steps], 255

    left, right = sides

    return rows[:, shaft.deck - left : shaft.deck + right]


def bed(shaft, picture, place, seed, gap=0, over=26, under=14):
    """The rock under the water that lies in the zone over the shaft, broken along its top by whole stones and grown
    over: it hides the line that zone's picture ends on. A way through, `gap` either side of the middle, may be open."""
    rows = slice(shaft.over - over, shaft.over + under)
    out = picture[rows].copy()
    width = out.shape[1]
    lie = noise((width, 8), (26, 8), seed)[0] * 7 + noise((width, 8), (7, 8), seed + 1)[0] * 3
    middle = np.clip(place['x'][rows], 0, width - 1).astype(int)
    kept = (place['y'][rows] - rows.start > 9 + lie[middle]) & (np.abs(np.arange(width) - shaft.deck)[None] >= gap)
    kept[over + 4 :] |= (np.abs(np.arange(width) - shaft.deck) >= gap)[None]
    lit = edges(kept)['over']
    out[lit, :3] = np.minimum(out[lit, :3].astype(int) + (46, 26, 14), 255)
    out[~kept] = 0
    mossed(out, kept, seed)

    return out
