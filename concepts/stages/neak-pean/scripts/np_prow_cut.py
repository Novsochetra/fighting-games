"""A pose of the Prow Bearer cut plainly out of its painting: its own pieces alone, cleared, and put onto
the game's pixels by the owner's Pixelize, `step` of the painting's pixels to one of the sheet's. No pixel
is drawn, mended or moved: what the sheet shows is what Pixelize reads in the painting.

The painter's scale differs from picture to picture, so every pose names its own step: his board is
68 sheet pixels long in all of them. The one free choice is where the cells begin (np_prow_start.py).
"""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import CACHE, MISSION, cleared, graded, labelled, painting
from np_prow_start import best_phase

REWORK = MISSION / 'chatgpt/rework'
# as many as Pixelize gives: the whole sheet is brought onto one palette afterwards
COLOURS = 128
# fewer pixels than this by themselves are a crumb of an outline
CRUMB = 4


@dataclass(frozen=True)
class Pose:
    picture: str
    # the box it lies in, in the painting's pixels: left, top, right, bottom
    box: tuple
    step: float
    # the painting's column that stands on his feet's spot, and the row under his soles; with no row
    # his lowest pixel stands on the ground
    at: tuple
    # where the painter put his pupil: the cells begin where it fills one of them
    eyes: tuple = ()
    # which of the box's pieces are taken, the biggest first
    parts: tuple = (0,)
    # the light of the whole picture, where the painter mixed one brighter than the others
    light: tuple = (1, 1, 1)


@lru_cache(maxsize=2)
def clear_picture(name):
    return cleared(Image.open(REWORK / f'{name}.png').convert('RGB'))


def only_parts(picture, parts):
    pixels = np.asarray(picture).copy()
    height, width = pixels.shape[:2]
    # told apart on squares of two pixels: the painter leaves far more than that between two things
    solid = np.pad(pixels[..., 3] > 0, ((0, height % 2), (0, width % 2)))
    squares, count = labelled(solid.reshape(-(-height // 2), 2, -1, 2).any((1, 3)))
    labels = squares.repeat(2, 0).repeat(2, 1)[:height, :width]
    sizes = np.bincount(squares.ravel(), minlength=count + 1)[1:]
    order = np.argsort(-sizes) + 1
    pixels[~np.isin(labels, order[list(parts)])] = 0

    return Image.fromarray(pixels)


@lru_cache(maxsize=None)
def figure_of(pose):
    return only_parts(clear_picture(pose.picture).crop(pose.box), pose.parts)


def without_crumbs(small):
    pixels = np.asarray(small).copy()
    solid = pixels[..., 3] > 0
    labels, count = labelled(solid)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    pixels[solid & (sizes[labels] < CRUMB)] = 0

    return Image.fromarray(pixels)


def kept(canvas, name):
    """The canvas on disk; Pixelize's copies of it go only when it has changed."""
    source = CACHE / f'prow-{name}.png'
    if not source.exists() or Image.open(source).tobytes() != canvas.tobytes():
        canvas.save(source)
        for stale in CACHE.glob(f'prow-{name}-w*'):
            stale.unlink()

    return source


def cut(pose, name, beat=()):
    """The pose's picture, the cell of it that stands on his feet's spot, one row under his soles, and the
    painting's column and row its first cell begins at. `beat`: poses whose cells begin at the same place under him, so that what the painter kept still
    from one to the next keeps still."""
    figure = figure_of(pose)
    start = best_phase(pose, figure, [(one, figure_of(one)) for one in beat or (pose,)])

    across, down = (int(-(-(size + first) // pose.step)) for size, first in zip(figure.size, start))
    canvas = Image.new('RGB', (round(across * pose.step), round(down * pose.step)), (255, 0, 255))
    canvas.paste(figure, start, figure)
    small = graded(without_crumbs(painting(kept(canvas, name), width=across, colours=COLOURS)), pose.light)

    left, top, *_ = pose.box
    spot, sole = pose.at
    ahead = round((spot - left + start[0]) / pose.step)
    floor = small.getbbox()[3] if sole is None else round((sole - top + start[1]) / pose.step)

    return small, (ahead, floor), (left - start[0], top - start[1])
