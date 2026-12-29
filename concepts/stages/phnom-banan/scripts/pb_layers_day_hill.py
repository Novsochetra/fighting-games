"""The hill of the five towers over the river. It is far off all along the Riverbank and comes nearer
over the bridge: thirteen pictures, each the painting taken a little larger, one after another."""
from pb_layers_day_kit import Image, aired, art, mirrored, np, ramp, tapered, without_plum
from pb_layers_day_shore import woods
from pb_layers_day_water import HORIZON, RIVER, Afloat

BLUE = '#8fb7c0'
WATER = ramp(RIVER)
PLATE = 470

# the hill's widths, the first the Riverbank's own
WIDTHS = (108, 115, 122, 130, 138, 147, 156, 166, 176, 187, 198, 210, 222)
# where its middle tower stands on the plate's columns, and its foot's row, far off and at last
TOWER = (343, 384)
FOOT = (HORIZON + 3, 149)
HAZE = (0.42, 0.1)
MIDDLE_TOWER = 0.69


def between(ends, near):
    return ends[0] + (ends[1] - ends[0]) * near


def peak(width, share):
    return aired(without_plum(art('hill-mid', width)), BLUE, share, 32)


def low_woods(tall, wide=190):
    """A long low wood of round crowns, both its ends running out into the water."""
    band = np.asarray(woods())
    rows = ((np.arange(tall) + 0.5) * band.shape[0] / tall).astype(int)
    columns = ((np.arange(wide) + 0.5) * band.shape[1] / wide).astype(int)

    return tapered(Image.fromarray(band[np.ix_(rows, columns)], 'RGBA'), wide // 3, wide // 4)


def hill(step=0):
    """The hill on its place under the sky, woods about its foot, its image in the river."""
    width = WIDTHS[step]
    near = (width - WIDTHS[0]) / (WIDTHS[-1] - WIDTHS[0])
    foot, tower, share = round(between(FOOT, near)), round(between(TOWER, near)), between(HAZE, near)
    river = Afloat(PLATE, WATER, seed=6)

    skirt = aired(low_woods(round(12 + 13 * near)), BLUE, share + 0.12, 16)
    left = tower - round(width * MIDDLE_TOWER)
    river.add(skirt, left - 34, foot, 0.5, foamy=near > 0.5, deep=round(8 + 14 * near))
    river.add(mirrored(skirt), tower + round(width * 0.04), foot, 0.5, foamy=near > 0.5, deep=round(8 + 14 * near))
    river.add(peak(width, share), left, foot - 1, 0.42, foamy=False, deep=round(40 + 20 * near))

    return river.painted(40)
