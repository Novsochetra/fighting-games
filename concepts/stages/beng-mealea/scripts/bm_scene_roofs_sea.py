"""The far planes of the Gallery Roofs: the great heap in its ring of giant trees, and the sea of
treetops that comes from the blue haze up to the roofs, each on the beats of one wind."""
import numpy as np
from PIL import Image

from bm_art import pieces, shrunk, snapped
from bm_scene_roofs_grown import grown
from bm_scene_roofs_heap import heap_and_trees
from bm_scene_roofs_inside import inside
from bm_scene_roofs_porch import porch
from bm_scene_roofs_tones import MID_STONE, flipped, toned
from bm_scene_roofs_trees import BEATS, crown, gust, lay, leaning, sea, stand, whole
from bm_scene_roofs_yonder import gallery

TALL = 216


def canvas(width):
    return Image.new('RGBA', (width, TALL))


# the evening's own colour, and how much of it lies between us and the forest
HAZE, NEAR_HAZE = (243, 207, 134), 0.2


def heap(beat=0, width=532, middle=376):
    out = canvas(width)
    sea(out, 11, 100, (40, 62), 'HAZE_LEAF', (0.45, 0.7), beat, 6)
    wind = lambda x: gust(middle + x, beat, 1.2)
    twins = grown('twin', 78, 'HEAP_LEAF', 'MID_WOOD', 7, lambda x, row: round(wind(x - 150)))
    stand(out, twins, middle - 128, 124)
    stones, trees = heap_and_trees(lambda x: wind(x - 98))
    left, top = middle - 98, 128 - stones.height
    for before in (False, True):
        for tree, x, foot, in_front in trees:
            if in_front == before:
                stand(out, tree, left + x, top + foot)

        if not before:
            lay(out, stones, left, top)

    sea(out, 5, 114, (36, 58), 'FAR_LEAF', (0.4, 0.62), beat, 4)
    sea(out, 6, 126, (44, 66), 'FAR_LEAF', (0.4, 0.6), beat, 4)

    return filled(out, 150, (100, 146, 143))


def filled(picture, row, colour):
    """No sky under the last row of crowns: they stand in their own shade."""
    pixels = np.asarray(picture).copy()
    under = (pixels[..., 3] == 0) & (np.arange(TALL)[:, None] >= row)
    pixels[under] = (*colour, 255)

    return Image.fromarray(pixels)


def giants(out, places, leaf, wood, beat, parts=('limbs', 'leaves')):
    """Each its own kind of tree, none twice within a screen's width: [which, height, column, foot,
    turned over]."""
    for number, (name, height, x, foot, turned) in enumerate(places):
        wind = lambda middle, row, x=x: round(gust(x + middle, beat) * (1.25 - row / 80))
        tree = grown(name, height, leaf, wood, number + 2, wind, parts)
        stand(out, flipped(tree) if turned else tree, x, foot)


def ruin(piece, height, rows, tones):
    """A thing of the temple out among the trees, cut above its painted foot: the crowns hide the cut."""
    picture = toned(pieces(snapped('roofs-mid'))[piece][1].crop(rows), tones, gamma=1.15)

    return shrunk(picture, height=height) if height < picture.height else picture


# between 700 and 760 the trees stand low: there he sees the evening through the porch; and so before the sun, as he
# comes up to the roofs
FOREST = (
    ('twin', 92, 66, 154, False), ('low', 82, 168, 156, False), ('tall', 98, 268, 152, True), ('low', 46, 356, 150, False),
    ('lean', 90, 460, 154, False), ('twin', 86, 640, 152, True), ('low', 92, 806, 156, False), ('tall', 96, 905, 154, False),
)


def middle(beat=0, width=1000):
    """The forest between the heap and the temple: giants over their crowns, a gallery and a stump of the
    outer temple still standing in it. The first 210 columns lie before the zone's own, for the road there."""
    out = canvas(width)
    giants(out, FOREST, 'MID_LEAF', 'MID_WOOD', beat)
    stand(out, gallery(), 560, 138)
    giants(out, (('lean', 40, 572, 104, True),), 'MID_LEAF', 'MID_WOOD', beat)
    stand(out, ruin(1, 58, (0, 4, 106, 62), MID_STONE), 960, 152)
    sea(out, 21, 122, (50, 78), 'MID_LEAF', (0.42, 0.7), beat, 6)
    sea(out, 22, 138, (56, 84), 'MID_LEAF', (0.42, 0.66), beat, 5)

    return hazed(filled(out, 168, (59, 110, 117)))


