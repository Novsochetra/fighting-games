"""The raft of the old well on its five jars, from ChatGPT's `rework/d-raft`, in every light it climbs
through: as it lies moored (`ride/np-raft-moored`), the day that slants down into the well leaving it
(`np-raft-beam-2..0`), the well's own (`np-raft-0..3`), the throat's dark but for what its own lamp warms
(`np-raft-deep`) and the noon at the top (`np-raft-noon-0..2`), each with the lamp's four flames. And the
well's water over its jars alone (`np-raft-wet`), from when it is boarded till the tide comes."""
import numpy as np
from PIL import Image

from np_art import graded, labelled, painting
from np_rides_flames import small_flame
from np_rides_matter import saved
from np_rides_paint import REWORK, brown_lined
from np_rides_raft_whole import closed, top_lit
from np_settle import settled
from np_touch_source import mended
from np_water_front import thickened

# across the whole painting, so that the raft in it is 106 wide; its bamboo is grey, a little less rose here
WIDE, OLD_BAMBOO = 130, (1.14, 1.13, 0.96)
# what is left of its colour, and the straw it leans to: old grey-brown wood, the flame the only orange on it
FADED, STRAW = 0.7, (0.99, 1.0, 0.93)
# and matte: of what is lighter than this it keeps so much, as nothing on it was polished
MATTE, KEPT = 104, 0.5
# smaller than this it is a loose end of a rope and nothing more
SPECK = 8
# the hanging pot's mouth, and how far its light reaches
LAMP, REACH = (20, 13), 46
# the raft's own row that lies on the well's line, and its lowest pole, soaked wherever it dips to
WET, SOAKED, SOAKING = 46, 54, np.array((0.5, 0.72, 0.7))
DAY, NOON, DARK = np.array((1.1, 1.06, 0.94)), np.array((1.0, 0.95, 0.84)), np.array((0.8, 0.98, 1.0))
# the noon stands behind it, so its wood stays darker than the wall and only its upper edges are lit
NOON_EDGE = np.array((1.42, 1.36, 1.2))
STEPS = (0.33, 0.66, 1)


def dulled(picture):
    values = np.asarray(picture).astype(float)
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    held = np.where(light > MATTE, (MATTE + (light - MATTE) * KEPT) / np.maximum(light, 1), 1)
    values[..., :3] *= held[..., None]

    return Image.fromarray(values.round().astype(np.uint8))


def bare():
    values = np.asarray(painting(str(REWORK / 'd-raft.png'), width=WIDE, colours=28)).copy()
    labels = labelled(values[..., 3] > 0)[0]
    values[(np.bincount(labels.ravel()) < SPECK)[labels]] = 0

    picture = Image.fromarray(values)
    values = np.asarray(graded(brown_lined(picture.crop(picture.getbbox())), OLD_BAMBOO)).astype(float)
    values[SOAKED:, :, :3] *= SOAKING

    whole = mended(settled(Image.fromarray(values.round().astype(np.uint8))), 'raft')

    return closed(dulled(graded(whole, STRAW, FADED)))


def deep(raft):
    """The throat's dark over it, warm in three rings where the lamp hangs."""
    rows, columns = np.mgrid[0:raft.height, 0:raft.width]
    away = np.hypot(columns - LAMP[0], (rows - LAMP[1]) * 0.9) / REACH
    near = np.select([away < 0.42, away < 0.72, away < 1], [1.0, 0.66, 0.33], 0)[..., None]
    values = np.asarray(raft).astype(float)
    values[..., :3] *= DARK + (1 - DARK) * near

    return settled(Image.fromarray(values.round().astype(np.uint8)), 0.022)


def wet(raft):
    """The rows of the raft under the well's line, in what the water lays over them."""
    jars = np.asarray(raft)[WET:, :, 3] > 0
    # it sways by a pixel
    jars = np.pad(jars, ((0, 20 - len(jars)), (0, 2)))
    jars |= np.roll(jars, 1, 1)
    tall, wide = jars.shape
    out = np.array(thickened('well', 'clear-depth').convert('RGBA'))[:tall, 60:60 + wide]
    out[~jars] = 0

    return Image.fromarray(out)


def build():
    raft = bare()
    saved(graded(raft, DAY), 'np-raft-moored', 48)
    saved(wet(raft), 'np-raft-wet', 48)
    for beat in range(4):
        saved(small_flame(raft, LAMP, beat), f'np-raft-{beat}', 48)
        saved(small_flame(deep(raft), LAMP, beat), f'np-raft-deep-{beat}', 48)
        for step, share in enumerate(STEPS):
            for name, light in (('beam', DAY), ('noon', NOON)):
                # the well's beam leaves the raft two beats into each of its first two steps
                if name == 'beam' and beat > 1 and step < len(STEPS) - 1:
                    continue

                lit = graded(raft, 1 + (light - 1) * share)
                lit = top_lit(lit, 1 + (NOON_EDGE - 1) * share) if name == 'noon' else lit
                saved(small_flame(lit, LAMP, beat), f'np-raft-{name}-{step}-{beat}', 48)
