"""The weir at the head of the Drowned Causeway, out of ../chatgpt/rework/cw-weir.png: its wall with the two
low mouths and the little spout (`cw-weir`, over the kit's stones, from the screen's row TOP on), and the
buttress that stands before both waters, with the stones that slid down beside it (`cw-weir-pier`,
c-banks.png); and, where the zone's lake ends, the foot of the Pools' own corner (`cw-pools-pier`). The falling
water is a picture of its own (np_water_causeway.py).
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_weir.py"""
import numpy as np
from PIL import Image

from np_art import pieces, save
from np_planes import calmed
from np_settle import settled
from np_zone_causeway_painted import LAKE, cut, drowned, masonry, stone, tinted, walked
from np_zone_pools_stone import way_corner

# eleven of the painting's px to one of the game's
WIDE = 140
# its paving lies on the road's line, row 128 of the screen, under two rows of moss; its sills on row 173
TOP, PIER_TOP = 126, 150
# the Pools' corner is painted from the row 136 on; the lake would end across its face from just under this one
CORNER_TOP, CORNER_FOOT = 136, 170
# the rows of its paving and of the moss on it
PAVING = 10
# the two mouths' columns and rows, and how far into the wall they go: the same old masonry, next to no light on it,
# from the place in it where both mouths have joints and small courses, so that neither is a flat hole
MOUTHS = (6, 26, 55, 50)
DARK, COURSES = (0.29, 0.38, 0.43), (20, 122)
# the high water that stands in them up to the sill, in the same dark: a strip of ../chatgpt/rework/i-lake.png, where in
# it each mouth's own light lies (left, top), and from which of their rows on
HIGH_WATER, GLIMMERS, BRIM = dict(multiply=(0.6, 0.43, 0.41), saturation=0.62), ((40, 27), (208, 21)), 13
# the painter has them mossy and dark under the lake already, more than the stones they stand among
SLIMY, SUNK = (1.02, 1.16, 1.22), (0.58, 0.7, 0.68)
# the heap at the buttress' left foot: which of the banks, how wide they are cut, how far it goes in behind
HEAP, HEAP_WIDE, TUCKED = 5, 170, 8
# its dry top is redder than the wall; and no joint is darker than this, or the pier is drawn in black ink
LESS_RED, INK = dict(multiply=(0.94, 1.02, 1.04), saturation=0.7), (46, 45, 36)


def painted():
    pale, brown = (pieces(tone('cw-weir', WIDE), gap=2, smallest=30) for tone in (stone, masonry))

    return walked(pale[0], brown[0], PAVING), brown[1]


def planes(picture):
    """Few firm tones in whole planes, the joints in the road's own brown ink."""
    pixels = np.asarray(picture).copy()
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, np.maximum(pixels[..., :3], INK), 0)

    return calmed(settled(Image.fromarray(pixels), 0.035))


def tunnel(size):
    wall = settled(tinted(masonry('cw-wall-b', 256, colours=28, keyed=False), DARK))
    left, top = COURSES

    return wall.crop((left, top, left + size[0], top + size[1]))


def weir():
    wall = painted()[0]
    left, top, right, foot = MOUTHS
    out = Image.new('RGBA', wall.size)
    out.paste(tunnel((right - left, foot - top)), (left, top))
    lake = pieces(tinted(cut('rework/i-lake', 384), **HIGH_WATER), gap=2, smallest=60)[1]
    middle = (right - left) // 2
    for at, (column, row) in zip((left, left + middle), GLIMMERS):
        out.paste(lake.crop((column, row, column + middle, row + foot - top - BRIM)), (at, top + BRIM))

    out.alpha_composite(planes(drowned(wall, TOP, LAKE, SLIMY)))

    return out


def buttress():
    pier = painted()[1]
    heap = tinted(pieces(masonry('c-banks', HEAP_WIDE), gap=2, smallest=60)[HEAP], **LESS_RED)
    left = heap.width - TUCKED
    heap_top = pier.height - heap.height
    out = Image.new('RGBA', (left + pier.width, pier.height))
    out.paste(drowned(heap, PIER_TOP + heap_top, LAKE, SUNK), (0, heap_top))
    out.alpha_composite(drowned(pier, PIER_TOP, LAKE, SLIMY), (left, 0))

    return planes(out)


def pools_pier():
    corner = way_corner()

    return corner.crop((0, CORNER_FOOT - CORNER_TOP, corner.width, corner.height))


if __name__ == '__main__':
    for name, picture in {'cw-weir': weir(), 'cw-weir-pier': buttress(), 'cw-pools-pier': pools_pier()}.items():
        print(save(picture, f'dress/{name}.png').name, picture.size, len(picture.getcolors(1 << 20)))
