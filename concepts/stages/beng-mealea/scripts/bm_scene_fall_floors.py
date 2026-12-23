"""The floors he falls through as they lie on both sides of him: the walls of the two kits they are built of,
the hall's cornice, the worn slabs of its paving, the last stones over the next gallery."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS
from bm_scene_fall_light import HALL, LEFT, NEXT, SCREEN, WIDE, box
from bm_scene_fall_stones import DEEP, SLATE, block
from bm_scene_roofs_tones import lightness

# the kits' own shade, laid over deep ground as the game lays it, and where his column stands in the world
SHADES = dict(roof=((28, 52, 74), 0.34, 5224), **{'pass': ((24, 38, 56), 0.4, 5672)})


def laid_wall(rgb, kit, rows, first_row, tones=None):
    """The kit's wall on the world's own columns, its stones where the road's own would lie, in its own
    colours or by how light it is on `tones`."""
    shade, most, column = SHADES[kit]
    fill = np.asarray(Image.open(BACKDROPS / f'fill-bm-{kit}.png').convert('RGB')).astype(float)
    top, bottom = rows
    down = np.arange(first_row, first_row + bottom - top) % fill.shape[0]
    across = (np.arange(WIDE) + LEFT + column) % fill.shape[1]
    wall = fill[np.ix_(down, across)]
    if tones is None:
        wall = wall * (1 - most) + np.array(shade) * most
    else:
        light = lightness(wall)
        low, high = np.percentile(light, [2, 99])
        wall = tones[np.clip((light - low) / (high - low) * 5 + 0.7, 0, 6).round().astype(int)]

    rgb[box(LEFT, top, LEFT + WIDE, bottom)] = wall


def ceiling(rgb, own, left, right, seed=3):
    """The hall's cornice under the gallery's floor: long corbels, a band of petals under them, broken off
    where the floor went."""
    random = np.random.default_rng(seed)
    x = LEFT - int(random.integers(0, 20))
    while x < LEFT + WIDE:
        wide = int(random.integers(22, 40))
        if x + wide < left or x > right:
            spot = (max(x, LEFT), HALL - 6, min(x + wide, LEFT + WIDE), HALL + 6)
            block(rgb, spot, DEEP, 3.4, int(random.integers(1 << 20)))
            petals(rgb, (spot[0] + 1, spot[2] - 1), HALL + 5)

        x += wide - 1


def petals(rgb, reach, row):
    """A band of lotus petals hanging point down, each lit along its left."""
    for left in range(reach[0], reach[1] - 8, 9):
        area = rgb[box(left, row, left + 9, row + 10)]
        for x, tall, tone in ((0, 5, 2), (1, 7, 4), (2, 8, 5), (3, 9, 4), (4, 9, 3), (5, 8, 3), (6, 7, 2), (7, 5, 1), (8, 3, 0)):
            area[:tall, x] = DEEP[tone]
            area[tall, x] = DEEP[0]

        area[0] = DEEP[1]


def paving(rgb, reach, row, tones, base, seed):
    """The worn slabs of a floor along its edge, each its own height."""
    random = np.random.default_rng(seed)
    x = reach[0]
    while x < reach[1]:
        wide = int(random.integers(16, 34))
        block(rgb, (x, row, min(x + wide, reach[1]), row + 7 + int(random.integers(0, 3))), tones, base, int(random.integers(1 << 20)))
        x += wide - 1


def over_the_joint(rgb, own, left, right, seed=9):
    """The last stones over the next gallery's vault. They darken a little course by course, here and there one
    sooner than its neighbour, and the lowest hang down over the line where its wall begins, each as far as it
    likes, so the line itself is nowhere to be seen."""
    random = np.random.default_rng(seed)
    for first, base, least, most, every in ((NEXT - 22, 2.9, 10, 15, 0.4), (NEXT - 11, 2.8, 13, 20, 0.62), (NEXT - 5, 2.7, 9, 19, 1.0)):
        x = LEFT - int(random.integers(0, 14))
        while x < LEFT + WIDE - 6:
            wide = int(random.integers(15, 34))
            if (x + wide <= left or x >= right) and random.random() < every:
                top = first - int(random.integers(0, 4))
                spot = (max(x, LEFT), top, min(x + wide, LEFT + WIDE), top + int(random.integers(least, most)))
                there = block(rgb, spot, SLATE, base + random.uniform(-0.6, 0.4), int(random.integers(1 << 20)))
                if there is not None:
                    own[box(*spot)] |= there

            x += wide - 1


# the thick of the next gallery's vault on both sides of the lamp-lit wall he falls to: [left, right, the row
# its stones may reach, how light they are]
VAULTS = ((44, 92, 466, 3.3), (90, 202, 477, 3.1), (246, 350, 478, 3.0))


def over_the_vault(rgb, own, seed=33):
    """That vault from close by, as long as he falls past it: seen from its own floor it is near black, and so
    much of it at once took the colour out of the fall. Its courses in the slate of the stones over it, dark in
    the joints alone, the day from the broken floor on their left ends and along whatever hangs free."""
    random = np.random.default_rng(seed)
    for left, right, foot, base in VAULTS:
        row, laid = NEXT + 1, np.zeros(own.shape, bool)
        while row < foot - 7:
            tall = min(int(random.integers(10, 15)), foot - row)
            x = left + int(random.integers(-7, 5))
            while x < right - 8:
                wide = int(random.integers(13, 31))
                spot = (x, row, min(x + wide, right + 4), row + tall - int(random.integers(0, 3)) * (row + tall > foot - 8))
                there = block(rgb, spot, SLATE, base + random.uniform(-0.55, 0.6), int(random.integers(1 << 20)))
                if there is not None:
                    laid[box(*spot)] |= there

                x += wide - 1

            row += tall - 1

        free = laid & ~np.pad(laid, ((0, 1), (0, 0)))[1:]
        rgb[free] = SLATE[5]
        ends = laid & ~np.pad(laid, ((0, 0), (1, 0)))[:, :-1]
        rgb[np.roll(ends, 1, 1) & laid] = SLATE[6]
        own |= laid


def under_the_camp(rgb, seed=21):
    """The wet foundation of the gallery he ran through goes on over the line his screen ends on, its last
    stones each as deep as they were cut."""
    random = np.random.default_rng(seed)
    for top, least, most, every in ((SCREEN - 6, 13, 19, 1.0), (SCREEN + 9, 9, 15, 0.45)):
        x = LEFT - int(random.integers(0, 12))
        while x < -152:
            wide = int(random.integers(18, 38))
            if random.random() < every:
                spot = (max(x, LEFT), top, x + wide, top + int(random.integers(least, most)))
                block(rgb, spot, DEEP, 2.3 + random.uniform(-0.6, 0.5), int(random.integers(1 << 20)))

            x += wide - 1


# where the wall behind him ends over the next gallery, course under course: [left, right, top, foot] of
# each stone that still holds, most of them near the broken floor's ends
LAST_STONES = (
    (-56, -34, 430, 443), (-35, -11, 431, 443), (-12, 6, 429, 441), (5, 30, 430, 444), (29, 60, 431, 443),
    (-56, -40, 442, 455), (-41, -26, 441, 452), (12, 29, 442, 453), (28, 41, 442, 455), (40, 60, 442, 456),
    (-58, -44, 454, 466), (42, 60, 454, 469),
)


def ragged_foot(rgb, own):
    """The wall behind the way down stops in whole stones, stepping down to both sides as a vault does that
    fell in, the next gallery's day on their undersides: what he sees below them is that gallery and
    nothing in between."""
    for number, (left, right, top, foot) in enumerate(LAST_STONES):
        spot = (left, top, right, foot)
        there = block(rgb, spot, DEEP, 4.0 - (number * 7 % 5) * 0.22, 41 + number * 13)
        own[box(*spot)] |= there
        area = rgb[box(*spot)]
        open_below = ~own[box(left, top + 1, right, foot + 1)]
        area[there & open_below] = DEEP[6]

    own[box(-46, NEXT, 57, NEXT + 4)] = True
