"""The colours of the bamboo bridge and what its kit and its trestles both do with poles."""
import numpy as np

from pb_kit_day_tones import paint, ramp, stacked

GOLD = ramp('#2c2a1f', '#573f20', '#82602a', '#ab8136', '#cda148', '#e6bf63', '#f5da8c', '#fff1c0')
POLE = ramp('#232e29', '#3a2d20', '#573f27', '#765733', '#957142', '#b28d57', '#ccaa74', '#e4ca9a')
CORD = ramp('#271f17', '#3b2a1c', '#543b25', '#72522f', '#936e41', '#b38d59', '#cdac7a', '#e2caa0')
DEEP = ramp('#1d3734', '#233f3a', '#2b4840', '#345145', '#3f5b4a', '#4c6650', '#5b7257', '#6c7f60')
WEED = ramp('#1d342d', '#2a432f', '#3e5535', '#58683b', '#777d45', '#969351', '#b5ab63', '#d2c67e')
WET = ramp('#162d2c', '#1f3935', '#2b463b', '#3c5340', '#526145', '#6a6f4b', '#858054', '#a29665')
FAR = ramp('#34504a', '#3f5b50', '#4c6856', '#5b755e', '#6d8468', '#829474', '#98a581', '#afb691')
RAMPS = (GOLD, POLE, CORD, DEEP, WEED, WET, FAR)
WATER = 196


def drawn(sheet):
    return stacked(*(paint(np.where(sheet['kind'] == i, sheet['tones'], np.nan), colours) for i, colours in enumerate(RAMPS)))


def soaked(sheet, base, last=None):
    """What of the poles is wet: a dark damp foot over the water, green under it, down to the row `last`.
    `base` is the world's row the sheet begins at."""
    rows, columns = np.nonzero(~np.isnan(sheet['tones']))
    lines = WATER - base - 7 + (np.sin(np.arange(sheet['tones'].shape[1]) * 0.9) * 1.6).round()
    wet = (rows > lines[columns]) & (rows < (last or len(sheet['tones'])))
    rows, columns = rows[wet], columns[wet]
    dark = np.where(sheet['kind'][rows, columns] == 3, 0.4, 0.9)
    sheet['tones'][rows, columns] = np.maximum(0, sheet['tones'][rows, columns] - dark)
    sheet['kind'][rows, columns] = 5
