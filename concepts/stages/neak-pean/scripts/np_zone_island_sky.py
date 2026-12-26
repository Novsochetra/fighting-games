"""The Island's sky and its clouds, each a painting: the air with its far towers (`np-sky-baray` of the art
folder, a little deeper for the noon), one piled cloud that sways before it (`il-cloud`) and small ones that
drift by (`il-clouds-small`). The lake under them is np_zone_island_lake.py's.
"""
from PIL import ImageOps

from np_art import graded, painting, pieces, trimmed
from np_zone_island_kit import HORIZON, TALL, aired, blank, lay, reworked
from np_zone_island_lake import water

SKY_WIDE, DRIFT_WIDE = 504, 512
# the great cloud: its columns in the painting, its left one on the screen and the row its last shreds end on
CLOUD_WIDE, CLOUD, BEFORE = 171, (62, 99), 16
# the painting of the air: its size, the column and row it is begun on, and the noon laid over its morning
AIR_WIDE, AIR = 384, (85, 13)
NOON_AIR = ((0.66, 0.84, 1.0), 1.2)
# the noon's haze before the clouds: they stand behind all else, so no white of theirs outshines the stone
HAZE, HAZE_TONE = 0.36, (150, 190, 222)
DRIFTING = [(12, 60), (214, 40), (330, 56)]


def air():
    """The painted air with its far towers of cloud, begun where they leave the crown clear and turned back
    on itself at its end. A later sky goes in here: `chatgpt/rework/wanted/island-sky-b.md`."""
    painted = painting('sky-baray', width=AIR_WIDE, colours=40, keyed=False)
    painted = graded(painted.crop((0, AIR[1], AIR_WIDE, AIR[1] + HORIZON + 4)), *NOON_AIR)
    out = blank(SKY_WIDE, painted.height)
    out.paste(painted.crop((AIR[0], 0, AIR_WIDE, painted.height)), (0, 0))
    out.paste(ImageOps.mirror(painted), (AIR_WIDE - AIR[0], 0))

    return out


def island_sky():
    """Down to the horizon: under it the plate is the lake's, for when the far layers are not there yet."""
    out = blank(SKY_WIDE)
    out.alpha_composite(air())
    lay(out, water(SKY_WIDE), 0, TALL)

    return out


def island_cloudbank():
    """`BEFORE` columns to the left of the screen's first, so its sway never bares the picture's end."""
    cloud = aired(trimmed(reworked('il-cloud', CLOUD_WIDE, 24)), HAZE, HAZE_TONE)

    return lay(blank(SKY_WIDE), cloud, CLOUD[0] + BEFORE, CLOUD[1])


def island_clouds():
    out = blank(DRIFT_WIDE)
    small = sorted(pieces(reworked('il-clouds-small', 256, 24), gap=6, smallest=60), key=lambda one: -one.width)
    for cloud, (x, foot) in zip(small[1:], DRIFTING):
        lay(out, aired(cloud, HAZE, HAZE_TONE), x, foot)

    return out
