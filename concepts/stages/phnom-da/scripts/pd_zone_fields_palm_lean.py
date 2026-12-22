"""The sugar palm that was washed out from under and leans over the breach, its trunk a way across."""
import numpy as np
from PIL import Image

from pd_kit_fields import CLAY, GRASS
from pd_zone_fields_crown import HEART, crown
from pd_zone_fields_palms import BARK, rings
from pd_zone_fields_tools import bezier, blank, bodied, ringed
from pd_zone_fields_warm import skylit

ROOT = [(140, 120, 90), (108, 90, 68), (76, 62, 50), (56, 46, 38)]
# the roots torn out of the dike that hang under the trunk's foot, each its own way: start, bend, end, how
# thick; and what they still hold of it: a lump under the trunk's foot, a crumb far down a root
TORN = (((19, 99), (21, 109), (17, 119), 2), ((29, 98), (34, 107), (31, 116), 1.6))
CLODS = (((15, 106), 13, 11), ((32, 109), 5, 3))
# they hang in the trunk's own shade
SHADED = [(112, 92, 68), (90, 72, 54), (68, 54, 43), (52, 42, 35)]
# where the foot goes into the knoll: its first and last row in each of its first columns, torn and not cut
TAKEN_IN = ((97, 98), (96, 99), (96, 101), (94, 100), (93, 102), (93, 104), (91, 103), (91, 105), (89, 106), (90, 106), (88, 107), (89, 108), (87, 108))
# the turf that has closed over it: each blade's column, its foot row, how high it stands, how far its tip leans
TUFTS = ((0, 97, 4, -1), (1, 98, 6, 0), (2, 97, 8, -1), (3, 98, 5, 1), (4, 98, 7, 1), (5, 97, 4, 1), (6, 98, 5, 2), (7, 97, 3, 1),
         (14, 95, 4, -1), (15, 96, 6, -1), (16, 95, 7, 1), (17, 96, 4, 1), (18, 95, 5, 2))


def hung(size):
    """The torn roots with a few clods of the dike in them, no line round them but the clay's own shade."""
    out = blank(*size)
    for start, bend, end, thick in TORN:
        root = bodied(size, bezier(start, bend, end, 90), (thick + 1, 1), SHADED)
        out = np.where(root[..., 3:] > 0, root, out)
    for (x, y), wide, tall in CLODS:
        rough = np.random.default_rng(x)
        for row in range(tall):
            half = wide / 2 * (1 - (row / tall) ** 2.4) + rough.uniform(-1.2, 0.6)
            for column in range(round(x - half), round(x + half) + 1):
                tone = 4.0 - row * 0.4 - (column > x) * 0.8 + rough.uniform(-0.4, 0.4)
                out[y - tall // 2 + row, column] = (*CLAY[int(np.clip(round(tone), 1, 4))].astype(int), 255)

    return out


def trunk_line(root=(14, 90), level=41, last=122, climb=0.0069):
    """The middle of the leaning trunk. Its top is walked: level out of the dike as far as column
    `level`, then up ever steeper to the crown (the zone's own treads follow the same curve)."""
    across = np.linspace(root[0], last, 400)
    line = np.column_stack([across, root[1] - climb * np.clip(across - level, 0, None) ** 2])
    ahead = np.gradient(line, axis=0)
    ahead /= np.hypot(*ahead.T)[:, None]

    return line + np.column_stack([-ahead[:, 1], ahead[:, 0]]) * np.linspace(5, 3, len(line))[:, None]


# the roots that still hold the trunk to the dike: from its foot back into the bank and down its face
GRIP = (((30, 89), (18, 85), (4, 94), 3), ((31, 92), (20, 92), (5, 101), 3), ((33, 95), (23, 97), (12, 109), 2.6),
        ((36, 97), (30, 100), (24, 112), 2.2), ((28, 88), (15, 81), (6, 92), 2), ((40, 98), (39, 102), (34, 110), 1.6))


def gripping(pixels):
    """The trunk's foot goes over into its roots, thick where they leave it: no sawn end, and the earth
    they tore up is still between them."""
    for start, bend, end, thick in GRIP:
        path = bezier(start, bend, end, 90)
        root = bodied(pixels.shape[1::-1], path, (thick + 1.4, 1.2), ROOT)
        pixels = np.where(root[..., 3:] > 0, root, pixels)

    return pixels


def sunk(pixels):
    """The foot goes into the turf of the knoll: ragged where it was torn, its rim the dark of its own bark,
    and the grass grown over it."""
    for column, (first, last) in enumerate(TAKEN_IN):
        pixels[:first, column] = 0
        own = pixels[last + 1:last + 5, column]
        own[own[:, :3].max(-1) > 0] = 0
        for row in (first, last):
            if pixels[row, column, 3]:
                pixels[row, column, :3] = ROOT[3] if row == last else ROOT[2]
    for column, foot, tall, lean in TUFTS:
        for step in range(tall):
            tone = (1, 2, 2, 3, 3, 4, 4, 5)[step + 8 - tall if step > tall - 3 else step]
            across = max(0, column + round(lean * (step / tall) ** 2))
            pixels[foot - step, across] = (*GRASS[tone].astype(int), 255)

    return pixels


def leaning(sway=0):
    """Rooted on the left bank, out over the water to the right; its picture's lower left corner is
    where the trunk leaves the ground."""
    size = (162, 122)
    stem_line = trunk_line()
    ball = bodied(size, bezier((5, 94), (12, 99), (25, 94)), (12, 11), ROOT, lambda step, across: np.sin(step * 1.7) * 0.9)
    stem = bodied(size, stem_line, (10, 6), BARK, rings)
    pixels = ringed(np.where(stem[..., 3:] > 0, stem, ball), foot=False)[1:-1, 1:-1]
    # round the roots the line is their own dark, not ink
    rooted = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < 30)
    rooted[:, 34:] = rooted[:92] = False
    pixels[rooted, :3] = ROOT[3]
    pixels = sunk(gripping(np.where(pixels[..., 3:] > 0, pixels, hung(size))))
    canvas = Image.fromarray(pixels)
    canvas.alpha_composite(crown(sway), (round(stem_line[-1][0]) - HEART[0], round(stem_line[-1][1]) - HEART[1] - 2))

    return canvas


def in_the_day(sway=0):
    """Lit by the break in the sky, but for its foot, which is in the ground and has no pale edge."""
    whole = leaning(sway)
    lit = skylit(whole, 0.36)
    foot = (0, 84, len(TAKEN_IN) + 6, whole.height)
    lit.paste(whole.crop(foot), foot[:2])

    return lit
