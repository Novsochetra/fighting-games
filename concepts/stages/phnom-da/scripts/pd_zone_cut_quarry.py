"""The Laterite Cut's back walls as a quarry leaves them: benches of living stone, one plane behind
another, each cut sheer and straight with square inner corners. No joints: courses of pick marks and
the stone's own pits (`pd_zone_cut_tools`), the broken ledges of the lifts already taken off, a washed
lit lip on every bench, the storm's light on its left edge, a damp foot, and the shade a nearer bench
leaves at the foot of the one behind it. Flat tones, no dither and no lone pixels."""
import numpy as np

from pd_hill_kit import HEIGHT, picture_of
from pd_zone_cut_stone import tops_of
from pd_zone_cut_tools import pitted, tooled
from pd_zone_cut_weather import slow_tones

# dark to light: the wet red-maroon of the cut's rock seen through the rain, a step greyer than the road's
WALL = np.array([(48, 28, 35), (76, 45, 48), (103, 65, 62), (128, 84, 76), (153, 107, 92), (188, 142, 116)], float)
# the storm's low light on what faces the open sky
STORMLIT = np.array((176, 122, 86), float)
LAST = len(WALL) - 1
CONTACT = 7


def panels(shape, tops, seed):
    """The stances the face was cut from: sheer panels a shade apart, a kerf down part of the line
    between two of them, lit on its right; and where each panel starts and ends."""
    rows, columns = shape
    rng = np.random.default_rng(seed)
    marks = np.zeros(shape)
    stances = []
    x = 0
    while x < columns:
        wide = int(rng.integers(24, 58))
        stances.append((x, min(x + wide, columns)))
        marks[:, x:x + wide] += rng.choice((-0.6, -0.25, 0.2, 0.55))
        if 0 < x < columns - 1:
            first = tops[x] + int(rng.integers(0, 16))
            last = min(first + int(rng.integers(26, 80)), rows)
            marks[first:last, x] = -1.7
            marks[first:last, x + 1] += 0.9
        x += wide

    return marks, stances


def lifts(shape, tops, seed):
    """The ledges of the lifts split off so far: a dark undercut with the light on the stone below it,
    in runs that never go right across."""
    rows, columns = shape
    rng = np.random.default_rng(seed)
    marks = np.zeros(shape)
    row = int(rng.integers(14, 20))
    while row < rows:
        x = int(rng.integers(0, 26))
        while x < columns:
            run = int(rng.integers(18, 54))
            for column in range(x, min(x + run, columns)):
                at = tops[column] + row
                if at < rows - 1:
                    marks[at, column] = -2.0
                    marks[at + 1, column] = 0.9
            x += run + int(rng.integers(14, 44))
        row += int(rng.integers(17, 25))

    return marks


def sides(solid):
    """The open left end of a bench catches the light, its open right end stands in its own shade."""
    left = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    right = solid & ~np.pad(solid, ((0, 0), (0, 2)))[:, 2:]
    left[:, 0] = right[:, -1] = right[:, -2] = False

    return left * 1.6 - right * 1.5


def settled(tones, solid):
    """Whole tones with no pixel left alone among neighbours that all differ from it."""
    index = np.clip(np.round(tones), 0, LAST).astype(int)
    padded = np.pad(index, 1, mode='edge')
    near = np.stack([padded[:-2, 1:-1], padded[2:, 1:-1], padded[1:-1, :-2], padded[1:-1, 2:]])
    alone = (near != index).all(0) & solid

    return np.where(alone, np.sort(near, axis=0)[1], index)


def bench(width, steps, seed, light=0.0, worked=1.0, damped=1.0):
    """One plane of stone: every column solid under its step's top, `light` tones up or down, its tool
    marks as deep as it is `worked`, its foot as dark as it is `damped`."""
    shape = (HEIGHT, width)
    tops = tops_of(steps, width)
    depth = np.arange(HEIGHT)[:, None] - tops[None]
    solid = depth >= 0
    stood, stances = panels(shape, tops, seed)
    tones = 2.75 + light - np.clip(depth / 90, 0, 1) * 0.7 + stood + slow_tones(shape, tops, seed + 5, damped)
    cuts = tooled(shape, stances, tops, seed + 1) + pitted(shape, seed + 3)
    tones += cuts * (depth > 4) * worked + lifts(shape, tops, seed + 2) + sides(solid)
    tones = np.where(depth == 0, LAST, np.where(depth == 1, 3.8 + light, tones))

    return settled(tones, solid), solid, tops


def in_contact(pixels, behind, tops):
    """The foot of what stands behind, dark where the nearer bench's top meets it."""
    for column, top in enumerate(tops):
        for up in range(1, CONTACT + 1):
            row = top - up
            if 0 <= row < HEIGHT and behind[row, column]:
                pixels[row, column, :3] *= 1 - 0.42 * (1 - up / (CONTACT + 1))

    return pixels


def stormlit(pixels, solid, behind, tops, seed):
    """A thin ochre edge down every left side that stands against the sky, bright at its lip and broken by
    chips, more of them the further down; where another bench stands behind it (`behind`) the stone only turns
    a tone lighter, or the wall would be so many cut-outs laid on one another."""
    edge = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    edge[:, 0] = False
    chips = np.repeat(np.random.default_rng(seed).random(HEIGHT // 3), 3)
    for row, column in np.argwhere(edge):
        depth = row - tops[column]
        if behind[row, column - 1]:
            pixels[row, column, :3] = WALL[3 if chips[row] < 0.6 else 2]
        elif chips[row] < 0.9 - depth / 90:
            pixels[row, column, :3] = STORMLIT if depth < 34 else WALL[4]
        elif depth > 2:
            pixels[row, column, :3] = WALL[2]


def quarried(width, planes, seed, worked=1.0):
    """`planes` from the furthest to the nearest, each `(steps, light)` with its steps as
    `(left, right, top)`; their marks as deep as they are `worked`."""
    pixels = np.zeros((HEIGHT, width, 4))
    behind = np.zeros((HEIGHT, width), bool)
    for i, (steps, light) in enumerate(planes):
        index, solid, tops = bench(width, steps, seed + i * 10, light, worked)
        pixels = in_contact(pixels, behind, tops)
        pixels[solid] = np.dstack([WALL[index], np.full(index.shape, 255.0)])[solid]
        stormlit(pixels, solid, behind, tops, seed + i)
        behind |= solid

    return picture_of(pixels)
