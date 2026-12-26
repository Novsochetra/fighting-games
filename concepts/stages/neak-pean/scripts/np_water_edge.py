"""The moving water of Baray's Edge out of the painted pieces: the lake coming over the broken sluice's
sill, and the two basins under the hut with the sheets from one to the next."""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_spray import tinted
from np_water_bodies import landing
from np_water_falls import EDGE, ROUND, crest, inked, stream
from np_zone_edge_tone import settled
from np_water_pieces import still_water

LOOKS = 8
# the sluice's fall: its bundles from pillar to pillar, both its sides behind them, and what bends over the sill
WEIR = [('broad-a', 0, 0), ('middle-b', 33, 22), ('middle-a', 46, 40, True)]
SILL = [('narrow', 3, 0), ('round', 17, 0), ('small', 36, 1), ('narrow', 49, 0)]
WEIR_WIDE = 62


def weir(look):
    """The sill stands at row 7, its water lands at row 32, no foot of it left of the channel's water."""
    size = (70, 48)
    out = Image.new('RGBA', size)
    out.alpha_composite(still_water()[look // 2].crop((64, 0, 64 + WEIR_WIDE, 5)), (8, 2))
    out.alpha_composite(stream((WEIR_WIDE, 26), WEIR, look * ROUND // LOOKS), (8, 7))
    out.alpha_composite(crest(WEIR_WIDE, SILL, look // 2), (8, 5))
    for nearer, feet in enumerate(((32, 58), (45,))):
        out.alpha_composite(landing(look + nearer * 2, size, 33 + nearer * 2, feet))

    return inked(out, EDGE)


# basin by basin: from, to, the row its light begins at in the picture, and where in the painted water it is cut
BASINS = [(42, 78, 34, 150), (78, 184, 42, 230)]
DEEPEST = 6
# what spills out of them, from its lights to its gaps: the painting's own greens, a little nearer to the lake
SPILT = ((168, 184, 146), (140, 162, 126), (104, 134, 104), (66, 100, 78), (44, 76, 60), (32, 58, 46))
# as bright as a stroke of light on dark water is; what is darker, the basins' own painting has
LIGHT = 330


@lru_cache
def dyke():
    """The dyke's own picture in this one's columns and rows: 652 to 848 from row 122 on."""
    first, second = (Image.open(BACKDROPS / f'dress/ed-dyke-{part}.png').convert('RGBA') for part in 'cd')
    wall = Image.new('RGBA', (first.width + second.width, 120))
    wall.paste(first, (0, 0))
    wall.paste(second, (first.width, 0))

    return np.asarray(wall.crop((200, 26, 396, 104))).astype(int)


def wet():
    """The still water painted between the kerbs: dark, and green before it is anything else."""
    red, green, blue, there = np.moveaxis(dyke(), -1, 0)

    return (there > 0) & (green > red + 12) & (green >= blue) & (red + green + blue < 260)


def basins(look):
    """The short strokes of light that wander over the basins' painted water."""
    pixels = np.zeros((78, 196, 4), np.uint8)
    for left, right, line, cut in BASINS:
        cell = still_water()[look // 2].crop((cut, 0, cut + right - left, DEEPEST))
        water = np.asarray(tinted(cell, (1.05, 0.96, 0.86), quiet=0.3)).copy()
        water[water[..., :3].astype(int).sum(-1) < LIGHT] = 0
        pixels[line:line + DEEPEST, left:right] = water

    pixels[~wet()] = 0

    return Image.fromarray(pixels)


def pools(look):
    """The basins, the threads over the lip between them and out of the long one's notch, each before the
    green the painter let run down there."""
    size = (196, 78)
    run = look * ROUND // LOOKS
    falls = Image.new('RGBA', size)
    falls.alpha_composite(stream((4, 10), [('single-a', 0, 0)], run), (77, 38))
    falls.alpha_composite(stream((9, 26), [('thin-b', 0, 22)], run), (139, 50))
    falls.alpha_composite(landing(look, size, 78, (144,)))

    out = settled(tinted(basins(look), quiet=0.1), (0.68, 0.74, 0.7), 0.74, roof=122, over=0.45)
    out.alpha_composite(inked(falls, SPILT))

    return out


# the far water in the culvert's mouth as it catches the sky: where each short dash lies, how long it grows
# and with which look it is there, on the lake's own light tone
DASHES = [(3, 1, 4, 0), (7, 3, 3, 3), (1, 4, 3, 5)]
CAUGHT = np.array((176, 206, 188))


def twinkle(look):
    pixels = np.zeros((6, 12, 4), np.uint8)
    for left, row, longest, at in DASHES:
        near = max(0, 3 - min((look - at) % LOOKS, (at - look) % LOOKS))
        long = round(longest * near / 3)
        pixels[row, left : left + long] = (*(CAUGHT - 14 * (3 - near)), 255)

    return Image.fromarray(pixels)


FRAMES = {
    **{f'dress/ed-twinkle-small-{look}': partial(twinkle, look) for look in range(LOOKS)},
    **{f'dress/ed-weir-{look}': partial(weir, look) for look in range(LOOKS)},
    **{f'dress/ed-pools-{look}': partial(pools, look) for look in range(LOOKS)},
}
