"""The old well the raft comes up, from paintings of ChatGPT's (chatgpt/rework):

    ride/np-well-shaft   d-well-1 to -3, one wall from under the island's paving down, joined along their
                         stones; its foot is d-well-5, round, a beam of day on it and a lit side tunnel in
                         it; under that d-well-4's carved lintel lies over the chamber the raft leaves
    ride/np-well-lap     the wall's last stones and the lintel, where they hang down over the Conduit's top
                         (np_rides_lap.py)
    ride/np-well-foot, -basin   the round chamber (np_rides_chamber.py)
    ride/np-well-sluice  the gate beside it, and its steps (np_rides_sluice.py)
"""
import numpy as np
from PIL import Image

from np_rides_chamber import chamber
from np_rides_edges import aged, blurred, warmed
from np_rides_lap import bonded, lap, roofed
from np_rides_matter import saved
from np_rides_paint import GREY, calmed, joined, lit_down, wetted, whole
from np_rides_sluice import build as sluice
from np_settle import settled
from np_touch_source import mended

WIDE, DEEP = 384, 860
# the pictures from the top down, the rows each shares with the one before it, and the course their
# join runs on in every stretch of columns
TOP = 'd-well-1'
UNDER = (('d-well-2', 48, (22, 44, 22, 2, 22, 44, 22, 2)), ('d-well-3', 25, (2, 23, 2, 23, 2, 23)))
# the foot of the well, round and lit, d-well-5: its first row in the shaft, so that the sill of its doorway lies
# over the drain's roof; the rows it is joined in, and the course the join runs on
FOOT, FOOT_AT, FOOT_SHARED, FOOT_STEPS = 'd-well-5', 592, 48, (20, 24, 26, 26, 26, 26, 24, 20)
# how far up the wall over it the shade at both sides reaches, which its round foot ends in: from which part of the
# way out it falls, and what it leaves of the stone at the edge
ROUND_FROM, ROUND_ROWS, ROUND_EDGE = 0.42, 330, np.array((0.36, 0.62, 0.68))
# where its light is under this on the whole, it is raised, up to so many times more
DEEPEST, LIFTED = 40, np.array((0.9, 1.3, 1.3))
# its painter's grain: how near two colours are to count as one, how often it is gone over, and how dark a joint is
GRAIN, OVER_AGAIN, JOINTS = 10, 2, 30
# under it, behind the roof, only d-wall's plain courses, from this row on
UNDER_FOOT = 7
# the lintel's box in d-well-4, its middle's column in the shaft, the chamber's own, and the row its foot
# lies on in the Conduit
LINTEL, LINTEL_MIDDLE, LINTEL_LIGHT = (80, 72, 294, 121), 308, np.array((0.98, 1.06, 1.05))
LINTEL_FOOT = 22
# how many rows its worn top has gone down, along it, and by how many columns its end has worn back, down it
WORN_TOP = (7, 3, 1, 0, 1, 1, 0, 0, 2, 3, 1, 0, 0, 1, 0, 1, 2, 1, 0, 0, 1, 1, 0)
WORN_END = (0, 0, 1, 3, 2, 1, 0, 1, 2, 4, 5)
# the Conduit's own rows that the wall's last stones reach down over
LAP = 23
COLOURS = 28
FADES = 110
# the candle in d-throat's niche, its wax lighter than this, and where one stands in each niche of the
# wall: the column of its middle and the sill's row (neak-pean-well.js, `NICHES`)
CANDLE, WAX, STANDS = (341, 179, 349, 188), 132, ((148, 308), (233, 541))
# rows of the first picture that would stand over the throat's paving
TRIMMED = 19
# the drum's shade under the rim, noon on the first great lotus, and at the foot the Conduit's jade dark
LIGHT = ((0, 0.4, 0.42, 0.36), (10, 0.5, 0.52, 0.46), (34, 0.86, 0.86, 0.84), (56, 1.06, 1.08, 1.08), (300, 1.0, 1.02, 1.03), (520, 1.12, 1.16, 1.18), (690, 1.05, 1.1, 1.12), (800, 0.92, 1.0, 1.02),
         (860, 0.62, 0.8, 0.82), (883, 0.44, 0.68, 0.72))


