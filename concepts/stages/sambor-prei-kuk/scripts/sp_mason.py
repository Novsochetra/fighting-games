"""A bare wall of brick laid one brick at a time: the tower shells the hero fells (`sp_zone_moat_shell.py`,
`sp_zone_ravine_tower.py`). Nothing on it is carved. Every brick is a small solid under one sun from the
upper left, on a ramp that goes from teal shade through its clay to pale light, so the whole wall turns from
light to shade and stays a few clean colours. Where the facing is gone the raw core shows, set in: dark
under its upper lip, its lower lip lit.
"""
from dataclasses import dataclass, field

import numpy as np

COURSE = 5
STEPS = 9
BARE, FACE, CORE, INSIDE, FLAT = range(5)


def rgb(tone):
    return tuple(int(tone[i:i + 2], 16) for i in (1, 3, 5))


@dataclass
class Look:
    """the wall's clays, each a ramp of ten tones from teal shade to full sun, and how the sun lies"""
    face: list
    core: list
    # (share of the width where a side of the wall ends, how lit it is at its near edge and its far edge),
    # as it stands and once it lies
    sides: list
    down: list
    length: tuple = (7, 10)
    fade: float = 0.16
    # how unlike each other its bricks were fired
    uneven: float = 0.55
    seed: int = 1
    # the line round it, where not the usual (`lit`, `dark`)
    rim: dict = field(default_factory=dict)


@dataclass
class Wall:
    look: Look
    width: int
    height: int
    # where its shaded side is on each row
    edge: object
    # laid down on its right side, its left one up: the same bricks with the sun on their other sides
    lying: bool = False
    kind: np.ndarray = None
    tone: np.ndarray = None
    flat: np.ndarray = None
    rng: np.random.Generator = field(default=None)
    # every brick as it was laid: (left, past its joint, top row)
    laid: list = field(default_factory=list)

    def __post_init__(self):
        shape = (self.height, self.width)
        self.kind = np.zeros(shape, int)
        self.tone = np.zeros(shape, float)
        self.flat = np.zeros((*shape, 3))
        self.rng = np.random.default_rng(self.look.seed)

    def paint(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.kind[y, x] = FLAT
            self.flat[y, x] = rgb(colour) if isinstance(colour, str) else colour

    def add(self, x, y, step):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tone[y, x] += step

    def solid(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height and self.kind[y, x] != BARE

    def without(self, start, end):
        """shorter by the rows from `start` to `end`"""
        for name in ('kind', 'tone', 'flat'):
            setattr(self, name, np.delete(getattr(self, name), np.s_[start:end], axis=0))

        self.height = self.kind.shape[0]

        return self

    def pixels(self):
        out = np.zeros((self.height, self.width, 4))
        steps = np.clip(np.rint(self.tone), 0, STEPS).astype(int)
        for kind, ramp in ((FACE, self.look.face), (CORE, self.look.core), (INSIDE, self.look.core)):
            tones = np.array([rgb(tone) for tone in ramp], float)
            at = self.kind == kind
            out[at, :3] = tones[steps[at]]

        out[self.kind == FLAT, :3] = self.flat[self.kind == FLAT]
        out[self.kind != BARE, 3] = 255

        return out


def light_at(wall, x, y):
    """0 to 1: which side of the wall a point is on, and a little less sun toward its foot"""
    sides = wall.look.down if wall.lying else wall.look.sides
    across, start = min(1, (x + 0.5) / wall.edge(y)), 0.0
    for end, near, far in sides:
        if across <= end:
            break

        start = end

    lit = near + (far - near) * (across - start) / (end - start)

    return lit * (1 - wall.look.fade * y / wall.height)
