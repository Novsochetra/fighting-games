"""The gallery the raiders broke into half a man's height under the court: a hole through the shaft's wall, propped
with two baulks and a head-tree, their lamp on its sill, and in it the flooded gallery that runs on under the
court to the hole below the gate (bm_scene_sanctuary_crypt.py), with the same night in its water."""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_inks import CLAY, IRON, MOSS, OUTLINE, ROPE, STONE, WATER, in_light
from bm_kit_heap_light import patchy
from bm_kit_matter import paint
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_crypt import DEEP
from bm_scene_sanctuary_hoist import SLATED
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_trees import BARK, inside

# the part of the painted shaft it is (bm-shaft-heap), and the rows left out of its props' middles
LEFT, FIRST, LAST, SPARE = 27, 204, 267, range(230, 238)
WIDE = 96
STONES = ((22, 0.2), (44, 1.0), (66, 1.7), (92, 2.4), (118, 3.1), (146, 3.9), (180, 4.7))
WOOD = ((40, 0.4), (80, 1.4), (110, 2.3), (140, 3.2), (170, 4.1), (205, 5))
ROOTS = ((60, 0.8), (110, 1.8), (160, 2.8), (200, 3.7))
# what one sees through it: the corners of the opening, in the picture's own columns and rows
OPENING = ((35, 19), (63, 19), (66, 30), (69, 47), (28, 47), (32, 32))
WATER_AT = 38


def painted():
    whole = np.asarray(snapped('shaft-heap', keyed=False).convert('RGBA')).copy()
    keep = [row for row in range(FIRST, LAST) if row not in SPARE]

    return whole[keep][:, LEFT:LEFT + WIDE]


def beam():
    """The baulk across the shaft right over the hole: it holds the end of the court's floor up."""
    whole = np.asarray(snapped('shaft-heap', keyed=False).convert('RGBA'))[193:FIRST, LEFT:LEFT + WIDE]

    return Image.fromarray(np.dstack([in_inks(whole, 0.6), np.full(whole.shape[:2], 255)]).astype(np.uint8))


def in_inks(pixels, darker):
    """The painting's slate, timber, roots, moss and clay, each on the hour's own ramp of it."""
    rgb = pixels[..., :3].astype(float)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    light = rgb @ WEIGHTS
    steps = lambda of: np.clip((np.interp(light, *zip(*of)) - darker).round().astype(int), 0, 6)
    wood = (red > blue + 46) & (red > green + 22)
    root = ~wood & (red > blue + 14) & (light > 96) & (red > green - 4)
    moss = ~wood & ~root & (green > blue + 10)
    out = np.where((light < 26)[..., None], np.array(OUTLINE['heap'], float), STONE['heap'][steps(STONES)])
    odd = patchy(light.shape[::-1], (20, 12), 12) > 0.5
    out = np.where((odd & (light >= 26))[..., None], BLUES[steps(STONES)], out)
    out = np.where(moss[..., None], MOSS['heap'][np.clip(steps(STONES) - 1, 0, 4)], out)
    out = np.where(root[..., None], BARK[steps(ROOTS)], out)

    return np.where(wood[..., None], SLATED[steps(WOOD)], out)


