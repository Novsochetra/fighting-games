"""What stands between us and the roofs, dark against the evening with a thread of gold on its left:
a gable's tip and ferns at its foot, never in the fight's way.
And the crowns beside the roofs that move in the wind."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, pieces, snapped, without_specks
from bm_kit_matter import ramp
from bm_scene_roofs_grown import grown
from bm_scene_roofs_tones import lit_edge, toned
from bm_scene_roofs_trees import crown, leaning

NEAR_DARK = ramp('#13293c', '#18334a', '#1f4257', '#2b5562', '#46695a', '#8a7f45')
THREAD = (214, 168, 74)


def dark(image, gamma=1.5):
    return lit_edge(toned(image, NEAR_DARK, gamma=gamma), THREAD)


def front(number):
    """1 is the gable's tip and the ferns."""
    return pieces(snapped('roofs-front'), join=1)[number][1]


def gable():
    """The gable's tip and the ferns behind it; the painting's coping, cut by its edge, is left out."""
    source = front(1)
    pixels = np.asarray(source).astype(int)
    y, x = np.mgrid[0:source.height, 0:source.width]
    fern = pixels[..., 1] > pixels[..., 0] + 4
    kept = fern | (x < 60 - np.maximum(0, 26 - y)) | ((x < 92) & (y > 40)) | (x < 34)
    out = np.where((kept & (pixels[..., 3] > 0))[..., None], pixels, 0).astype(np.uint8)

    return dark(without_specks(Image.fromarray(out), 14), 1.35)


def tossing(name, width, leaf, flip=False):
    """A crown on four beats of the wind; it never comes back the way it went."""
    still = crown(name, width, leaf, flip)

    return [leaning(still, reach) for reach in (0, 1, 2, 1)]


def leaning_giant():
    """The leaves of the one that leans, clump after clump as the wind comes over it."""
    beats = ((0, 0), (1, 0), (2, 1), (1, 1))

    return [grown('lean', 126, 'NEAR_LEAF', 'NEAR_WOOD', 2, lambda x, row, beat=beat: beat[x > 66], ('leaves',)) for beat in beats]


def tuft(number):
    """The dry grass of the ridges, bent by the same wind."""
    still = Image.open(home_of(BACKDROPS / f'dress/roof-grass-{number}.png')).convert('RGBA')

    return [leaning(still, reach) for reach in (0, 1, 2, 1)]
