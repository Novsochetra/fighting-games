"""The far wall of the emptied pool, from `o-emptied`: over the old water line its bricks lie in the air behind
the bridge, under it they are still wet, a dark red-brown with the moss of the line running down over them. The
line itself steps from stone to stone, as each has sunk a little otherwise.
"""
import numpy as np
from PIL import Image, ImageDraw

from np_fit import folded
from np_layers_temple_kit import image, light_of, pixels
from np_pools_paint import art, far_off, stonework

# the air over the water, which the far side stands in: raiders are fought before it
MIST = (146, 160, 134)
# the painting's columns from here on, the row its floor begins on, and the wet courses that go down to the bed
# instead, as that floor was painted from above
FIRST, LAST, FLOOR, WET = 218, 462, 143, (130, 143)
# what fell off its pier: the corners of the heap and of a stone before it
RUBBLE = [[(389, 151), (391, 146), (396, 141), (405, 140), (407, 135), (418, 134), (421, 130), (427, 130), (427, 155), (402, 155), (396, 153)],
          [(375, 145), (381, 141), (388, 143), (389, 149), (380, 150), (375, 148)]]
# a window the painter left open in the far wall, and the brick of its own row that closes it
WINDOW, BRICK = (398, 104), (384, 104, 396, 117)
# the water line's first row in the painting, how far down its moss hangs, and how many rows lower it lies on
# each stone, `(last column, rows)`
LINE, MOSS, SINKS = 119, 17, ((240, 0), (258, 2), (284, 1), (316, 3), (340, 1), (386, 2), (411, 0))
# the pier at the right, which the painter kept dry
PIER = 429
# from the wet wall's joints to its lit corners, by the painter's own light; and what is moss on it
DAMP = ((0, (49, 44, 40)), (27, (57, 49, 43)), (33, (67, 55, 46)), (39, (77, 61, 50)), (47, (88, 69, 55)), (60, (102, 80, 61)))
GROWN = ((58, (92, 84, 52)), (90, (112, 102, 60)), (130, (134, 122, 74)), (170, (154, 142, 92)))
AIR, WET_AIR = 0.4, 0.1


def in_steps(whole):
    """The water line and its moss, so many rows lower on each stone as it has sunk."""
    values, out = pixels(whole), pixels(whole)
    first = FIRST - 60
    for last, rows in SINKS:
        band = slice(LINE, LINE + MOSS)
        out[band, first:last] = values[LINE - rows:LINE + MOSS - rows, first:last]
        first = last

    return image(out)


def on_steps(light, steps):
    out = np.zeros((*light.shape, 3))
    out[:] = steps[0][1]
    for level, tone in steps:
        out[light >= level] = tone

    return out


def wet(piece):
    """The painter's dark courses in the pools' own wet brick, each pixel as light as it was."""
    values = pixels(piece)
    rgb = values[..., :3].astype(float)
    light = light_of(rgb)
    moss = (rgb[..., 1] > rgb[..., 2] * 1.35) & (rgb[..., 0] < rgb[..., 1] * 1.75) & (light > 58)
    values[..., :3] = np.where(moss[..., None], on_steps(light, GROWN), on_steps(light, DAMP))

    return image(values)


def under_the_line(width, height, top):
    """Where the wall is wet: a mask of its rows under the line, up to the pier."""
    out = np.zeros((height, width), bool)
    first = 0
    for last, rows in (*SINKS, (PIER, 1)):
        out[LINE + rows - top:, first:last - FIRST] = True
        first = last - FIRST

    out[FLOOR - top:] = True

    return out


def rubble(whole, tall):
    mask = Image.new('L', whole.size)
    for corners in RUBBLE:
        ImageDraw.Draw(mask).polygon(corners, fill=255)

    return Image.composite(whole, Image.new('RGBA', whole.size), mask).crop((FIRST, 0, LAST, tall))


def emptied_wall():
    whole = art('o-emptied', 470, 40).copy()
    whole.paste(whole.crop(BRICK), WINDOW)
    heap = rubble(whole, FLOOR + WET[1] - WET[0])
    whole = in_steps(whole)
    out = Image.new('RGBA', heap.size)
    out.alpha_composite(whole.crop((FIRST, 0, LAST, FLOOR)))
    for first, left, wide in ((FIRST - 40, 0, 172), (FIRST + 40, 172, out.width - 172)):
        out.alpha_composite(whole.crop((first, WET[0], first + wide, WET[1])), (left, FLOOR))

    top = out.getbbox()[1]
    wall, fallen = (part.crop((0, top, out.width, out.height)) for part in (out, heap))
    dry, damp = pixels(far_off(stonework(wall), AIR, 28, MIST)), pixels(far_off(wet(wall), WET_AIR, 16, MIST))
    below = under_the_line(*wall.size, top)
    dry[below] = damp[below]
    joined = image(dry)
    joined.alpha_composite(far_off(stonework(fallen), 0.3, 20, MIST))

    return folded(joined, 40)
