"""The Deep: a wall so far off that it is only haze with the day's last light on it, tall columns about
the white fall where it meets the second lake, and near the road the bats' ledges and the mine.
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded, toward
from pb_layers_cave_air import swept
from pb_layers_cave_dark import part, slice_of
from pb_layers_cave_deep_fall import FALL_AT, fall_frames, mist, water
from pb_layers_cave_deep_near import front, mine, near
from pb_layers_cave_kit import calmed, joined, mirrored, placed

FAR_WIDE, MID_WIDE = 480, 700
LAKE = 150
SCRAPS = (74, 136)
SLATE = (0x4a, 0x72, 0x8a)
PALE = (0x6e, 0x98, 0xac)


def standing(name, width, x, foot=LAKE, turned=False):
    piece = part(name, width)
    piece = mirrored(piece) if turned else piece

    return piece, x, foot - piece.height


def wall(left, right, width, turned=False):
    """A stretch of the far wall from the lake up, its height cut to the screen's."""
    piece = slice_of(left, right, 288 - LAKE * 624 / width, 288, width)
    piece = piece.crop((0, piece.height - LAKE, piece.width, piece.height))

    return mirrored(piece) if turned else piece


def uncapped(picture):
    """The pale caps of near ledges a stretch still holds are filled with the wall beside them."""
    values = np.asarray(picture).copy()
    for _ in range(4):
        caps = (values[..., 0] > 168) & (values[..., 0].astype(int) + 12 > values[..., 2])
        values[caps] = np.roll(values, 23, axis=1)[caps]

    return Image.fromarray(values, 'RGBA')


def unhooked(picture):
    """Ends of nearer ledges that hang over the mist with nothing to hang on become the wall beside them."""
    values = np.asarray(picture).copy()
    low = np.zeros(values.shape[:2], bool)
    low[SCRAPS[0]:SCRAPS[1]] = True
    for _ in range(6):
        red, green, blue = (values[..., channel].astype(int) for channel in range(3))
        scraps = low & ((blue - red < 34) | (green < 78))
        values[scraps] = np.roll(values, 19, axis=1)[scraps]

    return Image.fromarray(values, 'RGBA')


def only_air(picture):
    values = np.asarray(picture).copy()
    values[values[..., 0].astype(int) + 30 > values[..., 2]] = 0

    return swept(Image.fromarray(values, 'RGBA'))


def far():
    stretches = [
        wall(478, 518, 560, turned=True), wall(254, 346, 560), wall(430, 518, 500),
        wall(254, 346, 660, turned=True), wall(478, 518, 700), wall(430, 480, 560, turned=True), wall(254, 346, 480),
        wall(478, 518, 620), wall(430, 480, 700), wall(254, 346, 520, turned=True),
    ]
    whole = stretches[0]
    for each in stretches[1:]:
        whole = joined(whole, each, 12)

    lit = placed(FAR_WIDE, [(unhooked(uncapped(whole)), 0, 0), (only_air(part('light', 560, whole=True)), -4, -6)])

    return toward(calmed(lit, rounds=2, least=3), PALE, 0.28)


def middle():
    items = [
        (water(MID_WIDE), 0, LAKE - 2),
        standing('twin-post', 624, 14),
        standing('pillar-left', 560, 96, LAKE + 3),
        standing('pillar-mid', 624, FALL_AT - 86),
        standing('pillar-right', 624, FALL_AT + 40),
        standing('pillar-left', 700, 452, LAKE + 4, turned=True),
        standing('pillar-mid', 500, 560, turned=True),
        (part('shelf-a'), 536, 96),
        (mist(), FALL_AT - 122, LAKE - 62),
        standing('rocks', 520, 24, LAKE + 14),
        standing('isle', 560, FALL_AT + 70, LAKE + 12),
        standing('stand', 560, 500, LAKE + 20),
        standing('rocks', 440, 640, LAKE + 10, turned=True),
    ]

    return toward(placed(MID_WIDE, items), SLATE, 0.24)


def build():
    save(folded(far(), 24), 'deep-far.png')
    save(folded(middle(), 32), 'deep-columns.png')
    save(folded(fall_frames(), 12), 'deep-fall-flow.png')
    save(folded(near(), 32), 'deep-near.png')
    save(folded(mine(), 32), 'deep-mine.png')
    save(folded(front(), 16), 'deep-front.png')