def wall():
    sheet = whole(TOP, WIDE, COLOURS)
    for name, shared, steps in UNDER:
        sheet = joined(sheet, whole(name, WIDE, COLOURS), shared, steps, FADES)

    upper = rounded(warmed(sheet[TRIMMED:TRIMMED + FOOT_AT + FOOT_SHARED]))
    shown = joined(upper, unsunk(whole(FOOT, WIDE, COLOURS).astype(float)), FOOT_SHARED, FOOT_STEPS, FADES, same=False)
    under = wetted(whole('d-wall', WIDE, COLOURS)[UNDER_FOOT:].astype(float))
    shown = np.concatenate([shown, under[:DEEP + LAP - len(shown)]])
    lit = candles(lit_down(shown, LIGHT))
    lit = aged(calmed(lit))
    lit[FOOT_AT:] = smoothed(lit[FOOT_AT:])

    return bonded(lintel(roofed(lit, DEEP)), DEEP)


def rounded(sheet):
    """The wall turns away at both sides, the more the nearer it comes to its foot."""
    out = np.clip((np.abs(np.linspace(-1, 1, WIDE)) - ROUND_FROM) / (1 - ROUND_FROM), 0, 1)
    down = np.clip(1 - (FOOT_AT - np.arange(len(sheet))) / ROUND_ROWS, 0, 1)
    share = (down[:, None] * out * out * (3 - 2 * out))[..., None]

    return sheet * (1 - share * (1 - ROUND_EDGE))


def unsunk(stone):
    """What the painter let sink to black at both sides, so far up again that its stones are seen: dark jade."""
    share = np.clip(1 - blurred(stone @ GREY, 9) / DEEPEST, 0, 1)[..., None]

    return stone * (1 + share * LIFTED)


def smoothed(stone):
    """The grain of the foot's painting together in clusters, as the wall over it has them; its joints stay."""
    for _ in range(OVER_AGAIN):
        stone = np.where((stone @ GREY < JOINTS)[..., None], stone, calmed(stone, GRAIN))

    return stone


def candles(sheet):
    left, top, right, foot = CANDLE
    candle = whole('d-throat', WIDE, 32)[top:foot, left:right]
    wax = candle @ GREY > WAX
    for middle, sill in STANDS:
        spot = sheet[sill - len(wax):sill, middle - wax.shape[1] // 2:][:, :wax.shape[1]]
        spot[wax] = candle[wax]

    return sheet


def lintel(sheet):
    """The carved stone that lies over the chamber and on the roof's last courses, in the light of its rows."""
    left, top, right, foot = LINTEL
    stone = whole('d-well-4', WIDE, COLOURS)[top:foot, left:right]
    foot = DEEP + LINTEL_FOOT
    rows, left = slice(foot - len(stone), foot), LINTEL_MIDDLE - stone.shape[1] // 2
    light = lit_down(np.ones((len(sheet), 1, 3)), LIGHT)[rows] * LINTEL_LIGHT
    sheet[rows, left:WIDE] = worn(aged(calmed(stone[:, :WIDE - left] * light)), sheet[rows, left:WIDE])

    return sheet


def worn(stone, behind):
    """Its top and its end no longer straight: whole columns and rows gone down and back, the wall seen there."""
    tall, wide = stone.shape[:2]
    end = np.interp(np.arange(tall), np.linspace(0, tall, len(WORN_END)), WORN_END).round().astype(int)
    out = stone.copy()
    for row, gone in enumerate(end):
        out[row, gone:gone + 24] = stone[row, :24]
        out[row, :gone] = behind[row, :gone]

    top = np.interp(np.arange(wide), np.linspace(0, wide, len(WORN_TOP)), WORN_TOP).round().astype(int)
    for column, gone in enumerate(top):
        out[gone:gone + 6, column] = out[:6, column].copy()
        out[:gone, column] = behind[:gone, column]

    return out


def build():
    sheet = wall()
    saved(mended(Image.fromarray(sheet[:DEEP].astype(np.uint8)), 'well'), 'np-well-shaft', 128)
    gain = lit_down(np.ones((DEEP + LAP, WIDE, 3)), LIGHT)[DEEP:, 0]
    saved(lap(sheet[DEEP:], gain, LINTEL_MIDDLE - (LINTEL[2] - LINTEL[0]) // 2), 'np-well-lap', 48)
    above, under = (settled(Image.fromarray(part.astype(np.uint8)), 0.022) for part in chamber())
    saved(above, 'np-well-foot', 64)
    saved(under, 'np-well-basin', 32)
    sluice()
