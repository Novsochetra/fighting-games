"""Where the cells of a plain cut begin. Any start gives a plain cut; this takes the one in which the
most of them lie on the painter's own pixels and in which his pupil fills a cell instead of falling
between two, so that he looks at one without a pixel being drawn.
"""
import numpy as np

PLACES = 7
# what a kept pupil is worth beside clean cells
PUPIL = 4.0


def crispness(pixels, step, start):
    """How little the painting's pixels differ from the one in the middle of their cell."""
    near = []
    for size, first in zip(pixels.shape[:2], start[::-1]):
        cells = ((np.arange(size) + first) / step).astype(int)
        near.append(np.clip(((cells + 0.5) * step - first).round().astype(int), 0, size - 1))

    return -np.abs(pixels - pixels[np.ix_(*near)]).mean()


def pupil(pixels, step, start, eye):
    """How far the cell his pupil lies in comes out darker than the one behind it and the one under it, each
    read as Pixelize reads it: the middle half."""
    def light(x, y):
        top, left = ((place + 0.25) * step - first for place, first in ((y, start[1]), (x, start[0])))
        cell = pixels[round(top) : round(top + step / 2), round(left) : round(left + step / 2)]

        return float(np.median(cell.reshape(-1, 3), axis=0).sum()) / 765

    column, row = (int((place + first) / step) for place, first in zip(eye, start))

    return min(light(column - 1, row), light(column, row + 1)) - light(column, row)


def start_at(pose, figure, phase):
    """The cells' start that puts his feet's spot at `phase` of its cell."""
    left, top, *_ = pose.box
    sole = figure.getbbox()[3] if pose.at[1] is None else pose.at[1] - top

    return tuple(round((share - place) % pose.step) for share, place in zip(phase, (pose.at[0] - left, sole)))


def scores(pose, figure, phases):
    pixels = np.asarray(figure)[..., :3].astype(float)
    starts = [start_at(pose, figure, phase) for phase in phases]
    clean = np.array([crispness(pixels, pose.step, start) for start in starts])
    share = (clean - clean.min()) / max(float(np.ptp(clean)), 1e-6)
    eyes = [(x - pose.box[0], y - pose.box[1]) for x, y in pose.eyes]
    seen = np.array([sum(pupil(pixels, pose.step, start, eye) for eye in eyes) for start in starts])

    return share + PUPIL * seen


def best_phase(pose, figure, beat):
    phases = [(x * pose.step / PLACES, y * pose.step / PLACES) for x in range(PLACES) for y in range(PLACES)]
    total = sum(scores(one, picture, phases) for one, picture in beat)

    return start_at(pose, figure, phases[int(np.argmax(total))])
