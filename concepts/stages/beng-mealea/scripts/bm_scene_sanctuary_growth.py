"""What grows on the court's own stones: ferns out of the set pieces and turned about, so that none is there twice, and
the walk line, the straw and the cloth that go with a lintel, as a deck is drawn over all that lies on its ground."""
import numpy as np
from PIL import Image, ImageOps

from bm_art import BACKDROPS, home_of, onto, palette_of, trimmed, without_specks
from bm_inks import LEAF, OUTLINE
from bm_light import shifted
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_krama import hung
from bm_scene_sanctuary_lintels import left_ledge, right_ledge
from bm_scene_sanctuary_trees import gridded
from bm_scene_sanctuary_walk import edge

# the ferns at the foot of the great tree, on its own pixels
FERNS = {'a': (29, 102, 44, 112), 'b': (126, 107, 141, 117), 'c': (154, 108, 174, 118)}
# rows a lintel's picture has over its walk line
OVER = 12


def fern(which):
    """Its leaves are the yellow-green on the wall's blue: the hour lays silver on their tips."""
    pixels = np.asarray(gridded('great-tree').crop(FERNS[which])).copy()
    rgb = pixels[..., :3].astype(float)
    leaf = (rgb[..., 1] > rgb[..., 2] + 34) & (pixels[..., 3] > 0)
    steps = np.interp(rgb @ WEIGHTS, (60, 110, 150, 200), (0.8, 1.7, 2.7, 3.8)).round().astype(int)
    pixels[..., :3] = LEAF['heap'][steps]
    pixels[~leaf] = 0
    grown = Image.new('RGBA', (pixels.shape[1] + 2, pixels.shape[0] + 1))
    grown.paste(without_specks(Image.fromarray(pixels), 4), (1, 1))

    return trimmed(underlined(grown))


def underlined(image):
    """A dark line under and to the right of every leaf, so pale ones hold on pale stone."""
    pixels = np.asarray(image).copy()
    solid = pixels[..., 3] > 0
    line = (shifted(solid, 1, 0) | shifted(solid, 0, 1)) & ~solid
    pixels[line] = (*OUTLINE['heap'], 255)

    return Image.fromarray(pixels)


def lying(name):
    return Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')


def roomed(ledge):
    """With rows over it for what stands on it."""
    out = Image.new('RGBA', (ledge.width, ledge.height + OVER))
    out.alpha_composite(ledge, (0, OVER))

    return out


def grown_over(ledge, items):
    """(picture, x, first row over the walk line) before a lintel that has room over it."""
    out = ledge.copy()
    for picture, x, over in items:
        out.alpha_composite(picture, (x, OVER + 1 - over))

    return out


def lipped(ledge, seed, moonlit=()):
    """The same line along its upper edge as every other floor of the court has."""
    out = ledge.copy()
    walk = edge(ledge.width - 2, seed, moonlit)
    # its last pixel on either side is the stone's own line
    out.paste(Image.new('RGBA', (ledge.width, 2)), (0, OVER))
    out.alpha_composite(walk, (1, OVER))

    return out


def left_lintel():
    whole = grown_over(lipped(roomed(left_ledge()), 6, (30,)), [(hung(), 36, 1)])

    return onto(whole, palette_of([whole], 38))


def right_lintel():
    straw = ImageOps.mirror(lying('heap-kit-straw-1'))

    return grown_over(lipped(roomed(right_ledge()), 14, (8,)), [(straw, 34, straw.height - 1)])


GROWTH = {
    'decks/heap-lintel-left': left_lintel,
    'decks/heap-lintel-right': right_lintel,
}
