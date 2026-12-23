"""The line the court's own ground ends on, over the shaft: whatever of it the row cut through goes on under that, a block,
the foot of a fallen pillar, the drum of a longer one, and smaller stones of the same blue lie under them, darker the deeper.
None of it is over the line, where the court's own picture is all there is once he has stepped off.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_seam.py

`ride/hoist-seam`, on the shaft's columns from `LEFT` and its rows from the line down.
"""
import numpy as np
from PIL import Image, ImageDraw

from bm_art import save
from bm_kit_matter import noise, ramp
from bm_pieces import onto, palette_of
from bm_props_lines import grow
from bm_props_matter import blank
from bm_scene_hoist_ground import COURT, SHADE, ground, toward_court
from bm_scene_hoist_light import grid, unplummed

LEFT, WIDE, TALL = 318, 302, 38
# rows over the line that are painted and thrown away, so nothing is lit along it
OVER = 8
ROOT = ramp('#141f26', '#3a3a35', '#625a48', '#8d8064')
MOSS = ramp('#2c4a3a', '#4d6b48', '#7f9560')
# the game lays that ground three courses deep, from here on
COURSES, MOUTH_ENDS = 34, 356
COLOURS = 160
# how much of the shade every so many rows down adds
DEEPER, EVERY = 0.15, 8

# what the court's ground ends in over the shaft's mouth, stone by stone: some stand out into it, some fall short of it, and
# each shows the mouth its end, that no light comes to
ENDS = (
    (((335, 15), (346, 12), (357, 15), (359, 25), (350, 31), (338, 28)), 0.36, None), (((343, 6), (357, 5), (362, 13), (354, 19), (344, 17)), 0.4, None),
    (((329, -6), (361, -6), (365, 3), (358, 10), (345, 11), (331, 7)), 0.44, None), (((331, 9), (338, 8), (341, 13), (337, 17), (331, 15)), 0.42, None),
    (((325, 1), (330, 0), (331, 5), (326, 6)), 0.4, None), (((341, 30), (347, 29), (349, 34), (343, 36)), 0.36, None),
)
# how deep that end is seen
SIDE = 4
# (its corners, how light it is, the way its flutes run or none): the farthest back first
STONES = (
    (((362, 6), (376, 4), (381, 14), (372, 23), (361, 17)), 0.38, None), (((408, 8), (424, 6), (429, 15), (419, 23), (407, 19)), 0.4, None),
    (((484, 9), (500, 7), (506, 17), (497, 26), (485, 22)), 0.38, None), (((556, 8), (577, 9), (578, 17), (565, 21), (554, 16)), 0.38, None),
    (((590, 7), (604, 5), (610, 16), (600, 24), (588, 17)), 0.36, None),
    (((502, 0), (526, -1), (529, 9), (517, 15), (505, 12)), 0.36, None), (((400, -4), (422, -4), (424, 6), (414, 12), (404, 9)), 0.5, None),
    (((547, -3), (581, -3), (583, 6), (568, 12), (550, 9)), 0.42, None), (((576, -3), (608, -3), (610, 5), (595, 9), (579, 7)), 0.48, None),
    (((357, -5), (371, -5), (369, 3), (363, 5)), 0.5, None),
    (((421, -6), (444, -6), (443, 8), (434, 12), (422, 9)), 0.4, None), (((525, -6), (547, -6), (549, 5), (539, 10), (527, 7)), 0.44, None),
    (((602, -6), (621, -6), (621, 9), (611, 12), (603, 8)), 0.42, None),
    (((377, -6), (398, -6), (412, 8), (409, 17), (398, 20), (390, 12)), 0.42, (1, 1.05)),
    (((459, -6), (514, -6), (480, 12), (456, 24), (444, 25), (437, 15), (441, 4)), 0.46, (2, -1)),
)
# where the long one broke: its middle, half as wide and as tall as it is seen
END = (447, 14), (8, 11)
# (their points, how thick)
ROOTS = (
    (((519, -6), (509, 4), (497, 7), (493, 18), (490, 30)), (2.6, 1)), (((420, -4), (423, 8), (419, 17), (424, 29)), (2.4, 1)), (((371, -4), (374, 6), (370, 16), (373, 25)), (2, 1)),
    (((585, 2), (583, 12), (587, 22), (584, 33)), (2.2, 1)),
    # over the end of the ground and down into the mouth
    (((352, -6), (344, 2), (334, 6), (327, 15), (329, 26), (324, 36)), (3, 1)), (((360, 8), (350, 14), (339, 21), (334, 33)), (2.2, 1)),
)


def inside(corners):
    mask = Image.new('1', (WIDE, TALL + OVER))
    ImageDraw.Draw(mask).polygon([(x - LEFT, y + OVER) for x, y in corners], fill=1)

    return np.asarray(mask)


