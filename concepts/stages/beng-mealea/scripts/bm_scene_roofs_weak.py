"""The two places where the roof will not hold: a stretch of the second roof's own capping and the ridge at
the end. Long stones, none as wide as the next, on the course of tile ends every ridge here has, broken
away from below; what tells of the danger is the sag, the cracks and the roots that have found them."""
import numpy as np
from PIL import Image, ImageDraw

from bm_art import without_specks
from bm_inks import STONE
from bm_kit_matter import noise, paint
from bm_scene_roofs_roots import COLD_ROOT, DAY_ROOT, root

RAMP = STONE['roof']
CAP, TEETH, TALL = 9, 15, 34
NOTHING = np.nan


class Stretch:
    """One weak stretch: its capping stones' widths, how far each has sunk, its crack and that one's
    branches (lines of [x, y]), the
    stones left hanging under it ([left, right, foot]) and the roots that come through."""

    def __init__(self, stones, cracks, under, strands, gone, seed):
        self.stones, self.cracks, self.under, self.strands = stones, cracks, under, strands
        self.gone, self.seed = gone, seed
        self.wide = sum(stones)

    def rows(self, sunk, open_joints=0):
        """The stretch as tones with every stone where it has sunk to."""
        out = np.full((TALL, self.wide), NOTHING)
        self.hanging(out, max(sunk) // 2)
        left = 0
        for number, (wide, down) in enumerate(zip(self.stones, sunk)):
            self.teeth(out, left, left + wide, down)
            face = capping(wide, self.seed + number)
            out[down:down + CAP, left:left + wide] = np.where(np.isnan(face), out[down:down + CAP, left:left + wide], face)
            if open_joints and number:
                out[down + 1:down + CAP + 3, left - 1:left - 1 + open_joints] = 0

            left += wide

        self.crack(out, sunk)

        return out

    def teeth(self, out, left, right, down):
        """The tile ends under the capping, some of them gone."""
        random = np.random.default_rng(self.seed + left)
        for start in range(left, right, 6):
            wide = min(6, right - start)
            if wide < 4 or random.random() < 0.2:
                out[CAP + down - 1:CAP + down + 3, start:start + wide] = 1
                continue

            foot = TEETH + down - int(random.integers(0, 3))
            out[CAP + down - 1:foot, start:start + wide] = 3.4 - np.arange(wide)[None] * 0.3
            out[CAP + down, start:start + wide - 1] = 5
            out[CAP + down + 1:foot - 1, start] = 4.4
            out[CAP + down - 1:foot, start + wide - 1] = 1
            out[foot - 1, start:start + wide] = 1

    def hanging(self, out, down):
        """What is left of the vault under it, each stone broken off where it broke."""
        y, x = np.mgrid[0:TALL, 0:self.wide]
        ragged = noise((self.wide, TALL), (4, 6), self.seed) * 2.2
        for number, (left, right, foot) in enumerate(self.under):
            slant = (x - (left + right) / 2) * (0.4, -0.3, 0.2, -0.45, 0.3)[(number + self.seed) % 5]
            there = (x >= left) & (x < right) & (y >= CAP) & (y < foot + down + ragged + slant)
            face = noise((self.wide, TALL), (6, 4), self.seed + number)
            tone = np.where(face > 0.42, 3, np.where(face < -0.35, 1.4, 2)) - (x > right - 3) * 0.7 - (y > foot - 3) * 0.7
            out[there] = tone[there]
            edge = there & ~np.roll(there, -1, 0)
            out[edge | there & (x == right - 1)] = 0
            out[there & (x == left) & (y > TEETH) & (y < foot - 3)] = 2.6

    def crack(self, out, sunk):
        """One crack from the chipped lip through stone after stone into the course below, its branches
        uneven; what looks up at its foot has the light."""
        there = Image.new('L', (self.wide, TALL))
        draw = ImageDraw.Draw(there)
        lefts = np.cumsum((0, *self.stones))
        for points in self.cracks:
            downs = [sunk[int(np.searchsorted(lefts, x, side='right')) - 1] for x, _ in points]
            draw.line([(x, y + down) for (x, y), down in zip(points, downs)], fill=1)

        (start, _), down = self.cracks[0][0], sunk[int(np.searchsorted(lefts, self.cracks[0][0][0], side='right')) - 1]
        split = (np.asarray(there) > 0) & ~np.isnan(out)
        under = np.roll(split, 1, 0) & ~split & (np.nan_to_num(out) > 1.5)
        out[under] = np.minimum(out[under] + 1.4, 6.4)
        out[split] = 0.4
        out[down, start - 1:start + 3] = NOTHING
        out[down + 1, start:start + 2] = 0.4

    def rooted(self, tones, day=TEETH):
        """The tones as a picture, with its roots: gold in the sun's height, cold under it."""
        pixels = paint(tones, RAMP)
        for number, (points, across) in enumerate(self.strands):
            cold = np.zeros_like(pixels)
            for layer, colours in ((pixels, DAY_ROOT), (cold, COLD_ROOT)):
                root(layer, points, across, colours, 0.4, number + self.seed)

            under = (cold[..., 3] > 0) & (np.arange(TALL)[:, None] >= day)
            pixels[under] = cold[under]

        return Image.fromarray(pixels)


def capping(wide, seed):
    """A long worn stone in the sun: its lip bright, its face stained, its foot and its right in the shade."""
    y, x = np.mgrid[0:CAP, 0:wide]
    stain = noise((max(wide, 8), CAP), (8, 3), seed)[:, :wide]
    tone = np.interp(y, (0, 1, 2, 4, 6, 8), (7, 6, 5.2, 4.6, 3.8, 3))
    tone += np.where(stain > 0.25, 0.5, np.where(stain < -0.3, -0.9, 0)) * (y > 1) - (x > wide - 3) * 0.8 + (x == 1) * 0.5
    tone[0] -= (noise((max(wide, 8), 1), (5, 1), seed + 3)[0, :wide] > 0.1) * 1
    tone[CAP - 1] = 1
    tone[2:, 0] = 1
    tone[1, 0] = 3
    chipped = (y == 0) & ((x == 0) | (x == wide - 1) | ((x + seed) % 17 == 0))
    tone[chipped] = NOTHING

    return tone


ROOF = Stretch(
    (20, 12, 26, 14), (((12, 0), (15, 2), (22, 3), (26, 5), (34, 6), (39, 9), (41, 12), (40, 15), (44, 20)), ((26, 5), (25, 8), (28, 10)), ((39, 9), (47, 8), (51, 6))),
    ((0, 11, 22), (11, 19, 17), (19, 30, 21), (30, 37, 15), (37, 49, 19), (49, 57, 15), (57, 72, 23)),
    (([(26, 8), (24, 16), (28, 24), (25, 33)], (3, 1)), ([(50, 10), (53, 18), (50, 27)], (2.4, 1)), ([(29, 16), (33, 22), (32, 28)], (2, 1))),
    (14, 59), 5,
)
RIDGE = Stretch(
    (17, 24, 12, 27), (((29, 0), (31, 2), (37, 3), (44, 5), (50, 5), (56, 8), (58, 12), (56, 16), (59, 22)), ((37, 3), (35, 6), (37, 8)), ((56, 8), (65, 9), (70, 7))),
    ((0, 13, 25), (13, 22, 20), (22, 31, 17), (31, 45, 25), (45, 52, 18), (52, 64, 21), (64, 80, 26)),
    (([(44, 6), (46, 14), (42, 22), (45, 33)], (3, 1)), ([(60, 9), (57, 17), (60, 28)], (2.4, 1)), ([(43, 20), (38, 26), (39, 31)], (2, 1))),
    (18, 63), 11,
)


def torn(tones, edges, seed, outer):
    """The ends that stay (`outer`), or what falls out between them, parted along the same torn line."""
    y, x = np.mgrid[0:tones.shape[0], 0:tones.shape[1]]
    left, right = (edge + np.round(noise((8, TALL), (8, 4), seed + side)[:, 0] * 4)[:, None] for side, edge in enumerate(edges))
    inner = (x >= left) & (x < right)
    out = np.where(inner != outer, tones, NOTHING)
    face = ~np.isnan(out) & (((x == left - 1) | (x == right)) if outer else ((x == left) | (x == right - 1)))
    out[face] = np.where(y < CAP, 5, 1)[face]

    return out


def dropped(stretch, tones):
    """What falls: its stones apart, each tipped its own way."""
    inner = torn(tones, stretch.gone, stretch.seed, False)
    out = np.full_like(inner, NOTHING)
    lefts = np.cumsum((0, *stretch.stones))
    for number, (left, right) in enumerate(zip(lefts, lefts[1:])):
        lean = (0.3, -0.24, 0.16, -0.34)[number]
        for column in range(left, right):
            down = 3 + number % 2 * 3 + round((column - (left + right) / 2) * lean)
            moved = np.roll(inner[:, column], max(down, 0))
            out[:, column] = moved

    return out


def of_stone(tones):
    return without_specks(Image.fromarray(paint(tones, RAMP)), 12)


def beats(stretch, deep):
    """Whole, giving, falling, and what stays. `deep`: over a roof that is still there no sky shows through
    a dip, but the dark under the stone."""
    still, giving = stretch.rows((0, 1, 1, 0)), stretch.rows((0, 2, 3, 1), 1)
    if deep:
        for tones in (still, giving):
            head = np.isnan(tones) & (np.cumsum(~np.isnan(tones), axis=0) == 0)
            tones[head & (np.arange(TALL)[:, None] < CAP)] = 1

    return [
        stretch.rooted(still), stretch.rooted(giving), of_stone(dropped(stretch, giving)),
        of_stone(torn(giving, stretch.gone, stretch.seed, True)),
    ]


# the ridge's end past the stretch that gives way: a step, and the capping on from there, gold over the
# vault's own blue stones
STEP = Stretch((17,), (((8, 0), (10, 3), (15, 4)),), ((0, 9, 21), (9, 17, 24)), (), (0, 17), 31)
EAST = Stretch(
    (23, 27, 15), (((37, 0), (35, 3), (28, 5), (25, 8), (27, 12)),),
    ((0, 13, 23), (13, 26, 20), (26, 38, 24), (38, 53, 21), (53, 65, 23)), (([(31, 9), (28, 17), (30, 26)], (2.4, 1)),), (0, 65), 37,
)


def end_of_ridge():
    out = Image.new('RGBA', (STEP.wide + EAST.wide - 1, TALL + 8))
    out.alpha_composite(STEP.rooted(STEP.rows((0,))), (0, 8))
    out.alpha_composite(EAST.rooted(EAST.rows((0, 0, 0))), (STEP.wide - 1, 0))

    return out


def weak():
    return beats(ROOF, False)


def ridge():
    return beats(RIDGE, True)
