"""What bears a hero over the torn stair and the old drain: living roots, and the broken pavilion."""
from pb_zone_stair_tools import ROOT, keep, mossed, np, olive, ordered, painting, picture_of, pixels_of, ramped, trim

SPAN = (22, 170)
WALK = 50


def roots():
    """The painted span between its two trunks, its ends drawn out thin over the stones they grip."""
    pixels = pixels_of(ramped(painting('root-bridge-r2').crop((SPAN[0], 34, SPAN[1], 104)), ROOT, gamma=0.86))
    width = pixels.shape[1]
    for x in range(width):
        inward = min(x, width - 1 - x)
        top = WALK - 34 - max(0, 8 - abs(inward - 7) // 2)
        pixels[:max(top, 0), x] = 0
        if inward < 20:
            pixels[top + 5 + inward * 2 + (x * 7) % 3:, x] = 0

    return mossed(trim(picture_of(pixels)), 21, 0.3, 3)


# the picture's columns where the last flight's steps stand before the right pillar, and its foot there
STEPS = ((104, 56), (120, 48))


def pavilion():
    """The pavilion's lintel on its last two pillars, cut from the gallery's own stones."""
    source = pixels_of(ordered('laterite-gate'))
    rows = [*range(62, 120), *range(191, 197)]
    stones = np.concatenate([source[:, 104:146], source[:, 228:272], source[:, 284:326]], axis=1)[rows]
    stones[29:, 42:86] = 0
    for column, foot in STEPS:
        stones[foot:, column:] = 0

    return olive(picture_of(stones))


if __name__ == '__main__':
    keep('stRoots128', roots(), 20, folder='decks')
    keep('stPavilion112', pavilion(), 24, folder='decks')