def hazed(picture):
    pixels = np.asarray(picture).astype(float)
    pixels[..., :3] += (np.array(HAZE) - pixels[..., :3]) * NEAR_HAZE

    return Image.fromarray(pixels.round().astype(np.uint8))


def settled(picture, times=2):
    """No leaf by itself: a pixel with nothing of its colour beside it goes with the ones it lies among."""
    pixels = np.asarray(picture).copy()
    for _ in range(times):
        code = pixels.astype(np.uint32) @ np.array([1, 1 << 8, 1 << 16, 1 << 24], np.uint32)
        around = [np.roll(code, step, axis) for axis in (0, 1) for step in (-1, 1)]
        alone = np.sum([other == code for other in around], 0) == 0
        for shift, (step, axis) in ((2, (-1, 1)), (3, (1, 1))):
            pair = alone & (around[shift] == np.roll(np.roll(code, step, axis), 1, 0))
            pixels[pair] = np.roll(pixels, step, axis)[pair]
            alone &= ~pair

        pixels[alone] = np.roll(pixels, 1, 1)[alone]

    return Image.fromarray(pixels)


# the two giants beside the roofs whose crowns move by themselves: [column, foot]
NEAR_FIG, NEAR_LEAN = (280, 196), (584, 204)


# the columns of the crowns beside the roofs that are seen through the camp's gallery: only those move
SEEN = (520, 1020)


def beside(beat=0, width=1300):
    """The crowns that reach up to the roofs, their shade and their trunks under them. The first 280
    columns lie before the zone's own."""
    out = canvas(width)
    moved = lambda x: 1.6 * float(np.clip(min(x - SEEN[0] - 60, SEEN[1] - 60 - x) / 60, 0, 1))
    stand(out, below_crown(whole('fig', 122, 'NEAR_LEAF', 'NEAR_WOOD', True)), *NEAR_FIG)
    # its crown lies here as well: what moves over it is cut off where the zone before begins
    lay(out, leaning(crown('fig_crown', 108, 'NEAR_LEAF', True), 0), NEAR_FIG[0] - 56, 75)
    stand(out, grown('lean', 126, 'NEAR_LEAF', 'NEAR_WOOD', 2, parts=('limbs',)), *NEAR_LEAN)
    stand(out, whole('pale', 118, 'NEAR_LEAF', 'NEAR_WOOD', True), 90, 198)
    sea(out, 31, 138, (72, 110), 'NEAR_LEAF', (0.5, 0.85), beat, 9, moved)
    out.alpha_composite(inside(width, beat, moved))
    # its foot is under the road's edge: it stands behind the roof, not on it
    lay(out, porch(), 947 - 78, 52)

    return filled(out, 200, (32, 74, 86))


def below_crown(picture):
    """A tree whose crown is laid over it by itself: its boughs and its trunk."""
    pixels = np.asarray(picture).copy()
    pixels[: picture.height * 2 // 5] = 0

    return Image.fromarray(pixels)


def in_wind(make, first=0, last=None):
    """The columns `first` to `last` of a layer on the beats of the wind: what is still, with a gap in the
    rows where anything moves, and those rows on every beat side by side, as the game plays them over it
    (`flow`), with the row they start on."""
    beats = [np.asarray(settled(make(beat))) for beat in range(BEATS)]
    beats = [picture[:, first:last] for picture in beats]
    moved = np.any([picture != beats[0] for picture in beats], axis=(0, 2, 3))
    top, bottom = np.flatnonzero(moved)[[0, -1]] + (0, 1)
    still = beats[0].copy()
    still[top:bottom] = 0

    return Image.fromarray(still), Image.fromarray(np.concatenate([picture[top:bottom] for picture in beats], axis=1)), int(top)


def crowns():
    """The crowns beside the roofs: whole, with a gap where those move that are seen through the camp."""
    whole_layer = np.asarray(settled(beside())).copy()
    still, flow, top = in_wind(beside, *SEEN)
    whole_layer[:, SEEN[0]:SEEN[1]] = np.asarray(still)

    return Image.fromarray(whole_layer), flow, top
