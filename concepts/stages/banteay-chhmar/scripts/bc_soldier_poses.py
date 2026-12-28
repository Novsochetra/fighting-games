"""A soldier's painted poses by name, each shrunk once and marked, and what is done to a grid by whole
pixels: a breath, a lean."""
from dataclasses import dataclass, field

import numpy as np

from bc_soldier_cut import CLEAR, Grid, masked, shrunk, turned, without_crumbs
from bc_soldier_marks import marked


@dataclass
class Pose:
    """`box` in its picture, `at` the column his feet stand round, `floor` their row; the eye, the
    crack and the flakes in the picture's own pixels, so they are read off the painting."""

    name: str
    box: tuple
    at: int
    floor: int
    step: float
    eye: tuple | None = None
    crack: tuple | None = None
    flakes: tuple = ()
    less: tuple = ()
    also: object = None
    over: str = 'chest'
    done: dict = field(default_factory=dict)

    def cell(self, spot):
        return int(np.floor((spot[0] - self.at) / self.step)), int((self.floor - spot[1]) // self.step)

    def marks(self):
        found = {'flakes': [(self.cell(spot), kind, shape) for spot, kind, shape in self.flakes], 'over': self.over}
        if self.eye:
            found['eye'] = self.cell(self.eye)
        if self.crack:
            found['crack'] = self.cell(self.crack)

        return found

    def pixels(self):
        cut = masked(self.name, box=self.box, less=self.less)

        return self.also(cut) if self.also else cut

    def grid(self, look='lit', keep=None):
        """`keep` cuts the picture further before it is shrunk; name it, and it is made only once."""
        key = (look, keep.__name__ if keep else None)
        if key not in self.done:
            pixels = keep(self.pixels()) if keep else self.pixels()
            whole = shrunk(pixels, (self.at, self.floor), self.step)
            self.done[key] = marked(without_crumbs(whole), self.marks(), look)

        return self.done[key]

    def turned(self, degrees, middle, below=0):
        """The pose turned as one block, its marks turned with it."""
        pixels = turned(self.pixels(), degrees, middle)
        angle = np.radians(degrees)

        def carried(spot):
            x, y = spot[0] - middle[0], spot[1] - middle[1]

            return middle[0] + x * np.cos(angle) + y * np.sin(angle), middle[1] - x * np.sin(angle) + y * np.cos(angle)

        marks = {'flakes': [(self.cell(carried(spot)), kind, shape) for spot, kind, shape in self.flakes]}
        if self.eye:
            marks['eye'] = self.cell(carried(self.eye))

        whole = without_crumbs(shrunk(pixels, (self.at, self.floor), self.step, below=below))

        return marked(whole, marks)


def breathed(grid, breath, belt, neck, still=999):
    """The chest and the head come down by whole pixels over legs that stand still; nothing right of
    `still` moves: a shield that stands on the ground."""
    chest, head = breath
    tones = grid.tones
    low, high = grid.up - belt, grid.up - neck
    edge = max(min(grid.ahead + still, tones.shape[1]), 0)
    out = np.pad(tones, ((0, 0), (0, 0)))
    if chest:
        out[high + chest : low + chest, :edge] = tones[high:low, :edge]
    if head:
        out[head : high + head, :edge] = np.where(
            tones[:high, :edge] != CLEAR, tones[:high, :edge], np.where(
                np.arange(high)[:, None] + head < high + chest, CLEAR, out[head : high + head, :edge]))
        out[:head, :edge] = CLEAR

    return Grid(out, grid.ahead, grid.up)


def on_floor(grid):
    """A turned body laid down: its lowest cell stands on the floor, whatever the turn did to it."""
    rows = np.nonzero((grid.tones != CLEAR).any(1))[0]

    return Grid(grid.tones[: rows.max() + 1], grid.ahead, rows.max() + 1)


def filled(polygon, colour):
    """A change of the picture: flat colour where a thing that is taken away stood."""
    from PIL import Image, ImageDraw

    def change(pixels):
        mask = Image.new('1', (pixels.shape[1], pixels.shape[0]))
        ImageDraw.Draw(mask).polygon(polygon, fill=1)
        out = pixels.copy()
        out[np.asarray(mask)] = (*colour, 255)

        return out

    return change
