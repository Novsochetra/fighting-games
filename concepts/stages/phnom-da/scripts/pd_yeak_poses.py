"""The Yeak's twenty painted poses on the game's pixels: one body size, one palette, each pose with
the spot his feet stand on and the way to shift parts of him by whole pixels."""
from functools import lru_cache

import numpy as np

from pd_art import MISSION, painting, pieces

PAINTED = MISSION / 'chatgpt'
# the width that puts one art pixel of these pictures on one game pixel; the swings are drawn a
# third coarser, so they are cut to the same width instead of to their own pixels
ACROSS = 711
# and the width that makes him as tall as the stone twin beside the tower's door, on the far bank
FAR_ACROSS = 362
# each group of poses: its picture, and the width it is cut to (None: onto its own pixels)
CUT = {
    'walk': ('walk', None),
    'slam': ('slam', ACROSS),
    'sweep': ('sweep', ACROSS),
    'throw': ('throw', None),
    'end': ('end', None),
    'far-walk': ('walk', FAR_ACROSS),
    'far-end': ('end', FAR_ACROSS),
}
COLOURS = 44
# a pixel that matches no neighbour takes the nearest one's colour when they look this much alike
ALIKE = 13
# the flood stands this far over his soles, just under the belt
WADES = 47

# where each pose stands: between the middle of its feet and its buckle, in the pose's own pixels
STANDS = {
    'walk': [54, 46, 56, 45],
    'slam': [52, 81, 49, 81],
    'sweep': [78, 82, 57, 71],
    'throw': [71, 72, 61, 60],
    'end': [60, 109, 38, 34],
    'far-walk': [27, 23, 29, 23],
    'far-end': [31, 56, 19, 18],
}


def lab(colours):
    rgb = np.asarray(colours, float) / 255
    rgb = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92)
    xyz = rgb @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]])
    share = np.cbrt(xyz / np.array([0.9505, 1.0, 1.089]))

    return np.stack(
        [116 * share[..., 1] - 16, 500 * (share[..., 0] - share[..., 1]), 200 * (share[..., 1] - share[..., 2])],
        axis=-1,
    )


def merged(colours, counts, most):
    """The two colours that look most alike become one, again and again, the common one winning."""
    colours, counts = np.asarray(colours, float), np.asarray(counts, float)
    while len(colours) > most:
        tones = lab(colours)
        apart = np.linalg.norm(tones[:, None] - tones[None], axis=-1)
        cost = apart * np.sqrt(np.minimum(counts[:, None], counts[None]))
        np.fill_diagonal(cost, np.inf)
        first, second = np.unravel_index(np.argmin(cost), cost.shape)
        total = counts[first] + counts[second]
        colours[first] = (colours[first] * counts[first] + colours[second] * counts[second]) / total
        counts[first] = total
        colours, counts = np.delete(colours, second, 0), np.delete(counts, second)

    return colours.round().astype(int)


def onto(pixels, palette):
    """Every painted pixel takes the palette's nearest colour."""
    out = pixels.copy()
    solid = pixels[..., 3] > 0
    seen, back = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    near = np.linalg.norm(lab(seen)[:, None] - lab(palette)[None], axis=-1).argmin(1)
    out[solid, :3] = palette[near][back.reshape(-1)]
    out[~solid] = 0

    return out


def settled(pixels):
    """Specks of almost the same colour join what they lie in: flat clusters, every detail kept."""
    solid = pixels[..., 3] > 0
    tones = lab(pixels[..., :3])
    lone, nearest, found = solid.copy(), np.full(solid.shape, np.inf), pixels.copy()
    for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
        beside = np.roll(solid, step, axis) & solid
        apart = np.where(beside, np.linalg.norm(np.roll(tones, step, axis) - tones, axis=-1), np.inf)
        lone &= apart > 0
        closer = apart < nearest
        nearest[closer] = apart[closer]
        found[closer] = np.roll(pixels, step, axis)[closer]

    out = pixels.copy()
    out[lone & (nearest < ALIKE)] = found[lone & (nearest < ALIKE)]

    return out


def _calmer(name, pixels):
    """The walk's red cloth and the last picture's cream shine are brought to the other pictures'."""
    out = pixels.astype(int)
    red, green, blue = out[..., 0], out[..., 1], out[..., 2]
    if name.endswith('walk'):
        cloth = (red > 90) & (red - green > 60) & (green < 95)
        out[cloth] = (out[cloth] * np.array([0.93, 0.96, 1.06, 1])).astype(int)

    if name.endswith('end'):
        height = pixels.shape[0]
        shine = (red > 215) & (green > 205) & (blue > 165)
        shine[: height // 3] = False
        out[shine, :3] = (150, 186, 158)

    return np.clip(out, 0, 255).astype(np.uint8)


@lru_cache(maxsize=1)
def poses():
    """{picture: [pose, ...]} as arrays, each cut to its paint, all in one palette."""
    found = {}
    for name, (picture, across) in CUT.items():
        cut = painting(str(PAINTED / f'yeak-{picture}.png'), across, 64)
        found[name] = [_calmer(name, np.asarray(piece)) for piece in pieces(cut, gap=3, smallest=200)]

    every = np.concatenate([pose[pose[..., 3] > 0][:, :3] for pose in sum(found.values(), [])])
    seen, counts = np.unique(every, axis=0, return_counts=True)
    palette = merged(seen, counts, COLOURS)

    return {name: [settled(settled(onto(pose, palette))) for pose in group] for name, group in found.items()}


def moved(pixels, dx, dy):
    out = np.zeros_like(pixels)
    height, width = pixels.shape[:2]
    from_y, from_x = max(0, -dy), max(0, -dx)
    to_y, to_x = max(0, dy), max(0, dx)
    out[to_y : height - from_y, to_x : width - from_x] = pixels[from_y : height - to_y, from_x : width - to_x]

    return out


class Pose:
    """One pose on a wide clear canvas; its soles on `SOLE`, its standing spot on `MIDDLE`."""

    WIDE, TALL, MIDDLE, SOLE = 400, 280, 200, 220

    def __init__(self, picture, index):
        cut = poses()[picture][index]
        self.pixels = np.zeros((self.TALL, self.WIDE, 4), np.uint8)
        top, left = self.SOLE - cut.shape[0], self.MIDDLE - STANDS[picture][index]
        self.pixels[top : self.SOLE, left : left + cut.shape[1]] = cut

    def by(self, dx=0, dy=0):
        """All of him, to the right and down."""
        out = self._copy()
        out.pixels = moved(self.pixels, dx, dy)

        return out

    def lean(self, top, waist=66, crown=146):
        """Row by row from the belt up, `top` pixels over at the crown: he leans, his hips stay."""
        out = self._copy()
        for y in range(self.SOLE - waist):
            share = min(1, (self.SOLE - waist - y) / (crown - waist))
            out.pixels[y] = np.roll(self.pixels[y], round(top * share), axis=0)

        return out

    def breathe(self, up, at=84):
        """What lies over the row `at` (from the soles) goes up; a row of belly is drawn twice."""
        out = self._copy()
        row = self.SOLE - at
        out.pixels[: row - up] = self.pixels[up:row]
        out.pixels[row - up : row] = self.pixels[row]

        return out

    def _copy(self):
        out = object.__new__(Pose)
        out.pixels = self.pixels.copy()

        return out
