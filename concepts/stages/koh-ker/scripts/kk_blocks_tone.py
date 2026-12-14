"""A twin block sheet toned to the first: two seeds of one prompt come out lighter or darker, and
mixed as painted their cells checker the ground (`kk_blocks.py`).
"""
import numpy as np
from PIL import Image

from kk_blocks_pieces import onto
from kk_cut import array, picture

# past this a seed was painted in another light, not just a shade off: toning it would wash it out
MOST_GAIN = (0.6, 1.6)


def mean_colour(cell):
    values = array(cell)

    return values[values[..., 3] > 0][:, :3].mean(axis=0)


def toned(cell, gain):
    return picture(array(cell) * np.append(gain, 1))


def each_cell(parts, change):
    if isinstance(parts, Image.Image):
        return change(parts)

    if isinstance(parts, list):
        return [each_cell(part, change) for part in parts]

    if isinstance(parts, dict):
        return {name: each_cell(part, change) for name, part in parts.items()}

    return parts


# the block's middle cell is plain fill on every sheet, so its colour is the sheet's tone; a twin is
# toned on its own colours and moved onto the first's after, as moved first its darker stone would
# land on the first's outline
def matched(sheets, palette):
    reference = mean_colour(sheets[0]['block'][1][1])
    gains = [np.clip(reference / mean_colour(part['block'][1][1]), *MOST_GAIN) for part in sheets[1:]]

    return [sheets[0], *(each_cell(part, lambda cell, gain=gain: onto(toned(cell, gain), palette))
                         for part, gain in zip(sheets[1:], gains))]
