"""Brings what is cut from the sheets of the two ends (`wall-things-left`, `gate-ruin`, `gate-things`, `gate-roof`) to the look of
the wall between them. ChatGPT has laid a fine speckle over every face there, thousands of colours of it: here a stone has the
six tones of its kind in calm patches, its joints are the wall's own, and wood, leather, rope and roots have a few tones too."""
import numpy as np

from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_stones import moved, parts, spread
from pk_wall_painted_tones import BREAKS, JOINTS, MOSS, RAMPS, calmed, ramped

# dark to light: the raiders' wood, their rope, and the evening sun on an edge of stone, all of them tones of the middle
WOOD = ((51, 34, 27), (82, 56, 42), (105, 71, 52), (137, 93, 64), (173, 120, 81), (213, 150, 98))
ROPE = ((90, 62, 44), (128, 92, 60), (164, 124, 82), (216, 166, 104))
SUN = ((180, 104, 62), (224, 146, 88), (232, 192, 134))
# a stone is at least so many pixels. Its joints are looked for darker and darker stones apart: from this light on, step by
# step, but never lighter than so much of its own
LEAST, DARK, STEP, OWN = 26, 26, 3, 0.8
# what is darker than so much of its stone is joint and no stone
JOINT = 0.6
# a pixel so far inside a stone takes the middle light of the pixels round it, one nearer to its edge keeps its own
INSIDE, ROUND = 2, 2
# a red stone darker than so much of the red ones round it is of the wine kind, or the wall would be all of one red
WINE = 0.85
# a stone in the shade of a lintel stays dark, one in the sun light: its tones are counted from no less and no more than so much
# of the light its kind has there
SHADED, SUNNY = 0.75, 1.3
# the sun's edge: so much lighter than its stone, and so much more red than blue
SUNLIT, GLOW = 1.5, 88
# a lit edge is as yellow as a leaf, but it has far more blue
LEAF_GREEN, LEAF_BLUE = 0.66, 0.3


def neighbours(art, reach):
    steps = range(-reach, reach + 1)

    return np.stack([moved(art, (y, x)) for y in steps for x in steps])


def whole_ones(mask):
    """Everything in a mask that is as large as a stone. Two that touch in a single pixel are two."""
    thick = mask & (moved(mask, (0, 1)) | moved(mask, (0, -1))) & (moved(mask, (1, 0)) | moved(mask, (-1, 0)))
    found = parts(thick)
    names, counts = np.unique(found[found > 0], return_counts=True)

    return [found == name for name in names[counts >= LEAST]]


def taken_apart(mask, light):
    """The stones of a mask: what falls into two at a darker line is two."""
    for limit in range(DARK, int(OWN * np.median(light[mask])), STEP):
        pieces = whole_ones(mask & (light > limit))
        if len(pieces) > 1:
            return [stone for piece in pieces for stone in taken_apart(piece, light)]

    return [mask]


def numbered(art, light):
    """A number for every pixel's stone, 0 in the joints, and the middle light of each."""
    numbers = np.zeros(light.shape, int)
    for number, stone in enumerate((one for whole in whole_ones(solid(art)) for one in taken_apart(whole, light)), 1):
        numbers[stone] = number
    middle = np.array([1.0, *[np.median(light[numbers == number]) for number in range(1, numbers.max() + 1)]])
    near = spread(numbers, 12) * solid(art)

    return np.where(light > JOINT * middle[near], near, 0), middle


def kinds_of(art, numbers, middle):
    """The kind of each stone, and the light its tones are counted from."""
    colours = [np.median(art[numbers == number, :3], 0) for number in range(1, len(middle))]
    sand = np.array([green > 0.5 * red for red, green, _blue in colours])
    found = {}
    for number, (red, _green, blue) in enumerate(colours, 1):
        pale = sand[number - 1]
        usual = np.median(middle[1:][sand == pale])
        dark = 'wine' if middle[number] < WINE * usual else 'red'
        rust = blue < 0.23 * red and middle[number] > usual
        found[number] = ('sand' if pale else 'rust' if rust else dark,
                         np.clip(middle[number], SHADED * usual, SUNNY * usual))

    return found


def smooth(light, on):
    """The speckle goes, a stone's edges stay."""
    inside = neighbours(on, INSIDE).all(0)

    return np.where(inside, np.median(neighbours(light, ROUND), 0), light)


def is_leaf(art):
    red, green, blue = (art[..., channel] for channel in range(3))

    return solid(art) & (green > LEAF_GREEN * red) & (blue < LEAF_BLUE * green)


def calm(piece, ramps=RAMPS):
    """A thing of several stones: each in the six tones of its kind, the joints between them dark, the sun on its edges."""
    art = np.pad(piece, ((3, 3), (3, 3), (0, 0)))
    light, out = art[..., :3] @ LUMA, art.copy()
    moss = is_leaf(art)
    numbers, middle = numbered(art, light)
    dark = solid(art) & (numbers == 0)
    out[dark, :3] = np.array(JOINTS, float)[(light[dark] > DARK).astype(int)]

    for number, (kind, usual) in kinds_of(art, numbers, middle).items():
        own = numbers == number
        tone = calmed(np.searchsorted(BREAKS, smooth(light, own) / usual), own, rounds=3, least=3)
        out[own, :3] = np.array(ramps[kind], float)[tone[own]]
        sun = own & (light > SUNLIT * usual) & (art[..., 0] - art[..., 2] > GLOW)
        out[sun, :3] = ramped(light, SUN, 100, 215)[sun]
    out[moss, :3] = ramped(light, MOSS, 40, 110)[moss]

    return out[3:-3, 3:-3]
