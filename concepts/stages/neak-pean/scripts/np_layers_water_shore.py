"""The far shore on a plate and its image in the still water under it, and the row each zone's horizon
stands on.
"""
import numpy as np

from np_art import painting
from np_layers_water_kit import LIGHT, mix, rgb

GALLOP_HORIZON = 96
CAUSEWAY_HORIZON = 92


def pixels_of(name, width):
    return np.asarray(painting(name, width=width, keyed=False).convert('RGB')).astype(float)


def reflected_rows(plate, horizon, rows, share=0.45):
    """The far shore's trees again, upside down in the still water just under them."""
    for down in range(rows):
        row, source = horizon + down, plate[horizon - 1 - down]
        sky = plate[horizon - rows - 4]
        dark = (source @ LIGHT) < (sky @ LIGHT) - 12
        if down % 3 != 2:
            plate[row, dark] = mix(source[dark], plate[row, dark], share + 0.08 * down)


def far_shore(plate, horizon, spans, tones):
    """Stretches of the painted far treeline on the horizon, in the air's two pale tones."""
    sky = pixels_of('sky-edge', 440)[115:137]
    light = sky @ LIGHT
    trees = light < np.median(light[:6]) - 13
    dark = light < np.median(light[:6]) - 42

    for at, start, wide in spans:
        for x in range(wide):
            share = min(1.0, x / 26, (wide - x) / 26)
            keep = int(3 + 19 * share)
            column = trees[22 - keep:, start + x]
            rows = plate[horizon - keep:horizon, at + x]
            rows[column] = rgb(tones[1])
            rows[dark[22 - keep:, start + x]] = rgb(tones[0])
            plate[horizon - 1 - int(2 * share):horizon, at + x] = rgb(tones[0])
