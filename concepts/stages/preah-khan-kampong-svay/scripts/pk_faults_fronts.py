"""The layers alone: what hangs before the road is searched like the ground, and every copy's seam is tried."""
import numpy as np

from pk_faults_cuts import LEVEL, SHORTEST, bare_edges, turn
from pk_faults_holes import floats
from pk_faults_picture import Picture
from pk_faults_repeats import repeats

WATER = 192


def _seam(layer):
    """where a layer's second copy meets its first: a line far harder than the columns beside it"""
    x = layer.width - 1
    if layer.solid.shape[1] <= layer.width + 8:
        return
    both = layer.solid[:, x - 8 : x + 10].all(axis=1)
    steps = np.abs(np.diff(layer.light[both][:, x - 8 : x + 10], axis=1)).mean(axis=0) if both.sum() >= 16 else [0]
    if max(steps) == steps[len(steps) // 2] > 2.2 * np.median(steps) + 6:
        rows = np.flatnonzero(both)
        box = (x, int(rows[0]), x + 2, int(rows[-1]) + 1)
        yield {'kind': 'cut', 'box': box, 'score': 70, 'what': 'the copies of the layer do not join here'}


def _on_nothing(layer, box, ground, left):
    """whether there is no ground behind its foot; a flat leaf low on the screen lies on the water"""
    x0, y0, x1, y1 = box
    if y0 >= WATER and x1 - x0 >= 2 * (y1 - y0):
        return False
    at = int(layer.world[min(len(layer.world) - 1, (x0 + x1) // 2)]) - (x1 - x0) // 2 - left
    behind = ground[y1 - 3 : y1 + 2, max(0, at) : max(0, at + x1 - x0)]
    return not behind.size or behind.mean() < 0.3


def layer_faults(layer, zone):
    """the faults of one layer in its own pixels; only a front's outlines and stones are held to the road's rules"""
    found = list(_seam(layer))
    if layer.plane == 'front' and layer.solid.any():
        picture = Picture(layer.rgb, layer.solid, layer.light)
        found += bare_edges(picture, SHORTEST) + turn(bare_edges(picture.turned(), LEVEL))
        hanging = floats(layer.solid, lambda box: [layer.name])
        found += [each for each in hanging if _on_nothing(layer, each['box'], zone.solid, zone.left)]
        found += repeats(layer.light, layer.solid, lambda first, second: False)
    return found
