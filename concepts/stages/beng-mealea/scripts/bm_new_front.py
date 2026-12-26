"""What stands in front on a finished screen: ChatGPT's own cut of it, in the colours of the whole picture."""
import numpy as np
from scipy import ndimage

from bm_new_sheet import keyed, picture


def unblushed(part):
    # the key still tints the outermost pixels: they take the colour of the nearest one that is not
    solid = part[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(solid, np.ones((3, 3)), iterations=2, border_value=1)
    red, green, blue = (part[..., i] for i in range(3))
    # and no stone, wood or leaf there is bluer than it is green
    pink = (edge & (red > green + 12) & (blue > green * 0.8)) | (solid & (red > green) & (blue > green + 4))
    nearest = ndimage.distance_transform_edt(~solid | pink, return_indices=True)[1]
    clean = part.copy()
    clean[pink] = part[tuple(axis[pink] for axis in nearest)]

    return clean


def as_finished(part, whole):
    # a cut comes out a little lighter than the picture it was cut from: the pixels both share say by how much
    inside = ndimage.binary_erosion(part[..., 3] > 0, iterations=2)
    alike = inside & (np.abs(part[..., :3] - whole).sum(axis=2) < 90)
    part = part.copy()
    for i in range(3):
        slope, rise = np.polyfit(part[alike][:, i], whole[alike][:, i], 1)
        part[..., i] = np.where(part[..., 3] > 0, np.clip(part[..., i] * slope + rise, 0, 255), 0)

    return part


def front(name):
    return as_finished(unblushed(keyed(f'{name}-front')), picture(f'{name}-a'))
