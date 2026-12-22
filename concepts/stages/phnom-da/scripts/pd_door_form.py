"""The tower's body as one round-cornered face: its right half no second wall in the dark but the same
one turning away from the sun, redent by redent; under the last tier's overhang a band of shade, and
its far edge drawn dark all the way down, so it stands off the gold air behind it. Rows and columns
are the finished sprite's own, two to a pixel of the scene."""
import numpy as np

from pd_door_plinth import noise

LUMA = np.array([0.299, 0.587, 0.114])
# where the lit half ends, and each redent past it: [its first column, how much light it still has]
REDENTS = ((136, 0.62), (146, 0.5), (156, 0.4), (170, 0.26), (184, 0.12), (198, 0))
WARM = np.array((166, 84, 52), float)
# the tiers' rows, over the wall the plaster is on
TIERS = (4, 152)
# the shade under the overhang, by rows from its foot; the far edge's line and the turn before it
OVERHANG, BAND = 148, (0.62, 0.66, 0.7, 0.72, 0.76, 0.8, 0.84, 0.88, 0.92, 0.96)
EDGE, TURN = (52, 40, 46), np.array((0.92, 0.84, 0.76, 0.7))
WALL_FROM, WALL_FOOT = 124, 229
# the second tier's worn corner stone: its holes, which made a face of it, and what fills them
CORNER, DARK, FILLED = np.s_[48:63, 181:189], 36, ((66, 72, 80), (54, 58, 74))


def turning(values):
    """Each brick of the right half takes a share of the sun's warmth back, less on every redent."""
    light = np.zeros(values.shape[1])
    for (left, share), (right, _) in zip(REDENTS, REDENTS[1:]):
        light[left:right] = share

    first, last = TIERS
    spot = values[first:last]
    red, blue = spot[..., 0].astype(int), spot[..., 2].astype(int)
    brick = (spot[..., 3] > 0) & (red > blue + 6)
    ragged = (noise(values.shape[1], last - first, 5, 17) * 9 - 4).round().astype(int)
    columns = np.arange(values.shape[1])
    share = light[np.clip(columns[None] + ragged, 0, values.shape[1] - 1)] * (columns >= REDENTS[0][0])
    lit = spot[..., :3] + (WARM * (0.35 + spot[..., :3] @ LUMA / 90)[..., None] - spot[..., :3]) * share[..., None]
    spot[brick, :3] = lit.clip(0, 255)[brick].astype(np.uint8)

    return values


def overhung(values):
    for down, share in enumerate(BAND):
        row = values[OVERHANG + down, WALL_FROM:]
        row[..., :3] = (row[..., :3] * share).astype(np.uint8)

    return values


def far_edge(values):
    """The last of the wall turns from the light, and ends on one dark line down to the ledge."""
    for row in range(OVERHANG - 8, WALL_FOOT):
        solid = np.flatnonzero(values[row, :, 3])
        last = solid[-1]
        if last < WALL_FROM + 40:
            continue
        turn = values[row, last - 1 - len(TURN):last - 1]
        turn[:, :3] = (turn[:, :3] * TURN[:, None]).astype(np.uint8)
        values[row, last - 1:last + 1, :3] = EDGE

    return values


def plain_corner(values):
    """Worn smooth, darker down its right side."""
    stone = values[CORNER]
    holes = stone[..., :3] @ LUMA < DARK
    shaded = np.arange(stone.shape[1])[None] > 4 + np.arange(stone.shape[0])[:, None] // 6
    stone[holes & ~shaded, :3], stone[holes & shaded, :3] = FILLED

    return values


def formed(values):
    return far_edge(overhung(plain_corner(values)))
