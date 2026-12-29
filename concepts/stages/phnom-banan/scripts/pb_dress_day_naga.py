"""The two nagas that climb the hill: their hoods, their backs level and rising with the stair's
steps of 8 px a block, and the lions at the foot.

A rising length is laid with its left edge on the first step (`anchor: 'left'`): each block's baluster
stands on its own step, the body runs one pixel up for two along, and the ground hides what is under
the treads. Every length is a whole number of 16 px blocks, so lengths join without a seam.
"""
from pb_dress_day_tools import bit, canvas, keep, lay, rows, small, stand

BODY = 15
HEIGHT = 40


def unit():
    """One baluster and its stretch of back, 16 wide as a block is."""
    rail = bit('naga-rail', 0)
    one = canvas(16, HEIGHT)
    lay(one, rail.crop((60, 0, 68, HEIGHT)), 0, 0)
    lay(one, rail.crop((67, 0, 75, HEIGHT)), 8, 0)

    return one


def level(blocks):
    out = canvas(16 * blocks, HEIGHT)
    for block in range(blocks):
        lay(out, unit(), 16 * block, 0)

    return out


def footing(height):
    """The laterite under a raised step, seen only where no ground covers it."""
    course = unit().crop((0, 34, 16, HEIGHT))
    out = canvas(16, height)
    for top in range(0, height, 6):
        lay(out, course, 0, top)

    return out


def rising(blocks):
    climb = 8 * (blocks - 1)
    out = canvas(16 * blocks, HEIGHT + climb + 8)
    base = out.height
    one = unit()
    # the neck of the baluster drawn out, so that it always reaches the back above it
    stem = rows(one, (BODY, 17), (16, 17), (16, 17), (16, 17), (16, 17), (16, 17), (17, HEIGHT))
    for block in range(blocks):
        foot = base - 8 * block
        lay(out, stem, 16 * block, foot - stem.height)
        lay(out, footing(8 * block), 16 * block, foot)
    body = one.crop((0, 0, 16, BODY))
    for x in range(out.width):
        lift = x // 2 - 2
        lay(out, body.crop((x % 16, 0, x % 16 + 1, BODY)), x, base - HEIGHT - lift)

    return out


def hoods():
    keep('naga-hood', bit('naga-heads-b', 1), 'stair', behind=True, sink=1)
    keep('naga-hood-great', small(bit('naga-heads-b', 0), factor=0.8), 'stair', behind=True, sink=1)


def foot_of_the_stair():
    """The hood and the first rising length in one, so that neck and back are one serpent."""
    hood = bit('naga-heads-b', 1)
    climb = rising(4)
    out = canvas(hood.width + climb.width - 6, max(hood.height, climb.height))
    stand(out, climb, hood.width - 6)
    stand(out, hood, 0)
    scaled_end(out, climb, hood.width - 14, out.height - 1 - HEIGHT)
    keep('naga-foot-rise-64', out, 'stair', behind=True, anchor='left', sink=1)


def scaled_end(out, climb, left, top):
    """The scaled back laid over the stone tail's end with a rounded edge, so that they are one."""
    body = unit().crop((0, 0, 16, BODY))
    for row in range(BODY):
        start = round(((row - BODY // 2) / (BODY // 2)) ** 2 * 7)
        for x in range(left + start, left + 16):
            colour = body.getpixel((x % 16, row))
            if colour[3]:
                out.putpixel((x, top + row - (x - left) // 8), (10, 14, 30, 255)
                             if x == left + start else colour)


def rails():
    for blocks in (2, 4, 8):
        keep(f'naga-rail-{16 * blocks}', level(blocks), 'stair', behind=True, anchor='left', sink=1)
    for blocks in (4, 5, 8):
        keep(f'naga-rise-{16 * blocks}', rising(blocks), 'stair', behind=True, anchor='left', sink=1)


def lions():
    for name, index in (('lion', 0), ('lion-garland', 1)):
        keep(name, small(bit('stair-guardians', index), factor=0.5), 'stair', behind=True, sink=1)


def build():
    hoods()
    foot_of_the_stair()
    rails()
    lions()
