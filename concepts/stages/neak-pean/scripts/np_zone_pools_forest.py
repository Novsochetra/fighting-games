"""The Four Pools' forest, cut from the paintings `o-*` in chatgpt/rework and from `root-gate-a`: the farthest
wood in its own light, a few tall trunks, the temple a fig has grown over, and the garden's ruined wall. All
of it is air: each plane keeps a few tones that lie close together, so nothing in it is as sharp as the road.

Columns are each layer's own: `where(x, parallax, shift)` gives the one that stands in the middle of
the screen when the camera shows the zone's offset `x` there.
"""
import numpy as np
from PIL import Image

from np_art import MISSION, graded, painting, trimmed
from np_layers_temple_kit import canvas, flipped, image, pixels, put
from np_pools_paint import art, far_off, things
from np_whole import whole

MID, UNDER, BANK = (0.35, -110), (0.6, -180), (0.7, -210)
# straw where the light stands between the trunks, and greyer jade the nearer a plane is
STRAW, GOLD, JADE, DAMP = (232, 216, 168), (202, 198, 152), (170, 176, 134), (150, 162, 124)
# the middle row's trees are three quarters of the size they were painted, tall enough to leave the screen
MIDDLE = 300
# the garden's leaves are olive and gold, not the paintings' mint
OLIVE = (1.0, 1.0, 0.84)
# the temple's middle: behind the emptied pool, clear of the lion and of the round sanctuary
TEMPLE = 632
# its door, in its own picture
DOOR = (118, 83, 130, 115)
# the wall's two stretches by turns, (its first column, which, the row under its foot): the gate stands behind
# the first pool, and the second is painted higher, so it stands lower for its coping to run on
RUIN = [(-25, 1, 161), (359, 0, 154), (743, 1, 161), (1127, 0, 154)]
# the young tree on the first stretch stands before the roots of the great fig, so it is a step darker than they:
# its columns, the row its trunk meets the coping, how dark, and how much of that is left in its foot
YOUNG_TREE, COPING, SHADED, FOOT_SHARE = (238, 302), 41, (0.72, 0.79, 0.76), (262, 273, 47, 0.5)


def where(x, depth):
    parallax, shift = depth

    return round(192 + (x - 192) * parallax - shift)


def tree(sheet, index, wide):
    """One of the six painted trees: `wide` 384 is the size it was painted, 192 half of it."""
    return things(f'o-trees-{sheet}', wide, 24, gap=4, smallest=120)[index]


def sown(out, depth, spots, look):
    """Trees with their feet's middle at the zone's offsets, their lowest row over `foot`."""
    for x, (sheet, index, wide), turned, foot in spots:
        piece = look(tree(sheet, index, wide))
        piece = flipped(piece) if turned else piece
        put(out, piece, where(x, depth) - piece.width // 2, foot)

    return out


def hazy(share, tones, air=GOLD):
    return lambda piece: far_off(graded(piece, multiply=OLIVE, saturation=0.7), share, tones, air)


def growth(row):
    """One of the two strips of undergrowth, `row` 0 the misty one."""
    top, foot = ((170, 210), (216, 255))[row]

    return art('o-under').crop((0, top, 384, foot))


def along(out, piece, foot, start=0):
    for x in range(start, out.width, piece.width):
        out.alpha_composite(piece, (max(x, 0), foot - piece.height), (max(-x, 0), 0))

    return out


def closed(out, row, colour):
    """Nothing but shade under a strip's foot."""
    out.paste((*colour, 255), (0, row, out.width, out.height))

    return out


def sky():
    """The far wood in its own light, laid so that its clearing opens beside the stone horse where the view
    comes to rest; what is left on the right is the same wood turned, so its trunks and crowns run on."""
    wood = graded(art('o-wood-far-b', None, 24, False), multiply=(1.05, 0.95, 0.78), saturation=0.82)
    wood = graded(far_off(wood, 0.42, 7, STRAW), multiply=(0.93, 0.92, 0.92))
    wood = wood.crop((0, 24, wood.width, 240))
    out = Image.new('RGBA', (520, 216))
    out.paste(wood, (-40, 0))
    out.paste(flipped(wood), (wood.width - 40, 0))

    return out


def mid():
    """Old trunks that leave the picture at its top, a wide space between each and the next."""
    out = canvas(860)
    spots = [(-330, ('a', 1, MIDDLE), False, 162), (-60, ('b', 2, MIDDLE), True, 162), (262, ('a', 0, MIDDLE), False, 162),
             (1010, ('b', 2, MIDDLE), True, 162), (1330, ('a', 1, MIDDLE), True, 162)]
    sown(out, MID, spots, hazy(0.66, 6))
    along(out, hazy(0.66, 4)(growth(0)), 168, -70)

    return closed(out, 166, (166, 170, 126))


def under():
    out = canvas(1100)
    spots = [(-250, ('b', 2, 384), False, 178), (330, ('a', 2, 384), True, 178), (1130, ('a', 1, 384), False, 180)]
    sown(out, UNDER, spots, hazy(0.54, 8, JADE))
    along(out, hazy(0.52, 5, JADE)(growth(0)), 176, -140)

    return closed(out, 174, (110, 130, 102))


def temple():
    """The gate a fig has grown over, as far off as the wall it stands behind."""
    whole = trimmed(painting(str(MISSION / 'chatgpt/root-gate-a.png'), width=250, colours=40))
    far = pixels(far_off(graded(whole, multiply=(0.94, 0.98, 0.86), saturation=0.66), 0.68, 7, JADE)).astype(float)
    left, top, right, foot = DOOR
    # the day falls on the floor behind its door, which is painted as one flat dark
    day = np.clip((np.arange(top, foot) - top - 3) // 3 / 8, 0, 0.6)[:, None, None]
    far[top:foot, left:right, :3] += (np.array(JADE) - far[top:foot, left:right, :3]) * day

    return image(far.astype(np.uint8))


def ruin(stretch):
    """The enclosure's wall: 0 has its gate and a tree, 1 its window; each ends where the other begins."""
    wall = art('o-ruin-far-b')
    top, foot = ((0, 117), (117, 208))[stretch]
    piece = hazy(0.46, 7, DAMP)(graded(whole(trimmed(wall.crop((0, top, wall.width, foot)))), multiply=(1.08, 0.98, 0.86)))

    return piece if stretch else shaded_tree(piece)


def shaded_tree(piece):
    values = pixels(piece).astype(float)
    left, right = YOUNG_TREE
    values[:COPING, left:right, :3] *= SHADED
    left, right, row, share = FOOT_SHARE
    values[COPING:row, left:right, :3] *= 1 - (1 - np.array(SHADED)) * share

    return image(values.round().astype(np.uint8))


def bank():
    """The garden's old enclosure in its ferns behind the pools, and the temple over it."""
    out = canvas(1180)
    gate = temple()
    put(out, gate, where(TEMPLE, BANK) - gate.width // 2, 136)
    for column, stretch, foot in RUIN:
        wall = ruin(stretch)
        # its lowest ferns once more under its foot, where the nearer ones let the light through
        put(out, wall.crop((0, wall.height - 12, wall.width, wall.height)), column, 163)
        put(out, wall, column, foot)

    ferns = graded(growth(1), multiply=(0.86, 0.88, 0.84), saturation=0.6)
    along(out, far_off(ferns, 0.26, 8, (104, 120, 92)), 178, -230)

    return closed(out, 177, (40, 66, 60))


def layers():
    return {'pool-sky': sky(), 'pool-mid': mid(), 'pool-under': under(), 'pool-bank': bank()}
