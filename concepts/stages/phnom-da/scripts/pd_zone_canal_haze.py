"""The windows nobody has lit on the far bank stand behind the same rain as their walls: none is a black hole."""
import numpy as np
from PIL import Image

from pd_back_water_canal import across_canal, openings_of
from pd_zone_canal_bank import HOUSES
from pd_zone_canal_windows import in_the_haze


def windows_hazed(layer):
    """The dark windows of the whole layer, once its colours are counted, so that no other of them moves."""
    pixels = np.array(layer)
    for name, (across, column, foot, _) in HOUSES.items():
        top = foot - across_canal(name, across, 0.2).height
        for left, over, right, under in openings_of(name, across):
            # the thatch house's last is no window but the shade in its eave's end
            if under - over > 5:
                in_the_haze(pixels, (column + left, top + over, column + right, top + under))

    return Image.fromarray(pixels)
