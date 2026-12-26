"""The Laterite Cut's nearest things, nearly black against the play, each out of a front painting at its own pixels:
the front layer's ferns kept, and between them bamboo, cattails with their lotus leaves, fallen blocks, a stump with a
raft's rope left on it and a boulder, so no one shape comes back along the road. Two layers: what bends in the wind and
what does not. Columns are the front layer's own, rows rows of the screen."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_hill_kit import picture_of
from pd_painted import FLIP, animal

HEIGHT = 216
# the ferns that stay, by their columns in `cut-front`
FERNS = [(40, 166), (1087, 1199), (1940, 2080)]
# the one before the gully stands this much deeper, so its fronds stay under the feet of whoever fights there
DEEPER = {1087: 12}
WOOD = ((20, 16, 14), (34, 26, 21), (52, 40, 30), (74, 58, 42), (98, 80, 56))
STONE = ((19, 19, 17), (30, 31, 27), (43, 45, 39), (57, 60, 51), (76, 80, 66))
LEAF = ((18, 26, 22), (27, 39, 31), (39, 55, 40), (55, 74, 50), (76, 96, 62))
# each: its painting, its number there, its part of it, the tones it falls to and how light each of them begins
CUTS = {
    'bamboo': ('pd-foot-front', 3, None, LEAF, (35, 62, 100, 140)),
    'cattails': ('pd-summit-front', 1, (185, 4, 237, 33), LEAF, (30, 50, 75, 110)),
    'lotus': ('pd-summit-front', 1, (0, 0, 44, 33), LEAF, (30, 50, 75, 110)),
    'stump': ('pd-foot-front', 2, None, WOOD, (24, 45, 75, 115)),
    'boulder': ('pd-foot-front', 1, (0, 6, 47, 44), STONE, (32, 56, 84, 122)),
    'blocks': ('pd-terrace-front', 1, None, WOOD, (36, 58, 86, 130)),
}
# the first column of each, how many of its rows are under the screen's edge, and whether it is turned round
PLANTS = (('lotus', 526, 0, False), ('cattails', 812, 0, False), ('bamboo', 1444, 14, False), ('lotus', 1690, 2, True))
THINGS = (('blocks', 684, 12, False), ('stump', 1540, 5, False), ('boulder', 1762, 10, False))


def dark(name):
    """The painted thing so near the eye that the storm leaves it a few tones; its leaves stay green."""
    sheet, number, box, tones, steps = CUTS[name]
    pixels = np.asarray(animal(sheet, number, box=box, colours=48)).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    step = np.digitize(pixels[..., :3] @ (0.3, 0.59, 0.11), steps)
    leafy = (green > blue + 12) & (green > red + 4)

    pixels[..., :3] = np.where(leafy[..., None], np.array(LEAF)[step], np.array(tones)[step])
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def laid(layer, places):
    for name, left, sunk, turned in places:
        picture = dark(name).transpose(FLIP) if turned else dark(name)
        layer.alpha_composite(picture.crop((0, 0, picture.width, picture.height - sunk)), (left, HEIGHT - picture.height + sunk))

    return layer


def fore_layers():
    """`cut-fore-plants`: ferns, bamboo, cattails; `cut-fore-things`: the blocks, the stump and the boulder."""
    front = np.asarray(Image.open(home('cut-front.png')).convert('RGBA')).astype(float)
    ferns = np.zeros_like(front)
    for left, right in FERNS:
        down = DEEPER.get(left, 0)
        ferns[down:, left:right] = front[:HEIGHT - down, left:right]

    things = Image.new('RGBA', (front.shape[1], HEIGHT))

    return {'cut-fore-plants': laid(picture_of(ferns), PLANTS), 'cut-fore-things': laid(things, THINGS)}
