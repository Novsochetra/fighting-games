"""What the quarrymen keep about the Laterite Cut and a blow breaks: a rack with their rope and saw, a
trough cut out of one block with rain standing in it, a splitter's wedges on their slab and the smith's basket of
charcoal. Eight frames in the mission's own breakables, each whole one before its broken one; the sheet keeps
whatever other frames it has.

    ~/flux3-env/bin/python pd_zone_cut_wares.py
"""
from PIL import Image

from pd_art import GAME
from pd_dress_hill_lift import finished, lift
from pd_dress_hill_tone import WOOD
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_blocks import MOSS
from pd_zone_cut_stack import WET, face
from pd_zone_cut_wares_kit import FLOOR, FRAME, POOL, TALL, brimming, edged, empty, put
from pd_zone_cut_wares_drawn import COAL, basket, coals, handsaw, iron_wedge, rack
from pd_zone_cut_wood import pole

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FIRST = 24


def rope_coil(width):
    return finished(lift('dress-raiders-r2b', 5, width, crop=(0, 0, 0.46, 1)), 'raid')


def mallet(width):
    return finished(lift('tile-foot-dress-r2', 3, width), 'cut')


def rack_whole():
    pixels = rack(empty())
    put(pixels, rope_coil(11), 5, FLOOR - 4)
    handsaw(pixels, (17, 12), 25)

    return edged(pixels)


def rack_broken():
    pixels = empty()
    pole(pixels, (3, FLOOR), (4, 14), (3, 2.4), WOOD, 4)
    pole(pixels, (2, FLOOR - 1), (27, FLOOR - 6), (3, 2.4), WOOD, 6)
    pole(pixels, (20, FLOOR - 5), (45, FLOOR - 1), (2.6, 3), WOOD, 7)
    put(pixels, rope_coil(11), 7, FLOOR + 1, 78)
    handsaw(pixels, (18, FLOOR - 9), 26, 3)
    put(pixels, mallet(8), 28, FLOOR, 70)

    return edged(pixels)


def trough_whole():
    """Its two ends stand over the water; it runs over at the right one, down that corner in a broken dribble, and moss
    has its front."""
    pixels = empty()
    left, top, wide, tall = 8, FLOOR - 14, 32, 14
    face(pixels, (left, top, wide, tall), 3.3, 41)
    pixels[top:top + 2, left + 6:left + wide - 5] = 0
    brimming(pixels, left + 6, left + wide - 5, top + 2)
    pixels[top + 4, left + 5:left + wide - 4, :3] *= 0.62
    for x in (*range(left + 1, left + 6), *range(left + wide - 5, left + wide - 1)):
        pixels[top, x, :3] = WET[x % 3]
    pixels[top + 1, left + wide - 5:left + wide - 1, :3] = POOL[1]
    pixels[top + 2:, left + wide - 6:, :3] *= 0.7
    for down in range(tall - 2):
        if down % 5 != 3:
            x = left + wide - 3 + (down > 6)
            pixels[top + 2 + down, x - (down % 5 == 1):x + 1, :3] = POOL[2 if down % 5 == 0 else 1]
    for x in range(left + 7, left + 17):
        for down in range((3, 5, 2, 4, 6, 3, 2, 4, 1, 2)[x - left - 7]):
            pixels[top + 3 + down, x, :3] = MOSS[max(3 - down - (x % 3 == 0), 0)]

    return edged(pixels)


def trough_broken():
    pixels = empty()
    for (left, wide, tall), seed in (((6, 15, 12), 42), ((25, 17, 10), 43)):
        face(pixels, (left, FLOOR - tall, wide, tall), 3.2, seed)
    for row in range(12):
        pixels[FLOOR - 12 + row, 21 - row // 3:22] = 0
        pixels[FLOOR - 12 + row, 24:26 + (11 - row) // 3] = 0
    pixels[FLOOR - 12:FLOOR - 10, 11:18] = 0
    pixels[FLOOR - 10:FLOOR - 8, 28:38] = 0
    brimming(pixels, 28, 38, FLOOR - 8)
    picture = edged(pixels)
    pixels = rgba(picture)
    for x in range(12, 40):
        pixels[FLOOR, x] = (*POOL[2 if x % 9 < 3 else 1], 255)

    return picture_of(pixels)


def wedges_whole():
    """On a slab of the same stone: three in a row, no two as far in, and the mallet that drives them."""
    pixels = empty()
    face(pixels, (11, FLOOR - 6, 26, 6), 3.6, 51)
    pixels[FLOOR - 6, 12:36, :3] = WET[0]
    for x, tall in ((13, 9), (19, 11), (25, 9)):
        iron_wedge(pixels, x, FLOOR - 5, tall)
    put(pixels, mallet(9), 28, FLOOR - 4, -14)

    return edged(pixels)


def wedges_broken():
    pixels = empty()
    face(pixels, (8, FLOOR - 5, 13, 5), 3.4, 52)
    face(pixels, (26, FLOOR - 4, 12, 4), 3.2, 53)
    for left, foot, turn in ((18, FLOOR, 74), (10, FLOOR - 5, 96)):
        lone = empty()
        iron_wedge(lone, 10, 20, 9)
        put(pixels, picture_of(lone), left, foot, turn)
    put(pixels, mallet(9), 26, FLOOR - 3, 84)

    return edged(pixels)


def charcoal_whole():
    pixels = coals(empty(), (14, 34), FLOOR - 12, 5, 61)
    basket(pixels, (12, FLOOR - 13, 24, 13))

    return edged(pixels)


def charcoal_broken():
    pixels = coals(empty(), (6, 30), FLOOR - 1, 7, 62)
    tipped = empty()
    basket(tipped, (12, 9, 20, 11))
    put(pixels, picture_of(tipped), 26, FLOOR, -62)
    for x, row in ((4, 27), (9, 26), (33, 27), (43, 27)):
        pixels[row, x:x + 2] = (*COAL[2], 255)

    return edged(pixels)


FRAMES = (rack_whole, rack_broken, trough_whole, trough_broken, wedges_whole, wedges_broken, charcoal_whole,
          charcoal_broken)

if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    out = Image.new('RGBA', (max(sheet.width, (FIRST + len(FRAMES)) * FRAME), TALL))
    out.paste(sheet, (0, 0))
    for i, make in enumerate(FRAMES):
        out.paste(make(), ((FIRST + i) * FRAME, 0))
    out.save(SHEET, optimize=True)
    print(SHEET.name, out.size)
