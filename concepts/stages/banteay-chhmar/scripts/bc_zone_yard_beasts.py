"""The animals that take the dusk for the evening: a dog asleep by the coals, hens gone to roost."""
import numpy as np
from PIL import Image

from bc_ec_lib import given
from bc_fit import folded, shrunk
from bc_zone_yard_gantry import toned
from bc_zone_yard_things import warmed
from bc_zone_yard_tools import finished

DOG, HEN = 0.64, 0.46


def spans(on, least):
    edges = np.flatnonzero(np.diff(np.concatenate([[0], on.astype(int), [0]])))

    return [(int(start), int(end)) for start, end in zip(edges[::2], edges[1::2]) if end - start >= least]


def poses(row, scale):
    """Four poses of a row, each in the same box, so the body never moves."""
    source = given('village-dog')
    solid = np.asarray(source)[..., 3] > 0
    top, foot = spans(solid.any(1), 8)[row]
    boxes = spans(solid[top:foot].any(0), 8)
    wide = max(right - left for left, right in boxes)

    out = []
    for left, right in boxes:
        whole = Image.new('RGBA', (wide, foot - top))
        whole.alpha_composite(source.crop((left, top, right, foot)))
        out.append(toned(shrunk(folded(whole, 12), width=round(wide * scale))))

    return out


def trimmed_alike(frames):
    boxes = np.array([frame.getbbox() for frame in frames])
    box = (*boxes[:, :2].min(0), *boxes[:, 2:].max(0))

    return [frame.crop(tuple(int(edge) for edge in box)) for frame in frames]


def roosting():
    """A hen that sits: her feet are under her."""
    awake = poses(1, HEN)
    legs = round(awake[0].height * 0.2)

    sat = [awake[i].crop((0, 0, awake[i].width, awake[i].height - legs)) for i in (0, 3)]

    return trimmed_alike([warmed(hen, (1.24, 1.14, 0.98), (14, 10, 0)) for hen in sat])


def pieces():
    return {
        'yd-dog': {'frames': finished(trimmed_alike(poses(0, DOG)))},
        'yd-hen': {'frames': finished(roosting())},
    }
