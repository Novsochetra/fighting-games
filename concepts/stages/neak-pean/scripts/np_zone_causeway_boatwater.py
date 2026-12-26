"""What of the raiders' boat house (np_zone_causeway_boathouse.py) lies under the lake's line: its two piers down to
the bed on their own courses, the dark old wall between them, and the image of the hull in the still water."""
import numpy as np
from PIL import Image

from np_settle import settled
from np_zone_causeway_painted import masonry, tinted

# what the still water gives back of the hull: so many rows, so dark, and between which columns
MIRRORED, DIMMED, KEEL = 7, (0.42, 0.56, 0.6), (30, 98)
DARK = (0.3, 0.4, 0.47)
# the rows of the hull under the line
SUNK = 3
# the columns between its two piers
BETWEEN = (17, 113)
# the piers' courses that come once more under their last one
COURSES = (52, 64)
# (a wet course's rows, how far its stone stands into the dark on the left, and on the right), so that the room
# under the water has no straight sides
TOOTHED, PIER = ((52, 64, 3, 2), (64, 76, 0, 5), (76, 90, 5, 1)), 9


def under_water(house, line, depth):
    """The two piers down to the lake's bed, and the old masonry behind them with next to no light on it."""
    left, right = BETWEEN
    out = Image.new('RGBA', (house.width, depth))
    out.paste(house, (0, 0))
    out.paste(house.crop((0, COURSES[0], house.width, COURSES[1])), (0, house.height))
    back = settled(tinted(masonry('cw-wall-b', 256, colours=28, keyed=False), DARK))
    out.paste(back.crop((60, 30, 60 + right - left, 30 + out.height - line)), (left, line))
    for top, foot, on_left, on_right in TOOTHED:
        out.paste(out.crop((left - PIER, top, left, foot)), (left - PIER + on_left, top))
        out.paste(out.crop((right, top, right + PIER, foot)), (right - on_right, top))

    return out


def image_of(boat, line):
    """The hull upside down in the still water, broken into level strokes the deeper it goes."""
    pixels = np.asarray(boat).copy()
    pixels[:, :KEEL[0]] = pixels[:, KEEL[1]:] = 0
    out = np.zeros_like(pixels)
    chance = np.random.default_rng(5)
    for down in range(MIRRORED):
        row = pixels[line - 1 - down].copy()
        row[:, :3] = (row[:, :3] * DIMMED).round()
        row[np.repeat(chance.random(len(row) // 7 + 1) < down / MIRRORED, 7)[:len(row)]] = 0
        out[line + SUNK + down] = row

    return Image.fromarray(out)
