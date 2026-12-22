"""The basin on the shelf at the great chamber's door: a bowl the drip off the roof has built itself out of
flowstone, brim full, running over its lip in two threads down its own folds. Its body is the painted
stalagmites' own mound, what stood on it taken off."""
import numpy as np

from pd_art import painting, pieces
from pd_hill_kit import picture_of, rgba
from pd_kit_matter import noise
from pd_zone_cave_covers import FLOW, light_of
from pd_zone_cave_stone import SHADE
from pd_zone_cave_water import CLEAR

# the painting so wide that the mound is 40 pixels across, and the mound's first row in it
ACROSS, FIRST = 146, 25
# room over the lip for what the drip throws up
OVER = 5
# its lip as (column, rows over the water): a lump at either end, the water's own line between them
LIP = [(0, -6), (2, -2), (4, 1), (7, 2), (9, 1), (10, -1), (29, -1), (30, 1), (33, 2), (35, 0), (37, -3), (40, -8)]
LINE = 9
WATER = (10, 30)
MIDDLE = 20
# where it runs over: the column at the lip, and how far it strays by the foot
THREADS = [(14, -3), (26, 3)]
FRAMES, RINGS = 4, 3
# its near lip stands a row over the water here, and the water catches the light in a short dash on either side: whole,
# the brim is one ruled line across the stone
LUMP = (16, 21)
DASHES = [(12, 16), (22, 28)]
# how far its foot may run down the shelf's face
TONGUE = 6


def mound():
    """The painted mound on the camp's own ramp of old flowstone, its far side lifted out of black."""
    pixels = rgba(pieces(painting('hide-cave', ACROSS))[0])[FIRST:].astype(float)
    solid = pixels[..., 3] > 0
    height, width = solid.shape
    tones = np.clip((light_of(pixels) - 14) / 200, 0, 1) * 5.2 + 0.5 + noise((width, height), (4, 9), 691) * 0.4
    top = LINE - np.interp(np.arange(width), *zip(*LIP)).round().astype(int) - OVER
    y = np.arange(height)[:, None]
    solid &= y >= top[None]
    # its brow, where the light of the hole and the torch lie on the wet stone
    tones += np.where(y - top[None] < 2, 1.6 - (y - top[None]) * 0.8, 0)
    pixels[..., :3] = FLOW[np.clip(tones, 0, 6).round().astype(int)]
    pixels[~solid] = 0
    # cut where most of it still carries it, or it would stand on two of its drips
    foot = np.flatnonzero(solid.sum(1) > width * 0.8).max() + 1

    return np.pad(tongued(pixels[:foot]), ((OVER, 0), (0, 0), (0, 0)))


def tongued(pixels):
    """Its foot has run on over the rim of the shelf, in tongues of every length."""
    height, width = pixels.shape[:2]
    lengths = np.clip(2.4 + 2.2 * np.sin(np.arange(width) * 0.85 + 0.6) + noise((width, 8), (3, 8), 693)[0] * 2.4, 0, TONGUE)
    grown = np.pad(pixels, ((0, TONGUE), (0, 0), (0, 0)))
    for x, long in enumerate(lengths.round().astype(int)):
        if pixels[-1, x, 3]:
            for down in range(long):
                grown[height + down, x] = (*FLOW[1], 255) if down == long - 1 else pixels[height - 2 - down % 3, x]

    return grown


def shaded(pixels):
    """What it lies on is in its shade for two rows under every tongue."""
    grown = np.pad(pixels, ((0, 2), (0, 0), (0, 0)))
    for x in np.flatnonzero(pixels[..., 3].any(0)):
        foot = np.flatnonzero(pixels[:, x, 3]).max() + 1
        for row, dark in enumerate((150, 70)):
            grown[foot + row, x] = (*SHADE, dark)

    return grown


def threads(pixels):
    """Every pixel of the two threads, down the folds from the lip to the foot: which one, its row and its column."""
    for thread, (column, stray) in enumerate(THREADS):
        for row in range(LINE + 2, len(pixels)):
            share = (row - LINE) / (len(pixels) - LINE)
            x = column + round(stray * share + np.sin(row * 0.6 + thread * 2) * 0.8)
            if pixels[row, x, 3] > 0:
                yield thread, row, x


def basin():
    """The stone, the water that stands in it and the wet the two threads have left."""
    pixels = mound()
    first, last = WATER
    pixels[LINE + 1, first:last] = (*CLEAR[0], 255)
    pixels[LINE + 2, first:last, :3] = FLOW[5]
    pixels[LINE + 1, slice(*LUMP), :3] = FLOW[6]
    for _, row, x in list(threads(pixels)):
        pixels[row, x, :3] = CLEAR[0]

    return picture_of(shaded(pixels))


def running(frame):
    """The light that goes down the threads, laid over the stone."""
    stone = mound()
    pixels = np.zeros_like(stone)
    for thread, row, x in threads(stone):
        beat = (row - frame * 4 + thread * 7) % 16
        if beat < 7:
            pixels[row, x] = (*CLEAR[4 if beat in (3, 4) else 2], 230)
    for start, end in DASHES:
        # they shiver, or they read as one more rim of stone
        for x in range(start + (frame % 2), end - (frame == 2)):
            pixels[LINE + 1, x] = (*CLEAR[4 if (x + frame * 3) % 9 < 3 else 3], 200)

    return picture_of(np.pad(pixels, ((0, 2), (0, 0), (0, 0))))


def ring(frame):
    """What the drip leaves on the water: a crown of drops, then a ring that runs out to both ends."""
    first, last = WATER
    pixels = np.zeros((OVER + 1, last - first, 4))
    middle = MIDDLE - first
    for side in (-1, 1):
        for step in range(3):
            x = middle + side * (1 + frame * 3 + step)
            if 0 <= x < last - first:
                pixels[-1, x] = (*CLEAR[4 if step < 2 else 2], 240 - frame * 40)
    for x, up in ((-2, 2), (3, 3), (0, 4), (1, 1)) if frame == 0 else ():
        pixels[-1 - up, middle + x] = (*CLEAR[4], 220)

    return picture_of(pixels)
