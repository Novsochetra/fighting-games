"""The raiders' block hoist once it has come up into the blue hour, its lamp out: new timber gone to slate with
the last of the sky along its upper edges, so it frames the court and does not outshine it. And what its rope
hangs from there: a block under a bough of the giant tree on the rim, where a frame would hide the bowl behind.
Made again whenever `ride/hoist` is (bm_sets.py): `bm_scene_sanctuary.py ride/hoist-dusk`, and then its steps
into the evening (bm_scene_sanctuary_evening.py)."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, onto, palette_of
from bm_inks import IRON, OUTLINE, ROPE, in_light
from bm_kit_matter import ramp
from bm_light import shifted
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_sling import LEANS, hung

# honey-gold with the day gone out of it: the hour's own blue in its shade, straw only where the moon finds it
SLATED = ramp('#0f2a33', '#103b46', '#17535b', '#2f6a62', '#5b8568', '#92a578', '#c9cf9e')
# the moon along whatever looks up or to the right
MOON_EDGE = np.array([178, 216, 198.])
LINE = np.array(OUTLINE['heap'], float)


def lying(name):
    return Image.open(home_of(BACKDROPS / f'{name}.png')).convert('RGBA')


def turned_to_moon(light, solid):
    """In every row the paint between two dark lines is turned end for end: the lamp it was painted by stood at the left,
    the moon stands at the right."""
    names = np.tile(np.arange(light.shape[1]), (light.shape[0], 1))
    for row, held in enumerate(solid & (light > 46)):
        edges = np.flatnonzero(np.diff(np.concatenate([[0], held.astype(int), [0]])))
        for first, last in zip(edges[::2], edges[1::2]):
            if last - first < 14:
                names[row, first:last] = names[row, first:last][::-1].copy()

    return names


def dusked(image, share=1.0):
    """`share` of the way from the lamp's light into the hour's."""
    pixels = np.asarray(image).astype(float)
    solid = pixels[..., 3] > 0
    rgb = pixels[..., :3]
    turned = np.take_along_axis(rgb, turned_to_moon(rgb @ WEIGHTS, solid)[..., None], 1) if share == 1 else rgb
    light = turned @ WEIGHTS
    slated = SLATED[np.interp(light, (20, 70, 105, 135, 165, 205), (0, 0.8, 1.7, 2.7, 3.6, 5)).round().astype(int)]
    # iron and rope are hardly gold, and only go down with the light; dark wood is gold enough for its own
    grey = np.ptp(turned, axis=-1) < np.maximum(turned.max(-1) * 0.32, 12)
    # what of it is dark is the beam under the deck, which would stay brown
    cooled = np.where((light < 92)[..., None], (0.33, 0.8, 0.96), (0.48, 0.76, 0.84))
    slated = np.where(grey[..., None], turned * cooled, slated)

    body = light > 46
    up = solid & body & ~shifted(body, 1, 0)
    right = solid & body & ~shifted(body, 0, -1)
    edge = (up * 0.5 + right * 0.56).clip(0, 0.7)[..., None]
    slated += (MOON_EDGE - slated) * edge * (light > 70)[..., None]

    out = rgb + (np.where(body[..., None], slated, LINE) - rgb) * share
    done = Image.fromarray(np.dstack([out * solid[..., None], pixels[..., 3]]).round().astype(np.uint8))

    return onto(done, palette_of([done], 28))


# the picture's place on the screen and its size; in the screen's own columns and rows: the wheel's middle under
# the bough (bm_scene_sanctuary_trees.py), the iron cap the rope runs down into, and its turns round the trunk
SPOT, SIZE = (50, 42), (44, 75)
WHEEL, WHEEL_HALF, CAP_ROW = (61, 63), 6, 72
TURNS, TRUNK = (94, 98, 102), (70, 87)
# the strop: three turns of rope round the bough, side by side and leaning with it, drawn off the bough's back and under it. Where the
# first of them comes up over the bough, how far apart they lie, how many rows they show, and where their two ends go down from
STROP, APART, SHOWS, LEGS = (55, 44), 4, 10, ((58, 53), (67, 53))
# a rope that lies on the tree is as far off as that is, so its line is no darker than the tree's own shade
SOFT = np.array([32, 74, 84.])


def twisted(pixels, line, tones, wide=3, edge=LINE):
    """A rope of three strands along `line` (column, row), lines at its sides, lit from the left."""
    solid = lambda row, column: 0 <= row < SIZE[1] and 0 <= column < SIZE[0]
    for x, y in line:
        for at in (-1, wide):
            if solid(y, x + at) and pixels[y, x + at, 3] == 0:
                pixels[y, x + at] = (*edge, 255)

    for x, y in line:
        for at in range(wide):
            if solid(y, x + at):
                pixels[y, x + at] = (*tones[1 if (y + at) % 4 == 0 else 4 - at], 255)


def wheel(pixels, middle, wood, iron):
    """The block: a sheave of old timber seen from its side, the rope's groove dark round it, on an iron pin. The moon
    is on its right."""
    x, y = middle
    rows, columns = np.mgrid[:SIZE[1], :SIZE[0]]
    far = np.hypot(columns - x, rows - y)
    lit = (columns - x) * 0.6 - (rows - y) * 0.8
    pixels[far <= WHEEL_HALF + 0.7] = (*LINE, 255)
    body = far <= WHEEL_HALF - 0.4
    pixels[body, :3] = wood[np.clip(np.round(2.5 + lit / 2.4), 1, 5).astype(int)][body]
    pixels[(far > WHEEL_HALF - 2.6) & (far <= WHEEL_HALF - 1.6), :3] = wood[0]

    # the strap that comes down over it from the ring above, and holds its pin
    pixels[y - WHEEL_HALF - 2:y, x] = (*iron[4], 255)
    pixels[y - WHEEL_HALF - 2:y, [x - 1, x + 1]] = (*LINE, 255)
    pixels[y - 1:y + 2, x - 1:x + 2, :3] = iron[2]
    pixels[y - 1, x:x + 2, :3] = iron[5]
    pixels[y + 1, x - 1, :3] = LINE


def tackle():
    """The raiders' block, lashed to a bough of the giant on the rim. The hoist's rope comes up to it out of the beam's
    iron cap, goes over the wheel, and is made fast round the trunk."""
    left, top = SPOT
    pixels = np.zeros((SIZE[1], SIZE[0], 4))
    # as far gone into the hour as the rope the deck hangs by
    rope, iron = in_light(ROPE, 'heap') * 0.56 + np.array([44, 62, 56]), in_light(IRON, 'heap')
    x, y = WHEEL[0] - left, WHEEL[1] - top
    fast, first = TRUNK[0] - left + 1, TURNS[0] - top
    slack = [(round(x + 3 + (fast - x - 3) * share + 3 * np.sin(np.pi * share)), row) for row in range(y, first + 1) for share in [(row - y) / (first - y)]]
    twisted(pixels, slack, rope, 2, SOFT)
    twisted(pixels, [(x - WHEEL_HALF - 1, row) for row in range(y - 1, CAP_ROW - top)], rope)
    wheel(pixels, (x, y), SLATED, iron)
    slung(pixels, rope)
    round_trunk(pixels, rope)

    return Image.fromarray(pixels.round().astype(np.uint8))


def slung(pixels, rope):
    """The strop: its two ends come together in the ring over the sheave, and its turns lie over where they start."""
    (left, top), (ring, eye) = SPOT, (WHEEL[0], WHEEL[1] - WHEEL_HALF - 2)
    for first, row in LEGS:
        side = 1 if first > ring else -1
        run = [(round(first + (ring + side * 1.5 - first) * share) - left, at - top) for at in range(row, eye + 1) for share in [(at - row) / (eye - row)]]
        twisted(pixels, run, rope - 14, 2, SOFT)

    for turn in range(3):
        for down in range(SHOWS):
            across = STROP[0] + turn * APART + round(down * 0.42) - left
            row = STROP[1] + down - top
            # it goes round the bough at both its ends, so there it is narrow and has no light
            ends = down in (0, SHOWS - 1)
            pixels[row, across - 1:across + 4] = (*SOFT, 255)
            tones = (1, 2, 1) if ends else (2, 3, 2) if (down + turn) % 3 == 0 else (3, 4, 5)
            pixels[row, across + ends:across + 3 - ends, :3] = rope[list(tones)][ends:3 - ends]


def round_trunk(pixels, rope):
    """Three turns that go with the stem's round: they bend down out of sight at both its sides, and are dark there. One end hangs from them."""
    (left, top), (first, last) = SPOT, TRUNK
    for turn in TURNS:
        for column in range(first, last + 1):
            across = (column - first) / (last - first)
            row = turn - top + round(3.4 * np.sin(np.pi * across) ** 0.7 - 1.5 * across)
            hidden = min(column - first, last - column)
            pixels[row + 2, column - left] = (*SOFT, 255)
            tones = (1, 0) if hidden == 0 else (2, 1) if hidden == 1 or column % 4 == 0 else (4, 2) if across < 0.55 else (5, 3)
            pixels[row:row + 2, column - left] = [(*rope[tone], 255) for tone in tones]

    twisted(pixels, [(last - left - 6 + (row % 9 > 5), row) for row in range(TURNS[-1] - top + 4, SIZE[1] - 2)], rope, 2, SOFT)


HOIST = {
    'ride/hoist-dusk': lambda: hung(dusked(lying('ride/hoist'))),
    **{f'ride/hoist-swing-{i}': (lambda lean=lean: hung(dusked(lying('ride/hoist')), lean)) for i, lean in enumerate(LEANS)},
    'dress/heap-tackle': tackle,
}
