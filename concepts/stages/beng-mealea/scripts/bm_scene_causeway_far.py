"""The far plane of the Naga Causeway (`moat-shore`, 640 wide, drift 0.2): far woods in the haze, the fallen
temple on its island with low bushes at its foot, east of it one tower that still stands with two giant trees
astride it, their crowns in the wind (`moat-shore-flow`), and past a grove the outer gate, whole, where he is going."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_causeway_copse import EAST, MIDDLE, WEST, bushes, grove
from bm_scene_causeway_forest import GRASS, LEAF, painted_grass
from bm_scene_causeway_giants import AT, giants
from bm_scene_causeway_halls import gallery
from bm_scene_causeway_ruin import Ruin, stair, terrace, tower
from bm_scene_causeway_fallen import broken, heap, mossed
from bm_scene_causeway_temple import GROUND, island, painted
from bm_scene_causeway_woods import crown, woods

WIDE, TALL = 640, 216
# the row of the screen the far shore's foot lies on as the zone starts
FOOT = 152
FRAMES = 4

HAZY = ramp('#a3cdc6', '#b0d6c8', '#c1dfcc')
BACK = ramp('#78aea9', '#89bbab', '#9dc8ae', '#b7d5b0')
BARK, BARK_LIT, BARK_DARK = (190, 210, 182), (221, 229, 202), (135, 173, 163)

# the last tower's middle, under the giants, and the outer gate's
ASTRIDE, GATE = 392, 512
# their roots poured over the tower: from, to, how thick at the trunk, how far they swing on the way, and where
# in that swing they start
ROOTS = (
    ((379, 90), (363, 142), 4, 2.4, 0.4), ((381, 92), (374, 142), 4, 1.8, 2.6), ((383, 90), (387, 142), 4, 2.6, 1.2),
    ((384, 96), (396, 124), 2, 2.2, 4.0), ((376, 118), (369, 133), 2, 1.2, 0.2), ((388, 121), (381, 142), 2, 1.5, 3.0),
    ((404, 98), (400, 142), 4, 2.2, 3.4), ((407, 98), (421, 142), 4, 2.6, 0.9), ((406, 100), (411, 142), 3, 2.0, 5.0),
    ((414, 122), (428, 142), 2, 1.4, 1.0),
)
# leaves that have taken hold high up on the walls: (x, row, how wide)
HOLDS = ((151, 72, 6), (143, 70, 4), (121, 106, 4), (163, 100, 5), (188, 111, 6), (206, 122, 4), (268, 104, 4), (270, 95, 4), (244, 116, 5),
         (84, 124, 5), (308, 122, 5), (386, 107, 3), (524, 97, 4), (503, 121, 4))


def line_of(seed, base, height, lattice):
    return base - noise((WIDE, 8), (lattice, 8), seed)[0] * height


def last_towers():
    """The tower under the giants, and the outer gate between the ends of its wall: he comes to it over the water."""
    ruin = Ruin(WIDE, TALL, 9)
    foot = terrace(ruin, ASTRIDE, GROUND, 30, 1)
    tower(ruin, ASTRIDE, foot, 16, 18, (10, 8), crown=False)
    gallery(ruin, GATE - 44, GATE - 12, GROUND, 11, 7)
    gallery(ruin, GATE + 13, GATE + 44, GROUND, 11, 7)
    broken(ruin, ((GATE + 28, 122), (GATE + 36, 131), (GATE + 46, 142)), (GATE + 20, 118, GATE + 48, 140), 21)
    heap(ruin, ((GATE + 32, 139), (GATE + 42, 135), (GATE + 54, 141)), GROUND + 1, 22, 0.4)
    foot = terrace(ruin, GATE, GROUND, 24, 1)
    stair(ruin, GATE, foot + 1, GROUND, 3)
    tower(ruin, GATE, foot, 13, 17, (10, 8, 7, 5))
    mossed(ruin, 0.5)

    return painted(ruin)


def strand(out, start, end, thick, swing, phase):
    """One root as it lies on the stones: it swells where it leaves the trunk, winds, and thins to its foot."""
    for y in range(start[1], end[1] + 1):
        share = (y - start[1]) / (end[1] - start[1])
        winds = np.sin(share * 5.2 + phase) - np.sin(phase) * (1 - share)
        x = round(start[0] + (end[0] - start[0]) * share ** 1.25 + winds * swing * min(1, share * 3))
        wide = max(1, round(thick * (1 - 0.6 * share)))
        out[y, x:x + wide] = (*BARK, 255)
        out[y, x] = (*BARK_LIT, 255)
        out[y, x + wide] = (*BARK_DARK, 255)


def crowns(frame):
    """The giants with the wind in them: their tops go a pixel or two, their trunks stay."""
    def pushed(y, late):
        return round(np.sin(2 * np.pi * (frame / FRAMES - y / 46) - late) * 1.5 * max(0, 1 - y / 74))

    return giants(pushed)


def holds(out):
    """Small bushes rooted in the walls: two or three clumps each, the later ones hanging lower."""
    ragged = noise((WIDE, TALL), (3, 2), 41) * 1.3
    for i, (x, row, radius) in enumerate(HOLDS):
        turned = np.full((TALL, WIDE), np.nan)
        for along, down, share in ((0.9, 0.5, 0.7), (-0.8, 0.3, 0.6), (0, 0, 0.8), (0.3 * (-1) ** i, 1.2, 0.45)):
            clump = crown((WIDE, TALL), x + along * radius, row + down * radius, max(1.6, radius * share), ragged)
            turned = np.where(np.isnan(clump), turned, clump)

        on = ~np.isnan(turned)
        out[on, :3] = LEAF[np.clip(((turned[on] + 0.85) / 1.7 * 6).astype(int), 0, 5)]
        out[on, 3] = 255


def low_places():
    """Bushes along the water in loose groups, none before a stair."""
    random, places, x = np.random.default_rng(12), [], 60
    while x < 560:
        if min(abs(x - 146) - 12, abs(x - GATE) - 14) > 0:
            places.append((x, int(random.integers(0, 3)), int(random.integers(3, 8))))

        x += int(random.choice((6, 8, 9, 22, 34)))

    return places


def low_growth(out):
    """The island's green slope, bushes at its foot, open before the great stair, and one line of lit grass by
    the water."""
    slope = np.asarray(out).copy()
    grain = noise((WIDE, TALL), (14, 2), 51) + noise((WIDE, TALL), (5, 1.5), 52) * 0.6
    for y in range(GROUND, FOOT + 1):
        steps = np.clip(np.round(4.2 - (y - GROUND) * 0.16 + grain[y] * 1.5), 1, 5).astype(int)
        on = (np.arange(WIDE) > 24) & (np.arange(WIDE) < 560) & ((y > GROUND) | (grain[y] > 0.5))
        slope[y, on, :3], slope[y, on, 3] = LEAF[steps[on]], 255

    out.paste(Image.fromarray(slope))
    out.alpha_composite(Image.fromarray(bushes((WIDE, TALL), FOOT - 4, low_places(), 31)))
    grass = painted_grass().crop((0, GRASS - 4, 504, GRASS + 1))
    for left in (0, 330):
        out.alpha_composite(grass.crop((0, 0, min(504, WIDE - left), 5)), (left, FOOT - 4))


def shore(alone=True):
    """The whole far shore; `alone`, as the water holds it, with its giants on it."""
    size = (WIDE, TALL)
    out = woods(size, 11, line_of(11, 100, 9, 110), (7, 12), HAZY, FOOT)
    out.alpha_composite(woods(size, 21, line_of(21, 116, 8, 70), (5, 9), BACK, FOOT))
    out.alpha_composite(island())
    out.alpha_composite(last_towers())
    if alone:
        out.alpha_composite(giants(), (AT[0] - 2, AT[1]))

    pixels = np.asarray(out).copy()
    for root in ROOTS:
        strand(pixels, *root)

    holds(pixels)
    out = Image.fromarray(pixels)
    for i, planted in enumerate((WEST, MIDDLE, EAST)):
        out.alpha_composite(grove(size, FOOT - 3, planted, 60 + i * 20))

    low_growth(out)

    return out


def giants_flow():
    """The giants in the wind, their frames side by side, laid at (AT[0] - 2, AT[1])."""
    frames = [np.asarray(crowns(frame)) for frame in range(FRAMES)]

    return Image.fromarray(np.hstack(frames))
