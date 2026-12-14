"""The pier's far bay at the game's own pixel (round-7 review, row 11): the painting's pale far boats
were in blocks three times the game's pixel. Their band of sea is laid again from its own rows,
the near dark boats kept as they are, and the far boats made from the near ones under half the size,
so their painted pixels come down to the game's, and hazed into the distance with a lamp lit on each.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from kr_cut import array, picture

# the rows and columns of the far boats' sea, in pier-far's own pixels
BAND = (112, 184, 0, 334)
# the near boats copied for the far ones: (left, top, right, bottom)
NEAR_BOATS = [(117, 163, 174, 192), (196, 147, 251, 176), (53, 155, 107, 184)]
# (template, foot column, foot row, turned, haze)
FAR_BOATS = [
    (0, 22, 146, False, 0.5), (1, 84, 134, True, 0.58), (2, 150, 128, False, 0.64),
    (0, 186, 144, True, 0.5), (1, 258, 134, False, 0.58), (2, 40, 126, True, 0.66),
]
SCALE = 0.5
LAMP = (255, 196, 110)


def sea_rows(values, keep):
    # each row of the band laid as its own sea: the row's middle tone dithered with its own shades
    top, bottom, left, right = BAND
    rng = np.random.default_rng(7)
    for y in range(top, bottom):
        row = values[y, left:right]
        free = row[~keep[y, left:right] & (row[:, 3] > 0), :3]
        if not len(free):
            continue
        middle = np.median(free, axis=0)
        for x in range(left, right):
            if not keep[y, x] and values[y, x, 3] > 0:
                values[y, x, :3] = middle + (rng.integers(-1, 2) * 3)


def far_boat(values, box, turned, haze, sea):
    # a near boat under half the size, its dark hull hazed toward the sea, its lamp a lit pixel
    left, top, right, bottom = box
    boat = values[top:bottom, left:right].copy()
    lamp = boat[..., 0] > boat[..., 1] + 50
    boat[..., 3] = np.where((boat[..., :3].mean(axis=2) < 96) | lamp, 255, 0)
    image = picture(boat)
    if turned:
        image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    size = (max(1, round(image.width * SCALE)), max(1, round(image.height * SCALE)))
    small = array(image.resize(size, Image.Resampling.NEAREST))
    solid = small[..., 3] > 0
    small[solid, :3] += (np.array(sea) - small[solid, :3]) * haze
    lit = np.argwhere(np.asarray(Image.fromarray(lamp).resize(size, Image.Resampling.BOX)))
    if not turned and len(lit):
        y, x = lit[0]
        small[y, x] = (*LAMP, 255)
    elif len(lit):
        y, x = lit[0]
        small[y, size[0] - 1 - x] = (*LAMP, 255)

    return picture(np.clip(small, 0, 255))


def fine_far_boats(image):
    values = array(image)
    lum = values[..., :3].mean(axis=2)
    dark = ndimage.binary_dilation((lum < 72) & (values[..., 3] > 0), iterations=2)
    lamps = ndimage.binary_dilation(values[..., 0] > values[..., 1] + 50, iterations=1)
    keep = dark | (lamps & ndimage.binary_dilation(dark, iterations=4))
    # the headland's rock and its reflection at the band's right end stay as painted
    keep[:, 270:] |= lum[:, 270:] < 100
    # and no speck of a far boat's old lamp or wake stays behind
    labels, count = ndimage.label(keep)
    sizes = ndimage.sum(keep, labels, range(1, count + 1))
    keep &= ~np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size < 12])
    templates = [values.copy() for _ in NEAR_BOATS]
    sea_rows(values, keep)
    out = picture(values)
    for index, foot_x, foot_y, turned, haze in FAR_BOATS:
        sea = values[foot_y, min(foot_x, BAND[3] - 1), :3]
        boat = far_boat(templates[index], NEAR_BOATS[index], turned, haze, sea)
        out.alpha_composite(boat, (foot_x - boat.width // 2, foot_y - boat.height))
    # the near boats stand in front of the far ones
    finished = array(out)
    finished[keep] = values[keep]

    return picture(finished)
