"""What holds the canal's landings up, seen under their boards: the stages' own piles carried on over the flood's
front, which hides whatever is under the road, down to where they stand in it, a ring lapping round each and its
dark lying torn on the water; and what is tied up under there, a keep basket at the near one, a dugout at the far.
Light from the left; the first row is the stage picture's TOP."""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT, broken

# the stage picture's rows: its boards, the flood's front, the water at its near and at its far piles
WALK, TOP, LINE, FAR_LINE = 68, 80, 88, 83
DEEP = 20
# columns of the near piles and of the far ones behind them
PILES = {'near': [(33, 38), (61, 66), (89, 95)], 'far': [(13, 18), (52, 57), (80, 86), (117, 123)]}
BEHIND = {'near': [(26, 31), (82, 88)], 'far': [(7, 13), (45, 51), (74, 80), (111, 116)]}
WOOD = tones('1c2126', '39443a', '5c6348', '857b57')
HEMP = tones('3c3628', '7a6b4c', 'aa9870')
CANE = tones('241c17', '46372a', '6e5940', '96805a', 'b9a274')
HULL = tones('191512', '33261d', '523c2a', '7b5c3e', 'a98a60')
DARK = np.array((38, 42, 34))


def stage(name):
    return np.array(Image.open(GAME / f'sprites/lake/pd-stage-{name}-lashed.png').convert('RGBA'))[:, :128]


def middle_pile(pixels, left=61, foot=100):
    """One more pile under the near landing's long span, tied to the beam in a way of its own."""
    for row in range(WALK + 5, foot):
        for across, tone in enumerate((3, 2, 2, 1, 0)):
            tone = max(0, tone - (row < WALK + 9) - ((row * 7 + across * 3) % 17 < 3))
            pixels[row, left + across] = (*WOOD[tone], 255)
    for turn in (0, 3):
        for step in range(-1, 6):
            row = WALK + 7 + turn - step // 3
            pixels[row, left + step] = (*HEMP[2 if step < 2 else 1], 255)
            pixels[row + 1, left + step] = (*HEMP[0], 255)


def piles(name, frame):
    """One beat of four: what is tied up, the piles before it, their rings and their dark on the water."""
    source = stage(name)
    pixels = drawn(source.shape[1], DEEP)
    standing(pixels, source, BEHIND[name], FAR_LINE)
    in_the_shade(pixels)
    for foot in BEHIND[name]:
        lapped(pixels, foot, FAR_LINE - TOP, frame + 1, 1)
    TIED[name](pixels, frame)
    standing(pixels, source, PILES[name], LINE)
    for which, foot in enumerate(PILES[name]):
        lying(pixels, foot, frame, which)
        lapped(pixels, foot, LINE - TOP, frame + which, 3)

    return picture_of(pixels)


def in_the_shade(pixels):
    """The far piles stand deep under the boards: one slate brown, a little of the water's light up their left."""
    solid = pixels[..., 3] > 0
    edge = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    pixels[solid, :3] = (46, 50, 46)
    pixels[edge, :3] = (74, 76, 62)


def standing(pixels, source, posts, line):
    """The stage's own wood, wet and dark toward the water, green where the flood's old line was."""
    for left, right in posts:
        for row in range(TOP, line):
            wood = source[WALK + 12 + (row - TOP) % 9, left:right]
            solid = wood[:, 3] > 0
            share = 0.92 if row < line - 5 else 0.74 if row < line - 2 else 0.5
            tone = wood[:, :3] * share + (np.array((4, 12, 2)) if row == line - 6 else 0)
            pixels[row - TOP, left:right][solid] = np.column_stack([tone, np.full(right - left, 255)])[solid]


def lapped(pixels, foot, line, frame, reach):
    """The ring about a pile, open before it, wider and closer from beat to beat."""
    left, right = foot
    wide = reach + (0, 1, 2, 1)[frame % 4]
    for x in range(left - wide, right + wide):
        outside = x < left or x >= right
        if 0 <= x < pixels.shape[1] and (outside or (x + frame) % 5 < 3):
            pixels[line + (0 if outside else 1), x] = (*SILT[3], 225 if outside else 150)


def lying(pixels, foot, frame, seed):
    """Its dark on the water, in level strokes that slip to and fro and thin toward the eye."""
    left, right = foot
    for down in range(2, DEEP - (LINE - TOP)):
        if (down * 5 + seed * 3) % 7 == 6:
            continue

        slip = round(1.5 * np.sin(down * 1.7 + frame * np.pi / 2 + seed))
        for x in range(left + slip, right + slip + (down > 5)):
            if 0 <= x < pixels.shape[1] and not (down > 6 and broken(x + down * 7, 33)):
                pixels[LINE - TOP + down, x] = (*DARK, 200 - down * 11)


# a keep basket let down on its cord, half under: columns out from its middle to each side, row by row
KEEP = [2, 3, 5, 6, 6, 7, 7, 6]


def keep_basket(pixels, frame):
    """The catch kept alive in it: a woven round basket on a slack cord, its lid tied down."""
    middle, dip = 49, frame % 2
    for row in range(3 + dip):
        pixels[row, middle - (row > 1)] = (*HEMP[1], 255)
    for row, half in enumerate(KEEP[:len(KEEP) - dip]):
        for x in range(-half, half + 1):
            weave = (x * 2 + row * 3) % 5 == 0
            tone = 4 if row in (0, 3) and x < 2 else 3 if x < -half * 0.3 else 2 if x < half * 0.5 else 1
            tone = 0 if row == 2 else max(0, tone - 2) if weave else tone
            pixels[3 + dip + row, middle + x] = (*CANE[tone], 255)
    ringed(pixels, (middle - 8, middle + 8), 11, frame)


def dugout(pixels, frame):
    """A small dugout tied up out of the rain, bow to the right, only her near side seen."""
    left, right, dip = 22, 51, frame % 2
    for x in range(left, right):
        share = (x - left) / (right - left)
        sheer = 4 + dip - round(3 * abs(share - 0.42) ** 2 * 5)
        for row in range(max(0, sheer), 10):
            tone = 4 if row == sheer else 3 if row == sheer + 1 else 1 if row > 7 else 2
            tone -= x > 40 and row != sheer
            tone -= (x * 3 + row * 5) % 19 == 0
            if row - sheer < 8 - abs(share - 0.45) * 7:
                pixels[row, x] = (*HULL[max(tone, 0)], 255)
    for step in range(5):
        pixels[max(0, 3 - step), 50 + step // 2] = (*HEMP[1], 255)
    ringed(pixels, (left + 2, right - 3), 10, frame)


def ringed(pixels, span, line, frame):
    for x in range(span[0] - 2 - frame % 2, span[1] + 2 + frame % 2):
        if broken(x + frame * 2, 19):
            pixels[line, x] = (*SILT[3], 210)
        if broken(x + 5 + frame, 37) and span[0] + 2 < x < span[1] - 2:
            pixels[line + 2, x] = (*DARK, 170)


TIED = {'near': keep_basket, 'far': dugout}
