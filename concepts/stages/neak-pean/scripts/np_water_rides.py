"""What falls and breaks in the old well, out of the painted pieces: the fall from the wall's slot and what it
strikes up (rework/w-falls-b), the gush out of the sluice and the front of its flood (rework/w-gush). The
water that carries the raft is np_water_tide.py's."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import save
from np_spray import REWORK, tinted, water
from np_water_falls import FLOOD, LIPS, ROUND, WELL, WIDE, crest, inked, overflowing, stream
from np_water_join import placed, turned
from np_water_pieces import crowns, small_feet

# a fall in the well: how many looks run it down once, and its width
POURS, POUR_WIDE = 16, 10

# the gush's four painted looks, its torrent's left end in the gate's mouth, and those of the flood's front
TORRENTS = ((20, 17, 80, 34), (112, 17, 172, 34), (20, 55, 80, 72), (112, 55, 172, 72))
FRONTS = ((13, 97, 41, 110), (59, 97, 87, 110), (105, 97, 133, 110), (150, 97, 179, 110))
GUSH, SURGE = (76, 34), (44, 24)
# the torrent bends down from the mouth: how many rows lower it lies at its columns, and where it strikes
BENDS, STRIKES = ((0, 3), (14, 4), (30, 8), (44, 13), (59, 17)), (55, 33)
# how far its under side frays, column by column
FRAYS = (0, 1, 0, 2, 1, 0, 0, 1, 3, 1, 0, 2, 0, 1, 1, 0, 2, 0)
# how far the torrent has come out of the mouth in each of its first looks, and the foot it strikes up then
GROWS = ((12, None), (26, None), (42, None), (54, 0), (60, 1))
# the heap of the painted overflow that stands in the gate, its first column and row, and the painter's
# darkest ink but one, which closes its gaps
HEAP, DEEP = (24, 68), (30, 104, 110)


def pour(look):
    return stream((POUR_WIDE, ROUND), [('thin-b', 0, 0), ('single-a', 5, 26)], look * ROUND // POURS)


def spatter(look):
    """Its line is row 9."""
    crown = crowns()[(1, 2, 3, 2)[look]]
    crown = turned(crown) if look > 1 else crown

    return placed(crown, (26, 12), (13 - crown.width // 2, 11 - crown.height))


@lru_cache
def gushing():
    return water(REWORK / 'w-gush.png', width=WIDE, count=5)


def bent(torrent):
    """The painted torrent, each column of it as much lower as it has fallen there, its under side frayed."""
    pixels, out = np.asarray(torrent), np.zeros((GUSH[1], torrent.width, 4), np.uint8)
    lower = np.interp(np.arange(torrent.width), *zip(*BENDS)).round().astype(int)
    for along, down in enumerate(lower):
        tall = min(torrent.height - FRAYS[along % len(FRAYS)], GUSH[1] - down)
        out[down : down + tall, along] = pixels[:tall, along]

    return Image.fromarray(out)


def gush(look, reach=60, foot=0):
    """Out of the gate's slot at the left edge, so far as it `reach`es, and what it throws up where it strikes."""
    out = Image.new('RGBA', GUSH)
    torrent = gushing().crop(TORRENTS[look])
    out.alpha_composite(bent(torrent.crop((torrent.width - reach, 0, torrent.width, torrent.height))))
    if foot is not None:
        left, floor = STRIKES
        piece = small_feet()[foot]
        out.alpha_composite(placed(piece, GUSH, (left - piece.width // 2, floor - piece.height)))

    return out


def surge(look):
    """The front that runs on to the right over the hall's low water; the well's line is row 9."""
    out = Image.new('RGBA', SURGE)
    front, behind = (gushing().crop(FRONTS[(look + later) % 4]) for later in (0, 2))
    out.alpha_composite(placed(tinted(behind, (0.72, 0.84, 0.86)), SURGE, (11, 20 - behind.height)))
    out.alpha_composite(placed(front, SURGE, (43 - front.width, 18 - front.height)))

    return out


def mouth(wide, tall):
    """The water that stands in the gate's opening before it bursts out, the painted heap that goes over a rim."""
    left, top = HEAP
    pixels = np.asarray(overflowing().crop((left, top, left + wide, top + tall))).copy()
    under = np.maximum.accumulate(pixels[..., 3] > 0, 0)
    pixels[under & (pixels[..., 3] == 0)] = (*DEEP, 255)

    return inked(Image.fromarray(pixels), FLOOD)


def build():
    falls = {
        **{f'np-pour-{look}': pour(look) for look in range(POURS)},
        **{f'np-spatter-{look}': spatter(look) for look in range(4)},
        **{f'np-pour-lip-{look}': crest(POUR_WIDE, [('narrow', 0, 0)], look) for look in range(LIPS)},
    }
    flood = {
        **{f'np-gush-in-{look}': gush(look % 4, *grown) for look, grown in enumerate(GROWS)},
        **{f'np-gush-{look}': gush(look, foot=(look + 1) % 4) for look in range(4)},
        **{f'np-surge-{look}': surge(look) for look in range(4)},
    }

    for made, tones in ((falls, WELL), (flood, FLOOD)):
        for name, picture in made.items():
            save(inked(picture, tones), f'ride/{name}.png')
