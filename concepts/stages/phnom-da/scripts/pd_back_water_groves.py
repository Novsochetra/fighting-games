"""The three groves the water zones change behind: each stands on the middle of the road between two
zones, whole from the picture's top to its foot along column `CUT`, where one scene ends and the next
begins."""
import numpy as np
from PIL import ImageOps

from pd_art import graded
from pd_back_water_fields import SILTED
from pd_back_water_kit import aired, few_colours, picture_of, pixels_of
from pd_back_water_land import bank, blank, stood
from pd_back_water_lookout import lookout_tree
from pd_back_water_pieces import thing
from pd_dress_hill_lift import without_strays
from pd_zone_canal_banyan import sky_holes

WIDTH = 320
CUT = 160
SHADE = (22, 38, 36)
# the darkest a grove goes, or the underside of a crown is a hole in the scene
DEEPEST = (17, 29, 33)

# name, across, column, foot row, how deep in the grove's own shade, turned round, how much of it
# from the top is shown: what grows behind is only a crown. The farthest first
LEVEE = [
    ('bamboo', 88, 122, 104, 0.52, True, 0.74), ('bamboo', 84, 102, 134, 0.44, False, 0.74),
    ('bamboo', 88, 148, 134, 0.38, False, 0.74), ('palms-b', 65, 204, 184, 0.14, False, 1),
    ('bamboo', 88, 128, 176, 0.3, True, 1), ('bamboo', 92, 119, 185, 0.1, False, 1),
    ('banana-c', 60, 66, 185, 0.1, False, 1), ('banana-a', 58, 188, 186, 0.06, False, 1),
]
LANDING = [
    ('coconuts', 104, 26, 172, 0.3, False, 1), ('bamboo', 88, 122, 112, 0.5, True, 0.74),
    ('tree', 150, 158, 168, 0.4, True, 1), ('tree', 236, 52, 190, 0.22, False, 1),
    ('banana-b', 58, 214, 187, 0.08, False, 1), ('papaya', 46, 86, 188, 0.12, False, 1),
]
BRIDGE = [
    ('bamboo', 92, 118, 150, 0.5, False, 0.8), ('tree', 122, 194, 182, 0.42, False, 1),
    ('coconuts', 96, 2, 186, 0.3, True, 1), ('lookout', 268, 10, 204, 0.18, False, 1),
    ('arecas', 64, 232, 202, 0.12, True, 1),
]


def grove(layout, weather, foot, ground=None):
    """`weather` is the zone's light and how much colour it leaves, `foot` the grove's waterline."""
    grown = []
    for name, across, x, row, shade, turned, shown in layout:
        whole = lookout_tree() if name == 'lookout' else thing(name, across)
        plant = lifted(aired(graded(without_strays(whole), *weather), SHADE, shade))
        plant = ImageOps.mirror(plant) if turned else plant
        crown = crown_of(plant, shown)
        grown.append((crown, x, row - plant.height + crown.height))

    if layout is LEVEE:
        grown.insert(-3, (thicket(foot), CUT - 12, foot - 6))

    if ground:
        grown.append((graded(ground, *weather), (WIDTH - ground.width) // 2, foot))

    layer = blank(WIDTH)
    stood(layer, grown, foot, SILTED, 26, 0.5)

    return few_colours(layer, 56)


def lifted(plant):
    pixels = pixels_of(plant).copy()
    leaves = pixels[..., 3] > 0
    pixels[leaves, :3] = np.maximum(pixels[leaves, :3], DEEPEST)

    return picture_of(pixels)


def crown_of(plant, shown):
    """The plant's upper part, its lower edge ragged as leaves are."""
    if shown == 1:
        return plant

    pixels = pixels_of(plant)[:round(plant.height * shown)]
    chance = np.random.default_rng(plant.width)
    lost = np.repeat(chance.integers(0, 12, plant.width // 2 + 1), 2)[:plant.width]
    lost = lost + chance.integers(0, 3, plant.width)
    pixels[np.arange(len(pixels))[:, None] >= len(pixels) - lost] = 0

    return picture_of(pixels)


def thicket(foot):
    """The dark between the canes, so no daylight falls through where the scenes meet."""
    chance = np.random.default_rng(foot)
    tall = foot - 6 - 110
    tone = np.array([(20, 34, 32), (28, 46, 40), (40, 62, 48)])
    columns = tone[chance.choice(3, 24, p=[0.45, 0.35, 0.2])]
    out = np.repeat(columns[None], tall, 0)

    return picture_of(np.dstack([out, np.full((tall, 24), 255)]))


def grove_levee():
    return grove(LEVEE, ((0.86, 0.9, 0.86), 0.86), 190, bank(250, 9, 392, 30, 61))


def grove_landing():
    return sky_holes(grove(LANDING, ((0.74, 0.84, 0.86), 0.78), 192, bank(240, 9, 392, 30, 62)))


# the rain hangs under the crowns, paler and bluer than they are: the row it begins at, where it is thickest
# (behind the bridge, its ropes and whoever crosses it), and where it thins out over the water
MIST = ((58, 100, 146, 200), (0, 0.4, 0.4, 0.2))
MISTED = np.array((98, 122, 134))


def grove_bridge():
    pixels = pixels_of(grove(BRIDGE, ((0.72, 0.83, 0.86), 0.76), 200)).astype(float)
    share = np.interp(np.arange(len(pixels)) // 3 * 3, *MIST)[:, None, None]
    lamp = pixels[..., 0] > pixels[..., 2] + 60
    misted = pixels[..., :3] * (1 - share) + MISTED * share
    pixels[..., :3] = np.where(lamp[..., None], pixels[..., :3], misted)

    return picture_of(pixels.round())
