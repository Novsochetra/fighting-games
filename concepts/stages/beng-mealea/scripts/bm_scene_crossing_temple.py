"""The temple he sails to. It stands on one place of the far bank and grows as he nears it: the one ruin
drawn again and again, each time from a little nearer, on a sheet the camera leafs through (`along` in
layer-flows.js). So it is whole at every size, and never two at once."""
import numpy as np
from PIL import Image

from bm_art import onto, without_specks
from bm_glow import threshold
from bm_inks import HAZE, MOSS
from bm_kit_matter import noise
from bm_scene_crossing_fallen import breached, corner_pavilion, gallery, slope
from bm_scene_crossing_parts import clear, parts_of, picture
from bm_scene_crossing_tower import FINE, LOTUS_HEAD, crowned, in_stone, tower
from bm_scene_crossing_wear import bitten, overgrown, scarred

# how many sizes, from which share of the last one, laid out in so many rows of the sheet
SIZES, FIRST, ROWS = 18, 0.52, 3
# a frame: how wide, the screen's row its top is, how tall; the column of the great tower's middle
WIDE, TOP, TALL, AXIS = 240, 17, 116, 116
# the eye's own height over the water: what stands there stays there, all else grows away from it
EYE = 140
# the great tower as it is when he lands, on the screen's rows
HEAD = 19
STOREYS = ((33, 40, 11), (40, 50, 16), (50, 62, 21), (62, 75, 26), (75, 90, 29), (90, 160, 32))
# its lesser ones: (how far out, their first row, how tall their storeys, half width, the lotus still on it)
LESSER = ((-88, 58, 52, 17, True), (101, 70, 44, 14, False))
# the row they all end on, in the mist behind the temple's own wall
GROUND = 116
# the air before it, from afar and from close by; before the lesser ones it is that much thicker
AIR, BEHIND = (0.16, 0.06), 0.18
# its colours: at each depth of air, the steps of its stone that are still told apart there (in halves), so
# its gold and its slate stay what they are when it is near; and what is left of its moss at three of them
INKS = ((0.06, (4, 5, 6, 7, 8, 10, 11, 12, 13, 14)), (0.2, (5, 6, 8, 10, 11, 12, 14)), (0.4, (5, 7, 10, 12, 14)), (0.6, (6, 10, 14)), (0.8, (8, 13)))
GREENS = ((0.08, 2), (0.08, 4), (0.3, 3))


class Away:
    """How far off he still is: from the temple's own measures to the frame's."""

    def __init__(self, size):
        self.size = size

    def row(self, row):
        return EYE - TOP - round(self.size * (EYE - row))

    def across(self, out):
        return AXIS + round(self.size * out)

    def long(self, length):
        return round(self.size * length)


def crown(size):
    """The lotus with as many of its courses as there is room for, its waists kept."""
    tall = round(len(LOTUS_HEAD) * size)
    picks = np.linspace(0, len(LOTUS_HEAD) - 1, tall).round().astype(int)

    return [(max(1, round(LOTUS_HEAD[pick][0] * size)), LOTUS_HEAD[pick][1]) for pick in picks]


def storeys_of(away, table):
    return [(away.row(top), min(TALL, away.row(foot)), away.long(half)) for top, foot, half in table]


def lesser_tower(tones, away, spot):
    """Four storeys under a lotus, or under what is left of one."""
    out, head, tall, half, whole = spot
    step, middle = tall / 4, away.across(out)
    table = [(head + step * i, head + step * (i + 1), half * share) for i, share in enumerate((0.52, 0.72, 0.88))]
    tower(tones, middle, storeys_of(away, (*table, (head + step * 3, GROUND, half))), away.size)
    lotus = crown(away.size * 0.62)
    lotus = lotus if whole else lotus[-2:]
    crowned(tones, middle, away.row(head) - len(lotus), lotus)


def moss_on(tones, away, seed, often=0.2):
    """Moss along the ledges, on the same stones whatever their size."""
    y, x = np.mgrid[0:TALL, 0:WIDE]
    field = noise((420, 260), (13, 7), seed)
    grown = field[np.clip(200 - ((EYE - TOP - y) / away.size), 0, 259).astype(int), (210 + (x - AXIS) / away.size).astype(int) % 420]
    solid = ~np.isnan(tones)
    above = np.pad(solid, ((1, 0), (0, 0)))[:-1]
    ledge = solid & ((tones == 7.0) | ~above) & (grown > 0.62 - often)
    moss = np.full(tones.shape, np.nan)
    for down in range(3):
        hang = np.pad(ledge, ((down, 0), (0, 0)))[:TALL] & solid & (grown > 0.62 - often + down * 0.13) & np.isnan(moss)
        moss[hang] = np.where(tones[hang] < 4.5, 2, 4) - (down == 2)

    return moss


def in_air(image, share, rises=(92, 124), thick=0.62):
    """Haze, and from the first of the `rises` down the mist it stands in, sifted in four steps."""
    rgb, solid = parts_of(image)
    y = np.arange(TALL)[:, None]
    mist = np.clip((y + TOP - rises[0]) / (rises[1] - rises[0]), 0, 1) * 4
    steps = np.floor(mist) + (threshold(TALL, WIDE) < (mist % 1 - 0.5) * 2.6 + 0.5)
    amount = np.clip(share + steps / 4 * thick, 0, 0.92)[..., None]

    return picture(rgb + (np.asarray(HAZE['moat'], float) - rgb) * amount, solid)


def temple(size):
    away = Away(size)
    near = (size - FIRST) / (1 - FIRST)
    air = AIR[0] + (AIR[1] - AIR[0]) * near
    out = clear(WIDE, TALL)
    tones = np.full((TALL, WIDE), np.nan)
    for spot in LESSER:
        lesser_tower(tones, away, spot)

    out.alpha_composite(in_air(in_stone(tones, moss_on(tones, away, 8)), air + BEHIND))

    tones[:] = np.nan
    gallery(tones, away, (-92, -24), 107)
    corner_pavilion(tones, away, -54, 85)
    lotus = crown(size)
    tower(tones, AXIS, storeys_of(away, STOREYS), size)
    crowned(tones, AXIS, away.row(STOREYS[0][0]) - len(lotus), lotus)
    bitten(tones, away)
    scarred(tones, away)
    breached(tones, away)
    slope(tones, away, (30, 99), (112, 132))

    green = overgrown(tones, moss_on(tones, away, 3), away)
    out.alpha_composite(in_air(without_specks(in_stone(tones, green), 12), air))

    return out


def palette():
    air = np.asarray(HAZE['moat'], float)
    own = [(FINE[step], share) for share, steps in INKS for step in steps]
    own += [(np.asarray(MOSS['moat'][step], float), share) for share, step in GREENS]

    return np.array([colour + (air - colour) * share for colour, share in own])


def growing():
    """The sheet: every size of it, the smallest first."""
    across = SIZES // ROWS
    sheet = Image.new('RGBA', (across * WIDE, ROWS * TALL))
    for i in range(SIZES):
        sheet.paste(temple(FIRST ** (1 - i / (SIZES - 1))), (i % across * WIDE, i // across * TALL))

    return onto(sheet, palette())