def gallery(width, height):
    """Corbels and two pillars, black against where it opens to the night far in, and all of it upside down in
    the water."""
    y, x = np.mgrid[:height, :width].astype(float)
    near = np.hypot((x - 54) / 19, (y - 33) / 15) + patchy((width, height), (6, 4), 3) * 0.08
    tones = np.floor(np.interp(near, (0, 0.4, 0.8, 1.25, 1.8), (5.4, 4.4, 3.2, 2, 1)) * 1.5) / 1.5
    # the vault comes in from both sides, a course at a time
    for i, reach in enumerate((13, 9, 6, 4)):
        course = (y >= 19 + i * 3) & (y < 22 + i * 3)
        tones[course & ((x < 34 + reach) | (x > 65 - reach + 4))] = 0.6 + (y[course & ((x < 34 + reach) | (x > 65 - reach + 4))] % 3 == 2) * 0.9

    for first, wide, tone in ((43, 4, 1.3), (60, 3, 2.1)):
        mine = (x >= first) & (x < first + wide)
        tones[mine] = tone + (x[mine] == first + wide - 1) * 1.2
        tones[(x >= first - 1) & (x < first + wide + 1) & ((y == 24) | (y == 25))] = tone + 0.8

    out = paint(tones, DEEP)
    wet = y >= WATER_AT
    back = np.clip(2 * WATER_AT - y - 1, 0, height - 1).astype(int)
    across = np.clip(x + (y % 3 == 0) * 2 - (y % 4 == 1), 0, width - 1).astype(int)
    out[wet] = paint(np.clip(tones[back, across] * 0.95 - 0.5, 0, 6), WATER['blue'])[wet]
    out[(y == WATER_AT) & (patchy((width, height), (5, 2), 8) > -0.3), :3] = WATER['blue'][5]

    return out


def without_flame(pixels, out):
    """The painted lamp keeps its bowl, in clay the hour has cooled: its flame burns in the zone's air."""
    red, green, blue = np.moveaxis(pixels[..., :3].astype(int), -1, 0)
    rows, columns = np.mgrid[:len(pixels), :WIDE]
    here = (rows >= 34) & (rows <= 48) & (columns >= 55) & (columns <= 68)
    warm = here & (red > blue + 30)
    bowl = warm & (rows >= 42)
    clay = in_light(CLAY, 'heap')
    out[bowl, :3] = clay[np.clip(np.interp(pixels[..., :3] @ WEIGHTS, (50, 90, 130, 180), (0, 1.4, 2.6, 4)).round().astype(int), 0, 5)][bowl]

    return warm & ~bowl


def adit(darker=0.0):
    """96 columns wide, the course over its head-tree first and the sill last."""
    pixels = painted()
    out = np.dstack([in_inks(pixels, darker), np.full(pixels.shape[:2], 255)])
    height = len(pixels)
    seen = inside((WIDE, height), OPENING) & (pixels[..., :3] @ WEIGHTS < 30)
    out[seen] = gallery(WIDE, height)[seen]
    flame = without_flame(pixels, out)
    out[flame] = gallery(WIDE, height)[flame]

    return Image.fromarray(out.astype(np.uint8))


# a raider's basket with his chisels in it, and his line hung over the end of the head-tree. o the line, 1 to 5
# cane or rope from shade to light, a and b iron
BASKET = (
    '...ob....ob....',
    '..oa.oo..oa.o4o',
    '..oa.o3o.oa.o3o',
    '..o4oo2ooo3oo2o',
    '.oooooooooooooo',
    'o55555444443332o',
    'oooooooooooooooo',
    '.o444o333o333o2o',
    '.o444o333o222o1o',
    '.ooo333o333o22o.',
    '.o3o333o222o21o.',
    '..o333o333o222o.',
    '..oooooooooooo..',
)
COIL = (
    '.ooooooo.',
    'o5544332o',
    'o5544322o',
    'o4o4o3o2o',
    'o4o4o3o2o',
    'o5o4o3o3o',
    'o4o3o3o2o',
    'o4o4o2o2o',
    'o4o4o3o2o',
    'o3o4o3o2o',
    'o4o34o3o.',
    'o4oooo2o.',
    '.o43322o.',
    '..ooooo..',
)


def drawn(rows, colours):
    out = np.zeros((len(rows), max(map(len, rows)), 4), np.uint8)
    iron = dict(zip('ab', in_light(IRON, 'heap')[[3, 5]]))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key != '.':
                ink = OUTLINE['heap'] if key == 'o' else iron[key] if key in iron else colours[int(key)]
                out[y, x] = (*np.array(ink).astype(int), 255)

    return Image.fromarray(out)


def in_use():
    """The adit with what the raiders left at it."""
    out = adit()
    out.alpha_composite(drawn(COIL, in_light(ROPE, 'heap') * 0.8), (63, 7))
    out.alpha_composite(drawn(BASKET, in_light(ROPE, 'heap') * 0.72), (12, 37))

    return out
