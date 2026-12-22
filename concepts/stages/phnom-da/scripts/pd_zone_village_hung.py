"""What hangs under the village's decks besides the gourd, the fish and the kettle: a string of
chillies, a fish trap, a coiled net with its floats, a net hung out by its head rope, a hammock. Each hangs from its
top middle, lit from the left."""
import numpy as np

from pd_zone_village_matter import CANE, INK, blank, box, glow_on, inked
from pd_zone_village_water import TIMBER

CHILLI = [(70, 20, 24), (130, 34, 32), (184, 56, 42), (226, 112, 76)]
WEAVE = [(62, 48, 36), (98, 78, 52), (136, 110, 72), (176, 150, 102)]
CORD = [(70, 66, 56), (112, 106, 88), (156, 148, 120)]
FLOAT = [(120, 70, 40), (184, 120, 64)]
SLING = [(62, 66, 80), (98, 102, 116), (138, 142, 148)]
STRIPE = (150, 58, 46)


def string(canvas, x, top, bottom, colour=CANE[2]):
    box(canvas, x, top, x + 1, bottom, colour)


def chillies(height=26):
    """Red chillies tied by their stalks down a cord, each a short curve hanging its own way."""
    canvas = blank(11, height)
    string(canvas, 5, 0, height - 3)
    rng = np.random.default_rng(14)
    for top in range(3, height - 5, 3):
        side = 1 if top // 3 % 2 else -1
        for i in range(5):
            x = 5 + side * (1 + i // 2)
            y = top + i
            canvas[y, x] = (*CHILLI[3 if i == 0 else 2 if side < 0 else 1], 255)
            canvas[y, x + side] = (*CHILLI[0], 255)
        canvas[top, 5] = (84, 118, 58, 255) if rng.random() < 0.7 else canvas[top, 5]

    return inked(canvas, 'lrb')


def fish_trap(height=24):
    """A woven fish trap hung by its loop: a long cone, its mouth a ring of cane at the foot."""
    canvas = blank(14, height)
    string(canvas, 6, 0, 4)
    for y in range(4, height - 2):
        half = 1 + round(5 * ((y - 4) / (height - 7)) ** 0.8)
        for x in range(7 - half, 7 + half):
            twill = (x + y) % 3 == 0
            level = 3 - (x >= 7) - (x >= 7 + half // 2) - (1 if twill else 0)
            canvas[y, x] = (*WEAVE[max(0, level)], 255)
    box(canvas, 1, height - 2, 13, height, CANE[3])
    box(canvas, 7, height - 2, 13, height, CANE[1])
    # the lamp under the market hangs a trap's length to its right
    glow_on(canvas, (30, 14), 34, 0.7)

    return inked(canvas)


def net_coil(height=22):
    """A cast net gathered and hung on its line: a long bundle of cord, its floats in a row."""
    canvas = blank(13, height)
    string(canvas, 6, 0, 3, CORD[1])
    for y in range(3, height - 1):
        half = 2 + round(3 * np.sin(np.pi * (y - 2) / (height - 2)))
        for x in range(6 - half, 7 + half):
            canvas[y, x] = (*CORD[2 if x < 6 and (x + y) % 2 else 1 if (x - y) % 3 else 0], 255)
    for y in (8, 12, 16):
        box(canvas, 3, y, 5, y + 2, FLOAT[1])
        box(canvas, 4, y + 1, 5, y + 2, FLOAT[0])

    return inked(canvas)


def net_swag(width=30, height=26):
    """A fishing net hung out by its head rope from two pegs, three cork floats on it, the mesh let
    down in one long loop with its hem of weights."""
    canvas = blank(width, height)
    for x in range(1, width - 1):
        share = (x - 1) / (width - 3)
        rope = 1 + round(4 * np.sin(np.pi * share))
        hem = 9 + round((height - 12) * np.sin(np.pi * min(1, share * 1.25 + 0.04)) ** 0.8) if share < 0.8 else rope + 3
        for y in range(rope, hem):
            if (x + y) % 4 == 0 or (x - y) % 4 == 0:
                canvas[y, x] = (*CORD[2 if (x - y) % 4 == 0 and share < 0.6 else 1], 255)
        canvas[hem, x] = (*CORD[0 if x % 3 else 2], 255)
        canvas[rope, x] = (*CORD[2], 255)
        canvas[rope + 1, x] = (*INK, 255)
    for x in (6, 14, 22):
        top = round(4 * np.sin(np.pi * (x - 1) / (width - 3)))
        box(canvas, x - 1, top - 1, x + 4, top + 4, INK)
        box(canvas, x, top, x + 3, top + 3, FLOAT[1])
        box(canvas, x + 2, top + 1, x + 3, top + 3, FLOAT[0])
        box(canvas, x, top + 2, x + 3, top + 3, FLOAT[0])
    for x in (0, width - 2):
        box(canvas, x, 0, x + 2, 4, TIMBER[4])

    return canvas


def hammock(width=30, height=16):
    """A cloth hammock hung under the deck by its two ends, sagging low in its middle."""
    canvas = blank(width, height)
    for x in range(width):
        share = x / (width - 1)
        bottom = 3 + round((height - 6) * np.sin(np.pi * share))
        top = max(0, bottom - 3 - round(2 * np.sin(np.pi * share)))
        for y in range(top, bottom + 1):
            canvas[y, x] = (*SLING[2 if y == top else 0 if y == bottom else 1], 255)
        # the sarong's woven band runs along the cloth
        if bottom - 1 > top:
            canvas[bottom - 1, x] = (*STRIPE, 255)
    for x in (0, 1, width - 2, width - 1):
        string(canvas, x, 0, 3, CORD[2])

    return inked(canvas, 'lrb')


HUNG = {'chillies': chillies, 'fish-trap-hung': fish_trap, 'net-coil': net_coil, 'net-swag': net_swag,
        'hammock': hammock}
