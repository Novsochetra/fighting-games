"""The hoist itself: the painted platform with its lantern lit, low or leaning in the wind of the bats;
its rope; the bundle of stones that comes down as it goes up."""
import numpy as np

from pb_art import painting, trimmed
from pb_rides_draw import GOLD, HEMP, coloured, rope, stamp
from pb_rides_matter import CREAM, SLATE, UMBER

# room at both sides for the lantern to lean into; the deck's top row; where the two ropes are tied
MARGIN, DECK_ROW, ROPES = 8, 87, (16, 91)
LAMP, HOOK_ROW = (slice(18, 46), slice(0, 13)), 19
# the glass: brightest in the middle, and how it stirs from one frame to the next
STIRS = (0.0, 0.6, 0.2, 0.9)


def platform():
    body = np.asarray(trimmed(painting('hoist-r2', None, 24))).copy()
    height, width = body.shape[:2]
    out = np.zeros((height, width + MARGIN * 2, 4), np.uint8)
    for x in ROPES:
        stamp(out, rope(9, 5), MARGIN + x - 1, 0)

    return stamp(out, body, MARGIN, 0)


def alight(body, stir):
    """The lantern's glass burning."""
    out = body.copy()
    rows, columns = np.mgrid[26:42, MARGIN:MARGIN + 13]
    far = np.hypot(columns - MARGIN - 6, (rows - 34) * 0.62)
    glass = (out[rows, columns, :3].astype(int).sum(-1) > 250) & (far < 4.6)
    steps = np.clip(np.round(4.4 - far * 0.75 - stir * (rows < 32)), 1, 4).astype(int)
    out[rows[glass], columns[glass], :3] = GOLD[steps[glass]]

    return out


def leaning(body, lean):
    """The lantern swung out from its post, `lean` pixels at its foot, still hung from its hook."""
    out = body.copy()
    rows, columns = LAMP
    piece = body[rows, columns.start + MARGIN:columns.stop + MARGIN].copy()
    # the post it hangs by stays where it is
    piece[:, 12:] = 0
    spot = out[rows, columns.start + MARGIN:columns.stop + MARGIN]
    spot[piece[..., 3] > 0] = 0
    for row in range(piece.shape[0]):
        away = -round(lean * max(0, rows.start + row - HOOK_ROW) / (rows.stop - HOOK_ROW))
        stamp(out, piece[row:row + 1], MARGIN + away, rows.start + row)

    return out


def frames():
    """Four with the lantern still, four with it leaning further and back."""
    body = platform()
    still = [alight(body, stir) for stir in STIRS]
    swung = [leaning(alight(body, stir), lean) for stir, lean in zip(STIRS, (4, 7, 8, 6))]

    return still + swung


# the bundle's stones: middle, half width, half height, and which stone each is of
STONES = [(9, 13, 8, 7, 0), (24, 11, 9, 7, 1), (17, 5, 7, 5, 2), (8, 26, 8, 8, 1), (22, 25, 8, 7, 0), (30, 20, 6, 8, 2), (15, 36, 9, 7, 2), (27, 35, 8, 7, 0)]


def boulder(tones, kinds, stone):
    across, down, half, tall, kind = stone
    y, x = np.mgrid[0:tones.shape[0], 0:tones.shape[1]]
    sideways, downward = (x - across) / half, (y - down) / tall
    mine = np.abs(sideways) ** 2.4 + np.abs(downward) ** 2.4 < 1
    light = 4.6 - sideways * 1.5 - downward * 1.7
    rim = np.abs(sideways) ** 2.4 + np.abs(downward) ** 2.4 > 0.8
    tones[mine] = np.where(rim & (sideways + downward > 0), 0.4, light)[mine]
    kinds[mine] = kind


def bundle():
    """Eight stones in ropes, no crate and no net: two ropes round them, two under, all up to one knot."""
    tall, wide, drop = 44, 37, 16
    tones, kinds = np.full((tall, wide), np.nan), np.zeros((tall, wide), int)
    for stone in STONES:
        boulder(tones, kinds, stone)

    body = np.zeros((tall, wide, 4), np.uint8)
    for kind, colours in enumerate((CREAM * 0.86, SLATE, UMBER)):
        mine = np.where(kinds == kind, tones, np.nan)
        stamp(body, coloured(mine, colours), 0, 0)

    solid = body[..., 3] > 0
    for column in range(wide):
        for around in (12 + 2.5 * np.sin(column / 36 * np.pi), 28 + 3 * np.sin(column / 36 * np.pi)):
            row = int(around)
            if solid[row, column]:
                body[row:row + 3, column, :3] = HEMP[[3 - (column % 3 == 0), 2 - (column % 3 == 1), 0]]

    out = np.zeros((tall + drop, wide, 4), np.uint8)
    stamp(out, body, 0, drop)

    for row in range(drop + 14):
        for side in (-1, 1):
            at = wide // 2 + round(side * min(row, drop + 8) * 0.62)
            out[row, at:at + 2] = (*HEMP[3 - (row % 3 == 0)], 255)
            out[row, at + 2] = (*HEMP[0], 255)

    stamp(out, rope(6, 5), wide // 2 - 2, 0)

    return out


def line():
    """One turn of the hoist's rope; it repeats up out of sight."""
    return rope(8, 5)
