"""What the Four Pools stand in, seen as the hoist goes down past it: silt with old stones sunk in it
(`rework/e-beds`), the rough footing under that (`rework/o-full`), and the pools' own brick (`rework/o-wall-b`)
down to the buried steps of the shaft. What of the bed lies in the lake is seen through its water and drawn over
the pools' own picture (`ride/np-hoist-lakebed`), whose last row is a ruler line without it."""
import numpy as np
from PIL import Image

from np_pools_paint import art, brickwork, stonework, things
from np_rides_bed import without_grass
from np_rides_edges import ends_under, in_waves, outlined
from np_rides_gallery import hollowed
from np_rides_matter import saved
from np_rides_paint import GREY, calmed, cheapest_way, whole

WIDE = 660
# the bed's rows over the pools' last one, and under it
OVER, UNDER = 36, 44
# the strip in its painting, and where its foot lies in the footing
SILT_WIDE, SILT, SILT_FOOT = 512, (152, 198), 10
# how deep the silt lies between the footing's stones, stretch by stretch
DEEP = (3, 6, 12, 8, 4, 7, 14, 10, 5, 4, 9, 6, 13, 7, 4, 10, 14, 9, 5, 7, 4, 11, 6, 8)
# the row the footing's highest stone begins on
FOOTING_TOP = 3
# both as they lie at the two sides of the pit: (from their first column on, how many, where they go)
STONES_LAID, SILT_LAID = ((0, 299, 0), (177, 187, 368), (0, 112, 552)), ((0, 300, 0), (262, 250, 370), (40, 40, 620))
SAND, SAND_LAID = 16, ((40, 296, 0), (200, 290, 372))
# how far down the silt falls off into the pit, column by column from its edge
FALLS_OFF = (22, 15, 12, 10, 7, 6, 4, 3, 3, 2, 1, 1)
# what the bed keeps of its colour, and its light: in the lake, whose water lies over it, and as wet earth
# where it is cut open
SEEN, SUNK, KEPT, WET = 0.55, np.array((0.6, 0.76, 0.68)), 0.62, np.array((0.7, 0.71, 0.62))
WATER, MURK = np.array((38, 68, 54)), 0.34
# the dark between the silt and the footing
UNDER_SILT = np.interp(np.arange(24), (0, 12, 23), (0.3, 0.4, 1))[:, None, None]
# the pit through all of it, and over how many columns its shade ends at each side
PIT, SIDE = (286, 384), 26
# the shade in the pit, from its mouth down to where the wall stands in the light again
IN_THE_PIT = ((0, 0.36), (34, 0.42), (70, 0.62), (112, 1))
# the brick's last row before the steps, the rows it is joined to them in, the course it ends on in every
# stretch of columns, high where the old step is left standing under the spill, and the steps' light
BRICKS, SHARED, STEP_LIGHT = 121, 58, 0.68
COURSES = (46, 57, 57, 33, 33, 46, 57, 57, 46, 33, 46, 8, 8, 8, 33, 57, 57, 46, 33, 57, 46, 57)


