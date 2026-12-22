"""Draws a standing lion in a pose, part over part.

    pose = {'body': (dx, dy, turn), 'chest': (dx, dy, turn), 'head': (dx, dy, turn), 'mane': (dx, dy, turn),
            'tail': (turn, curl), 'jaw': 0 shut to 1 wide, 'eyes': 'lit' | 'half' | 'shut' | 'out',
            'nearFore': (dx, lift, tilt), 'farFore': ..., 'nearHind': ..., 'farHind': ...}

Pixels to the right and down, degrees clockwise as drawn; a `lift` is up. What a pose leaves out is
at rest.
"""
import numpy as np
from scipy.ndimage import binary_closing

from sp_lions_bends import Bends
from sp_lions_bones import LEGS
from sp_lions_faces import with_eyes
from sp_lions_paint import CLEAR
from sp_lions_parts import PAD, puppet_parts
from sp_lions_warp import CELL, bent, laid_over, shift

FEET = (128, 156)
COVERED_BY = {'nearFore': 'shoulder', 'nearHind': 'haunch', 'farFore': 'trunk', 'farHind': 'trunk'}
# the widest gap in the lion's shape a leg's hidden top fills, and the highest slit over a hock
GAP, SLIT = 4, 4


def disk(radius):
    y, x = np.mgrid[-radius:radius + 1, -radius:radius + 1]

    return x * x + y * y <= radius * radius + 1


def slit_under(muscle, leg):
    """The slit a turned hock opens straight below the haunch."""
    height = muscle.shape[0]
    rows = np.arange(height)[:, None]
    bottom = np.where(muscle, rows, height).max(0, where=muscle, initial=-height)
    top = np.where(leg & (rows > bottom), rows, 2 * height).min(0)

    return (rows > bottom) & (rows < top) & (top - bottom <= SLIT + 1)


class Puppet:
    def __init__(self, picture, rig, palette):
        self.rig = rig
        self.palette = palette
        self.parts = puppet_parts(picture, rig, palette)
        self.bends = Bends(rig, self.parts)

    # a raised paw passes in front of the beard, and the mane lies over the shoulder
    ORDER = ('farHind', 'farFore', 'tail', 'trunk', 'nearHind', 'haunch', 'mouth', 'tongue', 'jaw', 'nearFore',
             'shoulder', 'skull')

    def part(self, name, look):
        if name != 'skull':
            return self.parts[name]

        return with_eyes(self.parts[name], self.rig['painting'], look, palette=self.palette, pad=PAD)

    def drawn(self, pose, order=ORDER):
        """The pose in a cell of the sheet, its paws on the feet line."""
        bones = self.bends.bones(pose)
        put = shift(FEET[0] - PAD - self.rig['middle'], FEET[1] - PAD - self.rig['ground'])
        placed = {name: put @ bone for name, bone in bones.items()}
        drawing = {name: bent(self.part(name, pose.get('eyes', 'lit')), self.bends.joints_at(name, placed), CELL)
                   for name in (*order, *(leg + 'Top' for leg in LEGS))}
        layers = []
        for name in order:
            if name in LEGS:
                layers.append(self.hidden_top(name, drawing, order))

            layers.append(drawing[name])

        frame = laid_over(*layers)
        # a belly low over the ground is cut by it, not drawn under it
        frame[FEET[1] + 1:] = CLEAR

        return frame

    @staticmethod
    def hidden_top(leg, drawing, order):
        """A leg's hidden top shows where the part over it lies, and in the narrow gaps a swung leg
        opens in the lion's shape, and nowhere else."""
        shape = laid_over(*(drawing[name] for name in order)) != CLEAR
        gaps = binary_closing(shape, disk(GAP)) & ~shape
        over = drawing[COVERED_BY[leg]] != CLEAR
        if leg == 'nearHind':
            return np.where(slit_under(over, drawing[leg] != CLEAR), 0, np.where(over, drawing[leg + 'Top'], CLEAR))

        return np.where(gaps | over, drawing[leg + 'Top'], CLEAR)
