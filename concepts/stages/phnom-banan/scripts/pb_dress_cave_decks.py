"""The picture decks of the three zones. Each is its picture and the row of it that is walked.

The boardwalk is the painted one in warm umber; the raft, the stubs and the hung deck are built
from parts; the rock decks are the painted flowstone ledge.
"""
from pb_dress_cave_draw import BAMBOO, contact, dot, lashing, pole, rope
from pb_dress_cave_deep import umbered
from pb_dress_cave_tools import canvas, cut, finished, hsv_rgb, mapped, mirrored, outlined, paste, toned
from pb_fit import fitted

HUNG_ROWS = 64


def walk_colours(rgb, hue_share, sat, value):
    if 195 <= hue_share * 360 < 250 and value > 0.5:
        return hsv_rgb(34, 0.38, value * 0.92)

    return umbered(rgb, hue_share, sat, value)


def boards():
    """The painted boardwalk from its planks' top edge down."""
    walk = cut('tile-deep-walk-b', 0, 190)

    return mapped(walk.crop((0, 3, walk.width, walk.height)), walk_colours)


def low_boards():
    """The second painting of the boardwalk has bare posts, which stand shortening."""
    walk = cut('tile-deep-walk', 0, 190)
    deck = next(y for y in range(walk.height) if sum(walk.getpixel((x, y))[3] > 0 for x in range(40)) > 34)

    return mapped(walk.crop((22, deck, 86, walk.height)), walk_colours)


def walk128():
    """Longer posts on the left, where the river's bed is a step lower."""
    out = fitted(boards().crop((12, 0, 140, 44)), 128, 48)
    out.paste((0, 0, 0, 0), (64, 40, 128, 48))

    return contact(out)


def hung():
    out = canvas(112, HUNG_ROWS + 11)
    for x in (5, 54, 105):
        rope(out, (x, 0), (x, HUNG_ROWS))
        rope(out, (x + 1, 0), (x + 1, HUNG_ROWS))
    paste(out, boards().crop((20, 0, 132, 11)), 0, HUNG_ROWS)

    return out


def raft():
    out = canvas(64, 16)
    for x in (4, 22, 40, 50):
        for row in range(8, 16):
            inset = 2 if row in (8, 15) else 1 if row in (9, 14) else 0
            for across in range(x + inset, x + 10 - inset):
                dot(out, across, row, BAMBOO[1 if row > 11 or across > x + 6 else 2])
    pole(out, (0, 0), (63, 0), BAMBOO, 5, 13)
    pole(out, (2, 5), (61, 5), BAMBOO, 4, 17)
    for x in (7, 29, 52):
        lashing(out, x, 2, 6)

    return toned(outlined(out).crop((1, 1, 65, 17)), (0.9, 0.86, 0.92))


def stub(flip):
    """A broken cornice still held by its pilaster: the ledge only she can reach."""
    cornice = cut('summit-props-r2', 0, 140)
    pilaster = cut('summit-props', 1, 130)
    out = canvas(32, 48)
    paste(out, pilaster.crop((0, 0, pilaster.width, 34)), 6, 14)
    ledge = cornice.crop((0, 0, 32, 17))
    paste(out, mirrored(ledge) if flip else ledge, 0, 0)

    return finished(contact(out))


def rock(wide, tall, width):
    """The painted flowstone ledge, rounded at both ends."""
    ledge = cut('tile-shrine-arch', 0, width)
    out = fitted(ledge, wide, tall)
    end = mirrored(out.crop((wide - 14, 0, wide, tall)))
    out.paste((0, 0, 0, 0), (0, 0, 14, tall))
    paste(out, end, 0, 0)

    return out.crop((0, 0, wide, out.getchannel('A').getbbox()[3]))


def stump(index):
    return mapped(cut('deep-floats', index, 190), umbered)


def deck_pictures():
    """name: (picture, walk row)."""
    return {
        'pbWalk128': (walk128(), 0),
        'pbWalk96': (contact(fitted(boards().crop((44, 0, 140, 44)), 96, 48)), 0),
        'pbHung112': (hung(), HUNG_ROWS),
        # the day zones' builder owns `pbRaft64`; this is the Deep's own, darker raft
        'pbDeepRaft64': (raft(), 0),
        'pbBoard64': (contact(fitted(low_boards(), 64, 24)), 0),
        'pbStubA32': (stub(False), 0),
        'pbStubB32': (stub(True), 0),
        'pbRockBridge128': (rock(128, 40, 226), 2),
        'pbArch112': (rock(112, 36, 198), 2),
        'pbBalcony64': (rock(64, 24, 115), 2),
        'pbStump24': (stump(1), 1),
        'pbStump40': (stump(2), 1),
        'pbStump84': (stump(3), 1),
    }
