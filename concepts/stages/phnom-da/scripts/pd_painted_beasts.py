"""Phnom Da's beasts that its own sheets do not have, cut from the paintings of other missions. The buffalo that
swim are in `pd_painted_swimmers.py`."""
import numpy as np
from PIL import Image

from pd_dress_water_motion import shadowed
from pd_painted import animal, biggest, breathing, nudged, packed, swung, trimmed
from pd_zone_fields_warm import warmed

RAIN = dict(sat=0.8, light=0.95)
RIPPLE = (200, 190, 160, 150)
WATER = (214, 206, 182, 255)


def snails():
    crawls = animal('bc-life-small', 8, width=8, **RAIN)
    behind = animal('bc-life-small', 8, width=6, flip=True, sat=0.7, light=0.85)

    return packed((16, 6), (behind, 0, 5), (crawls, 7, 5))


# how many rows of it are over the water on each beat, and whether its head dips
SWIMS = ((9, 0), (8, 0), (9, 1))


def snake(frame):
    """The olive water snake, sunk to its coil, its neck up out of the water."""
    whole = animal('np-life-small', 8, width=18, sat=0.85, light=0.95)
    shown, dips = SWIMS[frame]
    over = nudged(whole, (9, 0, 18, 4), down=1) if dips else whole
    out = packed((20, 10), (over.crop((0, 0, 18, shown + 1)), 1, 8))
    for x in range(20):
        if (x + frame) % 3:
            out.putpixel((x, 9), WATER)

    return out


# the low sun its sheet has behind the cat that lies awake
SUN = np.array((246, 170, 92))


def without_sun(image):
    values = np.asarray(image).copy()
    values[np.abs(values[..., :3].astype(int) - SUN).sum(-1) < 60] = 0

    return trimmed(biggest(Image.fromarray(values, 'RGBA')))


def cat(frame):
    """Lying up in the dry: as it breathes out, as it breathes in, and with an ear turned to whoever steps ashore."""
    lies = animal('kr-life-village', 3, clean=without_sun, width=19, flip=True, sat=0.62, light=0.85, air=(98, 76, 50), share=0.2)
    way = (lies, breathing(lies, 4), nudged(lies, (0, 0, 7, 3), down=-1))[frame]

    return shadowed(packed((19, 14), (way, 0, 13)), spread=1)


def ducklings(frame, spots=(1, 11, 20, 31), **tone):
    """Four in a row behind their mother, apart enough to be counted, each bobbing on a beat of its own; a pale
    ripple under each."""
    swims = animal('pd-life-ducks', 2, box=(53, 0, 66, 12), width=7, **(tone or RAIN))
    out = packed((40, 9), *((swims, x, 7 + ((frame + i) % 4 == 0)) for i, x in enumerate(spots)))
    out.paste((0, 0, 0, 0), (0, 8, 40, 9))
    for x in spots:
        out.paste(RIPPLE, (x, 8, x + 6, 9))

    return out


def dog(frame):
    """By the fire at its left: it looks into it, its tail beats twice, an ear turns."""
    sits = animal('pd-life-village', 0, height=22, flip=True, sat=0.7, light=0.9, air=(178, 128, 78), share=0.3)
    wide = sits.width
    way = (sits, swung(sits, (wide - 5, 13, wide, 22), down=-1), nudged(sits, (0, 0, 12, 8), down=1),
           nudged(sits, (2, 0, 9, 3), right=1))[frame]

    return packed((26, 22), (way, 2, 21))


def gecko(frame):
    """Head up on the flowstone, as it runs up it, its tail let to one side."""
    clings = animal('kk-life-critters', 2, height=20, sat=0.8, light=0.85, air=(86, 90, 51), share=0.15)
    way = swung(clings, (0, 0, clings.width, 6), right=-1) if frame else clings

    return packed((13, 20), (way.transpose(Image.Transpose.FLIP_TOP_BOTTOM), 1, 19))


def rat(frame):
    """On the sledge's block, his nose up now and then."""
    sits = animal('bk-life-small', 11, width=20, **RAIN)

    return packed((22, 11), (nudged(sits, (12, 0, 20, 7), down=-1) if frame else sits, 1, 10))


# where he is on each beat of his flight, (across, up): off the block, down onto the coil of rope beside it, over
# its edge and away. The game lets the picture sink as it plays (the tell's `flushRise`), so `up` is over that
FLIGHT = [(0, 5), (9, 14), (18, 17), (26, 13), (32, 5), (41, 8), (50, 2)]


def rat_off(frame):
    """He runs off to the right: every picture as wide as his way, his first place in its middle."""
    across, up = FLIGHT[frame]
    runs = animal('bk-life-small', 11, width=17, **RAIN)
    way = swung(runs, (0, 6, 17, runs.height), right=1) if frame % 2 else runs

    return packed((136, 26), (way, 60 + across, 25 - up))


def turtle():
    """A pond turtle that has found a log, up and down on the flood; it stretches its neck on one beat in four."""
    rests = animal('bs-life-moat', 3, width=26, sat=0.75, light=0.92)
    looks = nudged(rests, (17, 0, 26, 6), right=1, down=-1)

    return [packed((44, 16), (looks if beat == 2 else rests, 9, 14 + beat % 2)) for beat in range(4)]


def fish(width, flip, **tone):
    """A small silver one of the catch, its head to the left, or to the right with `flip`."""
    return animal('np-life-fish-r2', 1, width=width, flip=flip, **tone)


def dog_pieces():
    return {f'fields-dog-{frame}': Image.fromarray(warmed(np.asarray(dog(frame)).copy(), (-24, 6), 52, 0.14, 0.6)) for frame in range(4)}
