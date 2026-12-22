"""What passes before the eye on the old canal, at 1.25: reeds at both landings, and over the open water only low
things, so that the fight on the ferry stays clear: lotus and water grass, a drowned fence, rafts of
hyacinth, a drowned branch, a sunk prow. Columns are the screen's own with the ferry at the stage."""
from PIL import ImageOps

from pd_art import graded
from pd_back_water_fields import FRONT_SHADE, tones
from pd_back_water_kit import aired, few_colours, picture_of
from pd_back_water_land import HEIGHT, blank
from pd_back_water_pieces import thing
from pd_zone_canal_front_things import fence, prow
from pd_zone_canal_hyacinth import hyacinth
from pd_zone_canal_limbs import limb
from pd_zone_canal_lotus import flowering, with_frog
from pd_zone_canal_things import cane, drawn

WIDTH = 1880
SHIFT = 300
CANE = tones('24302e', '3b443c', '555a49', '7c7a5c')
GREEN = tones('1a2c26', '263f32', '35553d', '4d6d49')
BLOOM = (112, 100, 132)


def before_the_eye(picture, share=0.34, green=False):
    tone = (0.54, 0.66, 0.6) if green else (0.6, 0.64, 0.6)

    return aired(graded(picture, tone, 0.74), FRONT_SHADE, share, min(share + 0.46, 0.84), 3)


def plant(name, across, turned=False):
    picture = before_the_eye(thing(name, across), 0.36, True)

    return ImageOps.mirror(picture) if turned else picture


def moorings():
    """Two old posts with a slack rope between them, and a few turns of it round each head."""
    pixels = drawn(62, 40)
    cane(pixels, [(6, 39), (8, 6)], CANE, 5, 14)
    cane(pixels, [(52, 39), (50, 14)], CANE, 4, 11)
    for x, y, across in ((6, 9, 8), (6, 13, 8), (49, 17, 7)):
        pixels[y:y + 2, x:x + across] = (*CANE[3], 255)
        pixels[y + 2, x:x + across] = (*CANE[0], 255)

    for x in range(13, 50):
        share = (x - 13) / 37
        y = round(11 + 7 * share + 11 * (1 - (2 * share - 1) ** 2))
        pixels[y, x] = (*CANE[3 if x % 3 else 2], 255)
        pixels[y + 1, x] = (*CANE[0], 255)

    return picture_of(pixels)


def snag():
    """A drowned branch, its forks out of the water, a few leaves still on them."""
    pixels = drawn(58, 28)
    for points, ends in ((((2, 26), (20, 20), (48, 11)), (6, 3)), (((21, 20), (29, 9), (33, 3)), (4, 2)),
                         (((36, 15), (45, 19), (54, 18)), (3, 2))):
        limb(pixels, points, ends, 21)
    for x, y in ((33, 2), (30, 8), (49, 10), (54, 17)):
        for step, row in enumerate((0, 0, 1, 1, 2)):
            pixels[y + row, x + step - 2] = (*GREEN[3 if step < 2 else 2], 255)

    return graded(picture_of(pixels), (0.5, 0.56, 0.54), 0.8)


def snagged_prow():
    """The sunk bow with the weed the flood has laid against it, on one water."""
    canvas = blank(98, 30)
    canvas.alpha_composite(prow().crop((0, 0, 60, 26)), (0, 4))
    canvas.alpha_composite(hyacinth(46, GREEN, 15), (40, 17))

    return canvas


SWAYING = []


def swaying(picture):
    SWAYING.append(picture)

    return picture


# picture, column, how many of its rows are under the screen's last one
def placed():
    SWAYING.clear()

    return [
        (swaying(plant('reed', 44)), -150, 10), (swaying(plant('grass', 44)), -122, 5),
        (swaying(plant('reed', 40, True)), -26, 12), (swaying(plant('grass', 46)), -2, 8),
        (flowering(), 232, 0), (swaying(plant('grass', 30)), 416, 4),
        (fence(23), 520, 13), (snag(), 640, 4), (hyacinth(74, GREEN, 13, BLOOM), 760, 1),
        (with_frog(), 872, 0), (swaying(plant('rice', 30)), 950, 8),
        (snagged_prow(), 990, 0), (moorings(), 1096, 8),
        (swaying(plant('grass', 42)), 1226, 10), (swaying(plant('reed', 42)), 1246, 13),
        (swaying(plant('grass', 46, True)), 1436, 9), (swaying(plant('reed', 46)), 1470, 12),
    ]


def canal_front(reeds=False):
    """What stands still before the eye, or only the reeds and grass, which the scene bends in the
    storm's wind (`plume`) as a layer of their own."""
    layer = blank(WIDTH)
    for picture, column, under in placed():
        if (picture in SWAYING) != reeds:
            continue

        shown = picture.crop((0, 0, picture.width, picture.height - under))
        layer.alpha_composite(shown, (column + SHIFT, HEIGHT - shown.height))

    return few_colours(layer, 28)
