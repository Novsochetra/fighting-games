"""The candles that burn on the red bank, in their niche, their flames blown about behind its stones."""
from PIL import Image

from pd_art import home
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_flames import FRAMES, fire, laid

# its two candles' wicks
WICKS = [(11, 20, 1.7, 7.5, 0), (13, 18, 1.7, 7.5, 3)]
STONE = (76, 30, 20)


def without_flames(picture):
    """The niche's wicks bare: what the painted flames covered is stone in their light."""
    pixels = rgba(picture)
    bright = (pixels[..., 0] > 200) & (pixels[..., 1] > 100)
    bright[20:] = False
    bright[:, :8] = bright[:, 16:] = False
    pixels[bright, :3] = STONE

    return pixels


def shrines():
    """`cut-shrine`"""
    bare = without_flames(Image.open(home('dress/cut-niche-1.png')))
    size = bare.shape[1], bare.shape[0]

    return {f'cut-shrine-{frame}': picture_of(laid(bare, fire(size, WICKS, frame))) for frame in range(FRAMES)}
