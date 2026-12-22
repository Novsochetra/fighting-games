"""The Dry Forest's high decks, each held by what stands there and no two alike, where three planks on ropes said the
same thing three times over:

    decks/sp-fo-landing-48.png   planks run out from the creek's bank on two knee braces, one rope up from their
                                 free end (walk row 82; 64 wide, its last 8 columns over the bank)
    decks/sp-fo-perch-64.png     the resin tappers' floor pegged round their tree, two struts under it and a bamboo rail
                                 end, a cord bound round the trunk (walk row 20)
    decks/sp-fo-lookout-48.png   the raiders' lookout, bound to the last great trunk at its right end (walk row 62)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_shelves.py
"""
from sp_zone_forest_decks import PLANK, POLE, ROPE, brace, lashing, planks, rope
from sp_zone_forest_ink import GRASS, ROOT, TEAL, canvas, chances, outlined, put, saved

ROUND = ((1, 0), (0, 1))


def strut(array, start, end):
    """a pole as thick as a wrist, lit on its upper side"""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for t, tone in enumerate((POLE[0], POLE[1], POLE[3], POLE[4])):
            put(array, x, y + t, tone if i % 11 else POLE[3])


def bound(array, left, right, y, turns, chance):
    """cord wound round a trunk, sagging in front of it, its ends hanging"""
    for turn in range(turns):
        for x in range(left, right):
            share = (x - left) / (right - left - 1)
            row = y + turn * 2 + round(1.6 * (1 - (2 * share - 1) ** 2))
            put(array, x, row, ROPE[0] if share < 0.45 else ROPE[1] if share < 0.8 else ROPE[2])
            put(array, x, row + 1, ROPE[2] if share < 0.7 else ROOT[4])

    for i in range(chance.randint(6, 9)):
        put(array, left + 3 + (i // 3) % 2, y + turns * 2 + 2 + i, ROPE[i % 2])


def tail(array, x, y, long):
    for i in range(long):
        put(array, x + (i // 4) % 2, y + i, ROPE[1 + i % 2])


def moss(array, left, right, y, chance):
    """dry grass and leaves blown onto boards nobody has swept"""
    for x in range(left, right):
        if chance.random() < 0.4:
            put(array, x, y, chance.choice(GRASS[:4]))

        if chance.random() < 0.16:
            put(array, x, y + 5, GRASS[3])
            put(array, x, y + 6, GRASS[4])


def landing(walk=82):
    chance = chances(71)
    array = canvas(64, walk + 34)
    rope(array, 12, 0, walk + 6)
    for x0, x1 in ((22, 57), (40, 60)):
        strut(array, (x0, walk + 5), (x1, walk + 5 + round((x1 - x0) * 0.66)))

    planks(array, 6, 62, walk, chance)
    for x in range(6, 62):
        put(array, x, walk + 5, PLANK[3])

    # two of its boards run on past the others
    for x in range(2, 6):
        for dy, tone in ((0, PLANK[0]), (1, PLANK[1]), (2, PLANK[3])):
            put(array, x, walk + dy, tone)

    lashing(array, 12, walk - 2)
    lashing(array, 12, walk + 3)
    lashing(array, 22, walk + 4)
    lashing(array, 41, walk + 4)
    tail(array, 10, walk + 6, 13)
    moss(array, 44, 62, walk, chance)

    return outlined(array, TEAL[4], sides=ROUND)


def perch(walk=20):
    chance = chances(83)
    width, middle = 68, 34
    array = canvas(width, walk + 34)
    bound(array, middle - 14, middle + 14, walk - 9, 2, chance)
    for x0, x1 in ((7, middle - 9), (width - 8, middle + 9)):
        strut(array, (x0, walk + 6), (x1, walk + 6 + round(abs(x1 - x0) * 0.8)))

    bound(array, middle - 13, middle + 14, walk + 18, 2, chance)
    beam_ends = (3, width - 7)
    planks(array, 1, width - 1, walk, chance)
    for x in range(1, width - 1):
        put(array, x, walk + 5, POLE[2] if x % 9 else PLANK[3])
        put(array, x, walk + 6, POLE[4])

    for x in beam_ends:
        lashing(array, x + 2, walk + 4)

    # a rail at one end alone: a post and the pole tied over it, its other end pegged to the trunk
    for y in range(walk - 15, walk):
        for dx, tone in enumerate((POLE[0], POLE[2], POLE[4])):
            put(array, width - 7 + dx, y, tone)

    brace(array, (width - 5, walk - 13), (middle + 11, walk - 10), thick=2)
    lashing(array, width - 7, walk - 14)
    tail(array, 5, walk + 7, 9)

    return outlined(array, TEAL[4], sides=ROUND)


def lookout(walk=62):
    chance = chances(97)
    width = 74
    array = canvas(width, walk + 34)
    # the trunk it is bound to stands 16 to 32 past the deck's middle
    left, right = 51, 68
    rope(array, 15, 0, walk + 6)
    bound(array, left, right, walk - 8, 3, chance)
    strut(array, (24, walk + 6), (left + 3, walk + 27))
    bound(array, left, right, walk + 22, 2, chance)
    planks(array, 11, 66, walk, chance)
    for x in range(11, 66):
        put(array, x, walk + 5, PLANK[3])

    for x in range(66, 70):
        for dy, tone in ((1, PLANK[1]), (2, PLANK[2]), (3, PLANK[3])):
            put(array, x, walk + dy, tone)

    lashing(array, 15, walk - 2)
    lashing(array, 15, walk + 3)
    lashing(array, 24, walk + 5)
    tail(array, 13, walk + 6, 7)

    return outlined(array, TEAL[4], sides=ROUND)


if __name__ == '__main__':
    saved(landing(), 'decks/sp-fo-landing-48.png')
    saved(perch(), 'decks/sp-fo-perch-64.png')
    saved(lookout(), 'decks/sp-fo-lookout-48.png')
