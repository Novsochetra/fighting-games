"""Brings the loose pieces to the light and the colours of the finished screen they belong to (`causeway-c`,
if no other is named)."""
import numpy as np
from scipy import ndimage

from bm_new_sheet import picture

SCREEN = 'causeway-c'


def tones(values):
    flat = values.reshape(-1, values.shape[-1])
    flat = flat[flat[:, 3] > 0][:, :3] if flat.shape[1] == 4 else flat

    return flat.mean(axis=0), flat.std(axis=0)


def like_screen(sample, columns, rows, screen=SCREEN):
    # `sample` is the same matter as the screen's box: what makes the one's tones the other's
    here, spread = tones(sample)
    box = picture(screen)[slice(*rows), slice(*columns)]
    there, wanted = tones(box)
    # nothing on a piece is lighter than the lightest there
    lightest = np.percentile(box.reshape(-1, 3), 99, axis=0)

    return lambda values: np.minimum((values - here) * (wanted / spread) + there, lightest)


def cooled(part):
    # the key leaves a salmon tint on the outermost pixels: their blue goes back under their green
    solid = part[..., 3] > 0
    edge = solid & ndimage.binary_dilation(~np.pad(solid, 1), iterations=2)[1:-1, 1:-1]
    red, green, blue = (part[..., i] for i in range(3))
    salmon = edge & (red > green + 24) & (blue > green * 0.72)
    part = part.copy()
    part[salmon, 2] = (green[salmon] * 0.66).astype(int)

    return part


def graded(part, grade):
    colours = np.clip(grade(cooled(part)[..., :3].astype(float)), 0, 255)

    return np.concatenate([colours, part[..., 3:]], axis=2).astype(int)
