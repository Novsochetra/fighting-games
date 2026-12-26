"""Every fall's body out of rework/w-falls-b: eight bundles of upright threads, dark between them, that run
down for ever, and the crest of rework/w-overflow they come over a lip with. `inked` puts any painted piece
into the six tones of the place it falls in, so a fall, its crest and its foot are one water.

    from np_water_falls import CAUSEWAY, fall
    fall('dress/cw-fall', CAUSEWAY, 22, [('thin-b', 1, 0), ('single-a', 13, 30)], [('narrow', 1, 0)], [(5, 'burst')])
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_spray import REWORK, water
from np_water_join import endless, placed, run_down, turned
from np_water_pieces import crowns, small_feet
from np_water_ring import light_of

# across the whole painting: the painter's own pixels
WIDE = 192
TOP, FOOT = 28, 100
# the columns of each bundle; two of every width, two paintings of one fall
BODIES = {
    'broad-a': (7, 40), 'broad-b': (48, 79), 'middle-a': (88, 103), 'middle-b': (112, 126),
    'thin-a': (136, 142), 'thin-b': (151, 160), 'single-a': (168, 172), 'single-b': (181, 185),
}
# rows of a round, and how many of the painting's rows its two ends share
ROUND, SHARED = 64, 8

# the light of the painter's six inks, and what they are in each place, from the crests to the gaps
INKS = (246, 214, 183, 120, 87, 58)
EDGE = ((178, 200, 172), (156, 186, 162), (134, 170, 150), (108, 148, 132), (86, 126, 114), (70, 110, 102))
CAUSEWAY = ((186, 204, 172), (156, 188, 160), (124, 168, 146), (82, 130, 116), (58, 104, 96), (44, 80, 76))
POOLS = ((190, 200, 164), (158, 184, 150), (122, 162, 136), (76, 124, 106), (52, 96, 84), (40, 74, 66))
CONDUIT = ((142, 176, 160), (118, 156, 144), (92, 134, 126), (62, 102, 100), (44, 80, 82), (32, 60, 64))
# the low falls from step to step, half before the dark stone and half before the pale halls
STEPS = ((150, 182, 166), (126, 162, 150), (100, 140, 130), (74, 114, 109), (58, 95, 94), (48, 80, 82))
# before the pale halls that lie in the day behind the vault: hardly darker than those, or its gaps are strings
CURTAIN = ((174, 202, 184), (150, 184, 168), (126, 162, 148), (100, 138, 128), (84, 120, 114), (72, 106, 104))
# its gaps no darker than the wall, or it is a plait
WELL = ((132, 166, 146), (108, 146, 130), (88, 128, 114), (68, 106, 98), (54, 88, 84), (44, 74, 71))
# the flood that breaks into the well, whiter than what trickles there
FLOOD = ((160, 194, 172), (132, 170, 150), (100, 142, 128), (62, 106, 98), (42, 80, 78), (30, 58, 58))
ISLAND = ((214, 226, 200), (172, 208, 190), (126, 184, 172), (72, 142, 140), (44, 108, 114), (32, 82, 92))


@lru_cache
def sheet():
    return water(REWORK / 'w-falls-b.png', width=WIDE, count=6)


@lru_cache
def body(name):
    """One bundle, 64 rows to a round."""
    left, right = BODIES[name]

    return endless([sheet().crop((left, TOP, right, FOOT))], SHARED)


def stream(size, parts, run=0):
    """Bundles side by side, clear between: each part its name, its left column, how far it is ahead of the
    others and, with a fourth item, turned round."""
    out = Image.new('RGBA', size)
    for name, left, ahead, *turn in parts:
        one = run_down(body(name), (body(name).width, size[1]), run + ahead)
        out.alpha_composite(placed(turned(one) if turn else one, size, (left, 0)))

    return out


def without_pinholes(pixels):
    """A single clear pixel with water on all four sides takes the colour beside it."""
    solid = np.pad(pixels[..., 3] > 0, 1)
    hole = ~solid[1:-1, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:] & solid[:-2, 1:-1] & solid[2:, 1:-1]

    return np.where(hole[..., None], np.roll(pixels, 1, 1), pixels)


def inked(picture, tones):
    """Each pixel in the tone of the ink that is as light as it is, and no pinhole between them."""
    pixels = without_pinholes(np.asarray(picture.convert('RGBA')))
    light = light_of(pixels[..., :3].astype(float))
    ink = np.abs(light[..., None] - np.array(INKS)).argmin(-1)
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = np.array(tones)[ink][solid]

    return Image.fromarray(pixels)


# pieces of the crest of rework/w-overflow, its columns and rows on the painter's own pixels
CRESTS = {'round': (152, 79, 166, 82), 'narrow': (58, 79, 67, 82), 'small': (13, 79, 20, 82), 'drop': (74, 79, 78, 82)}
LIPS, FEET = 2, 4
# rows of a foot's picture, the row its floor is on, and how far it reaches out to both sides of the fall
FOOT_TALL, FLOOR, BESIDE = 16, 13, 12
# the order in which a crown and a small burst come up and sink again, and how each stands
CROWN, BURST = (0, 1, 3, 1), (0, 2, 1, 3)


@lru_cache
def overflowing():
    return water(REWORK / 'w-overflow.png', width=WIDE, count=7)


@lru_cache
def poured():
    return water(REWORK / 'w-overflow-2.png', width=WIDE, count=7, on_stone=False)


def crest(wide, parts, look):
    """What bends over the lip: `(name, left column, row)` each, a pixel aside and back."""
    out = Image.new('RGBA', (wide, 4))
    for i, (name, left, top) in enumerate(parts):
        piece = overflowing().crop(CRESTS[name])
        out.alpha_composite(placed(turned(piece) if (look + i) % 2 else piece, out.size, (left + look % 2, top)))

    return out


def foot(look, size, floor, struck):
    """Where threads strike: `(middle, kind)` each, on its own beat, its floor above the row `floor`: a
    crown's foot for a thread, a small burst for more."""
    out = Image.new('RGBA', size)
    for i, (middle, kind) in enumerate(struck):
        beat = (look + i * 2) % 4
        piece = small_feet()[BURST[beat]] if kind == 'burst' else crowns()[CROWN[beat]]
        piece = turned(piece) if (look + i) % 2 else piece
        out.alpha_composite(placed(piece, size, (middle - piece.width // 2, floor - piece.height)))

    return out


def fall(name, tones, wide, threads, crests, struck):
    """All pictures of one fall, by name: its body, its lip in two looks, its foot in four
    (neak-pean-air-falls.js hangs them)."""
    lips = {f'{name}-lip-{i}': crest(wide, crests, i) for i in range(LIPS)} if crests else {}
    wider, struck = (wide + BESIDE * 2, FOOT_TALL), [(at + BESIDE, kind) for at, kind in struck]
    feet = {f'{name}-foot-{i}': foot(i, wider, FLOOR, struck) for i in range(FEET)}
    falling = {name: stream((wide, ROUND), threads), **lips}
    # the foam no lighter than the threads that make it, or the eye goes to the foot
    quiet = (tones[1], *tones[1:])

    return {
        **{one: inked(picture, tones) for one, picture in falling.items()},
        **{one: inked(picture, quiet) for one, picture in feet.items()},
    }