def bricks(steps):
    """The pools' brick over the buried steps, down to them along its own joints."""
    brick = np.asarray(brickwork(art('o-wall-b', None, 28, False)))[..., :3].astype(float)
    sheet = np.concatenate([brick, brick], 1)[:BRICKS, :WIDE].copy()
    hollowed(sheet)
    dark = np.repeat(UNDER_SILT, WIDE, 1)
    dark[:, slice(*PIT)] = 1
    sheet[:len(UNDER_SILT)] *= dark
    below = steps[BRICKS - SHARED:].copy()
    below *= np.interp(np.arange(len(below)), (0, SHARED, SHARED + 40), (STEP_LIGHT, STEP_LIGHT, 1))[:, None, None]
    upper, lower = sheet[-SHARED:], below[:SHARED]
    wanted = np.repeat(np.array(COURSES), -(-WIDE // len(COURSES)))[:WIDE]
    kept = cheapest_way(1 + np.maximum(upper @ GREY - 24, 0) * 0.4 + np.abs(np.arange(SHARED)[:, None] - wanted[None]) * 3)

    return np.concatenate([sheet[:-SHARED], np.where(kept[..., None], upper, lower), below[SHARED:]])


def laid(out, stone, top, places):
    for first, count, left in places:
        part = out[top:top + len(stone), left:left + count]
        piece = stone[:len(part), first:first + part.shape[1]]
        solid = piece[..., 3] > 0
        part[:, :piece.shape[1]][solid] = piece[solid]


def silt():
    top, foot = SILT
    strip = without_grass(whole('e-beds', SILT_WIDE, 28, keyed=True)[top:foot]).astype(float)
    strip[..., :3] = calmed(strip[..., :3], 22)

    return strip


def drifted(strip):
    """The silt in its place: it runs down between the footing's stones, and falls off into the pit."""
    out = np.zeros((OVER + UNDER, WIDE, 4))
    laid(out, strip, OVER + SILT_FOOT - len(strip), SILT_LAID)
    (_, count, _), (_, _, right), _ = SILT_LAID
    for i, down in enumerate(FALLS_OFF):
        for column in (count - 1 - i, right + i):
            out[down:, column] = out[:len(out) - down, column].copy()
            out[:down, column] = 0

    out[OVER + SILT_FOOT + 1:] = 0
    foot = out[OVER:OVER + SILT_FOOT + 1]
    foot[~ends_under(foot[..., :3], DEEP, pull=3, joints=0.05, course=in_waves)] = 0

    return out


def bed():
    """The silt and the footing as the shaft cuts them, clear over and under them."""
    out = np.zeros((OVER + UNDER, WIDE, 4))
    strip = silt()
    # sand between the stones too, from another place of the strip
    laid(out, strip[-SAND:], OVER + SILT_FOOT - SAND // 2, SAND_LAID)
    laid(out, np.asarray(stonework(things('o-full')[1])).astype(float), OVER + FOOTING_TOP, STONES_LAID)
    drift = drifted(strip)
    solid = drift[..., 3] > 0
    out[solid] = drift[solid]

    return lit(outlined(out))


def lit(out):
    """Jade where the lake lies on it, brown where it is cut open, and the way from the one to the other."""
    share = np.clip((np.arange(len(out)) - OVER + 9) / 14, 0, 1)[:, None, None]
    grey = (out[..., :3] @ GREY)[..., None]
    sunk, wet = ((grey + (out[..., :3] - grey) * kept) * light for kept, light in ((SEEN, SUNK), (KEPT, WET)))
    sunk = sunk * (1 - MURK) + WATER * MURK
    out[..., :3] = sunk * (1 - share) + wet * share

    return out


def shade_of_the_pit():
    """How light each pixel of the wall's first rows is: dark behind the pit, and up to the full light over
    a few stones at its two sides, so that no line stands where the shade ends."""
    left, right = PIT
    tall = IN_THE_PIT[-1][0]
    down = np.interp(np.arange(tall), *zip(*IN_THE_PIT))[:, None]
    lean = np.sin(np.arange(tall) / 17)[:, None] * 5
    inside = np.minimum(np.arange(WIDE)[None] - left - lean, right + lean - np.arange(WIDE)[None])
    share = np.clip(inside / SIDE, 0, 1)
    share = share * share * (3 - 2 * share)

    return 1 - share * (1 - down)


def on_the_bed(sheet):
    """The shaft's first rows: the pit's shade on the wall, and the bed it hangs under."""
    shade = shade_of_the_pit()
    sheet[:len(shade)] *= shade[..., None]
    under = bed()[OVER:]
    solid = under[..., 3] > 0
    sheet[:UNDER][solid] = under[solid][:, :3]


def build():
    saved(Image.fromarray(bed()[:OVER].clip(0, 255).astype(np.uint8)), 'np-hoist-lakebed', 48)