def cut(stone, base, flutes, seed):
    """How light one is: along its top and its left end the evening, its foot and its right in the shade, tool marks on its
    face, or the flutes of a pillar."""
    y, x = np.indices(stone.shape).astype(float)
    size = stone.shape[::-1]
    light = base + 0.05 * np.sign(noise(size, (9, 3), seed)) + 0.06 * (noise(size, (5, 1), seed + 1) > 0.75)
    if flutes:
        across = (x * flutes[1] - y * flutes[0]) / np.hypot(*flutes)
        light += np.choose(np.floor(across + 0.35 * noise(size, (7, 5), seed + 2)).astype(int) % 5, (0.16, 0.06, 0, -0.12, 0))

    top, end = stone & ~np.roll(stone, 1, 0), stone & ~np.roll(stone, 1, 1)
    foot = stone & ~(np.roll(stone, -1, 0) & np.roll(stone, -1, 1))
    light = np.where(np.roll(foot, -1, 0) | np.roll(foot, -1, 1), light - 0.12, light)
    light = np.where(end | np.roll(top, 1, 0), light + 0.12, light)
    light = np.where(top, light + 0.26, light)

    return np.where(foot, 0.14, light)


def turned_away(light, stone):
    """Its end toward the mouth in the shade, and the worn edge between that and its face."""
    side = stone & ~np.roll(stone, SIDE, 1)
    edge = stone & ~side & ~np.roll(stone, SIDE + 1, 1)

    return np.where(side & (light > 0.15), 0.24, np.where(edge & (light > 0.15), light + 0.16, light))


def ended(light):
    """The face the long one broke at, with the ring its mason turned."""
    (x0, y0), (wide, tall) = END
    y, x = np.indices(light.shape).astype(float)
    far = np.hypot((x + LEFT - x0) / wide, (y - OVER - y0) / tall)
    face = np.select([far < 0.3, far < 0.45, far < 0.72, far < 0.86], [0.24, 0.5, 0.4, 0.58], np.nan)

    return np.where(np.isnan(face) | np.isnan(light), light, face)


def seam():
    light, tops = np.full((TALL + OVER, WIDE), np.nan), np.zeros((TALL + OVER, WIDE), bool)
    for i, (corners, base, flutes) in enumerate((*STONES, *ENDS)):
        stone = inside(corners)
        round_it = np.logical_or.reduce([np.roll(stone, way, (0, 1)) for way in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 1), (1, 1))])
        face = cut(stone, base, flutes, 31 + 7 * i)
        face = turned_away(face, stone) if i >= len(STONES) else face
        light = np.where(stone, face, np.where(round_it, 0, light))
        tops = (tops & ~stone & ~round_it) | (stone & ~np.roll(stone, 1, 0))

    light = ended(light)
    # what is rolled over the right end comes back at the left one
    light[:, :3] = np.nan
    solid = ~np.isnan(light)
    steps = (np.nan_to_num(light) * (len(COURT) - 1)).round().astype(int).clip(0, len(COURT) - 1)
    out = COURT[steps]
    out = mossed(out, tops)
    out, solid = rooted(out, solid)

    y = np.indices(solid.shape)[0] - OVER
    deep = np.floor(np.clip(y, 0, None) / EVERY + grid(*solid.shape) * 0.7) * DEEPER
    out = out * (1 - deep[..., None]) + SHADE * 0.62 * deep[..., None]
    pixels = np.dstack([unplummed(out).round().clip(0, 255), np.where(solid, 255, 0)]).astype(np.uint8)
    pixels[~solid] = 0
    image = between()
    image.alpha_composite(Image.fromarray(pixels[OVER:]))

    return onto(image, palette_of([image], COLOURS))


def between():
    """The kit's own ground that is seen between them, as far down as the rim's stones begin."""
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    own = toward_court(ground(0, TALL), 0)[:, LEFT:LEFT + WIDE].round()
    from_mouth = MOUTH_ENDS - LEFT
    out[:COURSES, from_mouth:, :3], out[:COURSES, from_mouth:, 3] = own[:COURSES, from_mouth:], 255

    return Image.fromarray(out)


def mossed(out, tops):
    grows = noise((WIDE, TALL + OVER), (13, 9), 77)
    for down, least, ink in ((0, 0.3, 2), (1, 0.6, 1)):
        out = np.where((np.roll(tops, down, 0) & (grows > least))[..., None], MOSS[ink], out)

    return out


def rooted(out, solid):
    roots = blank(WIDE, TALL + OVER)
    for i, (points, thick) in enumerate(ROOTS):
        grow(roots, [(x - LEFT, y + OVER) for x, y in points], thick, 60 + i, base=0.6)

    mine = ~np.isnan(roots.light)
    steps = (np.nan_to_num(roots.light) * (len(ROOT) - 1)).round().astype(int).clip(0, len(ROOT) - 1)

    return np.where(mine[..., None], ROOT[steps], out), solid | mine


if __name__ == '__main__':
    print(save(seam(), 'backdrops/beng-mealea/ride/hoist-seam.png', most=400, soft=True))
