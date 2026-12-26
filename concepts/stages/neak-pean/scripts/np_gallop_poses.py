"""Balaha standing, turning, rearing and bowing, frame by frame, off the four sheets painted for it.

Every frame is held by the same hind hooves, so he rears and bows where he stands; as he turns about they
come round under him. The frames that are held have a second drawing: his mane blown while he is up, his
flank settled while he bows. In his leap ashore he is held by his withers, as in the gallop.
"""
import numpy as np
from PIL import Image

from np_gallop_cut import CLEAR, Inks, figures, gridded, outlined, without_crumbs
from np_gallop_inks import HORSE

CELL = (148, 140)
GROUND = 136
# his hind hooves' middle, as far along the cell as the gallop holds them
HIND = 56
# the sheets' own pixels to one of his: each was painted a little larger or smaller
TURN = 'rework/g-horse-turn'
LEAP = 'rework/g-horse-leap'
PITCH = {'horse-rear': 3.75, 'horse-kneel': 3.53, TURN: 3.6, LEAP: 3.4}
# where the garland lies on his withers, and how far over the ground his hooves are as he flies over the edge
WITHERS, FLIES = 82, 14
MARIGOLD = 11
# how far before `HIND` they are, seen from the front and nearly round
FRONT, ROUND = 20, 7
MANE = (7, 8, 9, 10)
WAVE = (0, 1, 1, 0, -1, -1)


def grids(name):
    inks = Inks(HORSE)
    rgb, masks = figures(name)

    return [without_crumbs(gridded(rgb, mask, inks, PITCH[name])[0]) for mask in masks]


def waved(grid):
    """The mane and tail a pixel to and fro, row by row."""
    out = grid.copy()
    for row in range(len(grid)):
        shift = WAVE[(row // 2) % len(WAVE)]
        hair = np.isin(grid[row], MANE)
        out[row][hair] = CLEAR
        moved = np.roll(hair, shift)
        free = moved & ((out[row] == CLEAR) | hair)
        out[row][free] = np.roll(grid[row], shift)[free]

    return closed(out, grid)


def closed(out, before):
    """A hole the blowing opened inside the hair is hair again."""
    solid = np.pad(out != CLEAR, 1)
    around = sum(np.roll(solid, step, axis).astype(int) for step in (1, -1) for axis in (0, 1))
    holes = (out == CLEAR) & (around[1:-1, 1:-1] >= 3)
    out[holes] = np.where(before[holes] == CLEAR, MANE[0], before[holes])

    return out


def settled(grid, share=0.6):
    """Breathed out: all above his legs a pixel lower."""
    ys = np.nonzero((grid != CLEAR).any(1))[0]
    cut = int(ys.min() + (ys.max() - ys.min()) * share)
    out = grid.copy()
    out[1:cut] = grid[: cut - 1]
    out[0] = CLEAR

    return out


def hind_of(picture):
    """The middle of the hooves on the ground at his back end."""
    alpha = np.asarray(picture)[..., 3] > 0
    foot = np.nonzero(alpha.any(1))[0].max()
    xs = np.nonzero(alpha[foot - 2 : foot + 1].any(0))[0]
    end = xs[xs < xs.min() + 26]

    return (end.min() + end.max()) / 2


def placed(picture, left, top):
    cell = Image.new('RGBA', CELL)
    cell.alpha_composite(picture, (left, top))

    return cell


def stood(grid, inks, ahead=0):
    picture = outlined(grid, inks)
    picture = picture.crop(picture.getbbox())

    return placed(picture, round(HIND + ahead - hind_of(picture)), GROUND + 1 - picture.height)


def leapt(grid, inks, over=0):
    picture = outlined(grid, inks)
    picture = picture.crop(picture.getbbox())
    pixels = np.asarray(picture).astype(int)
    garland = np.argwhere((pixels[..., :3] == inks.colours[MARIGOLD]).all(-1))
    top = garland[garland[:, 0] <= garland[0, 0] + 1]

    return placed(picture, round(WITHERS - top[:, 1].mean()), GROUND + 1 - over - picture.height)


def cells():
    """In the order of `HORSE_POSES` in render/scene/gallop/horse-poses.js."""
    inks = Inks(HORSE)
    rear, kneel = grids('horse-rear'), grids('horse-kneel')
    _, front, round_ = grids(TURN)
    stand, bow = kneel[0], kneel[3]
    frames = [stand, settled(stand), *rear[:4], waved(rear[3]), rear[4], *kneel[1:4], settled(bow)]
    spring, over, reach, land = grids(LEAP)
    leap = [leapt(spring, inks), leapt(over, inks, FLIES), leapt(reach, inks), leapt(land, inks)]
    turned = [stood(front, inks, FRONT), stood(round_, inks, ROUND)]

    return [stood(grid, inks) for grid in frames] + turned + leap
