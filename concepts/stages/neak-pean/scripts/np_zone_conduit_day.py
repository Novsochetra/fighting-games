"""The day that falls into the Conduit before its wall, through the two holes in the road's own roof: one beam
into the sump and one down the roots of the root hall, and the light where they land. Cut from the painted
light of `rework/d-light`; the game lays it over the stone as added light (neak-pean-air-conduit-light.js).
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, MISSION, labelled, painting
from np_water_tools import picture
from np_zone_conduit_ground import FROM, stone

SHEET = str(MISSION / 'chatgpt/rework/d-light.png')
# five pixels of the sheet to one of the game's; it is painted on black
WIDE, COLOURS = 307, 16
GREY = np.array((0.3, 0.59, 0.11))
# the light the painting has from this grey on, and what is added to the stone under it
STEPS = [(18, (6, 10, 9)), (44, (13, 20, 17)), (74, (22, 31, 25)), (108, (33, 43, 33))]
# the sheet's lit hole itself stays above the screen: a beam is cut from this row under its top on
HOLE = 12
# on the great roots, the brightest place of the road, it has all the strength it was painted with
STRONG = [(14, (9, 17, 14)), (36, (20, 32, 26)), (66, (33, 48, 38)), (104, (48, 64, 49))]
# a beam's box on the sheet, the offset its first column comes in at, by how much of a column more each row of it
# leans to the right (as the shaft does that is painted on the roots), and its steps
BEAMS = {'conduit-day-sump': ((98, 10, 150, 160), 352, 0, STEPS),
         'conduit-day-roots': ((98, 10, 150, 160), 599, 0.27, STRONG)}
# where it lands: on the slab's worn top, and broken up on the water
SLAB, WATER = (86, 182, 146, 194), (160, 182, 220, 196)


def light(box, dust, steps=STEPS):
    """The sheet's light in clean steps; what is smaller than `dust` pixels is left out, as the zone's own
    motes drift there."""
    values = np.asarray(painting(SHEET, WIDE, COLOURS, keyed=False).crop(box)).astype(float)
    grey = values[..., :3] @ GREY
    out = np.zeros_like(values)
    for start, colour in steps:
        out[grey >= start] = (*colour, 255)

    labels, _ = labelled(out[..., 3] > 0)
    out[np.bincount(labels.ravel())[labels] < dust] = 0

    return out


def leaning(rays, lean):
    """Each row whole, some columns further on than the one over it."""
    tall = len(rays)
    out = np.zeros((tall, rays.shape[1] + round(tall * lean), rays.shape[2]))
    for row, values in enumerate(rays):
        out[row, int(row * lean):int(row * lean) + len(values)] = values

    return out


def before_it(rays, offset):
    """What of the hoist's shaft hangs into the hall before a beam (np_rides_hoist.py), as a mask of its rays."""
    hangs = np.asarray(Image.open(BACKDROPS / 'ride/np-hoist-mouth.png').convert('RGBA'))[..., 3] > 0
    mask = np.zeros(rays.shape[:2], bool)
    part = hangs[:, offset:offset + rays.shape[1]]
    mask[:part.shape[0], :part.shape[1]] = part

    return mask


def beam(box, offset, lean, steps):
    """Its rays from the screen's top down, none of them on the blocks that hang before it or in the ground."""
    ground, roof, _ = stone()
    rays = leaning(light(box, 12, steps)[HOLE:], lean)
    tall, wide = rays.shape[:2]
    left = offset - FROM
    rays[(ground | roof)[:tall, left:left + wide] | before_it(rays, offset)] = 0

    return picture(rays)


def moved(values):
    """The same light a moment later: the water's rows have slid a pixel, one this way and the next that."""
    return np.stack([np.roll(row, 1 if i % 2 else -1, axis=0) for i, row in enumerate(values)])


def build():
    made = {f'{name}-0': beam(*look) for name, look in BEAMS.items()}
    slab, water = (light(box, 1) for box in (SLAB, WATER))
    lands = {'conduit-day-stone-0': slab, 'conduit-day-water-0': water, 'conduit-day-water-1': moved(water)}

    return {**made, **{name: picture(values) for name, values in lands.items()}}
