"""What every layer of the Moat Crossing is made with: paintings recast in the moat's inks (jade in the
shade, gold in the sun), the air before far things, and the marks open water is drawn in."""
import numpy as np
from PIL import Image

from bm_inks import HAZE, LEAF, MOSS, STONE, STRAW, WATER, in_light
from bm_pieces import WEIGHTS

SCREEN = (384, 216)
# the row of the far shore's waterline: the eye's own height over the open water
SHORE = 140
WATERS = WATER['moat']
RAMPS = dict(stone=STONE['moat'], moss=MOSS['moat'], leaf=LEAF['moat'], dead=in_light(STRAW, 'moat'))


def parts_of(image):
    pixels = np.asarray(image.convert('RGBA'))

    return pixels[..., :3].astype(float), pixels[..., 3] > 0


def picture(rgb, solid):
    return Image.fromarray(np.dstack([np.where(solid[..., None], rgb, 0), solid * 255]).round().clip(0, 255).astype(np.uint8))


def only(image, mask):
    rgb, solid = parts_of(image)

    return picture(rgb, solid & mask)


def green_in(rgb, least=8):
    red, green, blue = np.moveaxis(rgb, -1, 0)

    return (green > red + least) & (green > blue + least)


def recast(image, dark, light, steps=(0, 7), leaf=(0, 6), green='moss', least=8):
    """A painting in the moat's own inks: how light a pixel is between `dark` and `light` picks its step of
    the stone's ramp, or of the leaves' where it is green."""
    rgb, solid = parts_of(image)
    share = np.clip((rgb @ WEIGHTS - dark) / (light - dark), 0, 1)
    pick = lambda name, span: RAMPS[name][(span[0] + share * (span[1] - span[0])).round().astype(int)]
    leaves = green_in(rgb, least)

    return picture(np.where(leaves[..., None], pick(green, leaf), pick('stone', steps)), solid)


def aired(image, share, colour=HAZE['moat'], foot=None):
    """Haze. `foot` (from row, to row, extra) thickens it downward, where the mist lies on the water."""
    rgb, solid = parts_of(image)
    amount = np.full(rgb.shape[:2], float(share))
    if foot:
        start, end, extra = foot
        amount += extra * np.clip((np.arange(len(amount))[:, None] - start) / (end - start), 0, 1)

    return picture(rgb + (np.asarray(colour, float) - rgb) * np.clip(amount, 0, 1)[..., None], solid)


def sunlit(image, colour, strength, width=2):
    """The morning along every top and left edge, `width` pixels deep."""
    rgb, solid = parts_of(image)
    beside = np.pad(solid, width)
    for step in range(1, width + 1):
        left = beside[width:-width, width - step:-width - step]
        above = beside[width - step:-width - step, width:-width]
        lit = solid & (~left | ~above)
        rgb[lit] += (np.asarray(colour, float) - rgb[lit]) * strength / step

    return picture(rgb, solid)


def clear(width, height=SCREEN[1]):
    return Image.new('RGBA', (width, height))


def lay(canvas, piece, x, foot, flip=False):
    """`piece` with its last row on `foot`."""
    if flip:
        piece = piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    layer = Image.new('RGBA', canvas.size)
    layer.paste(piece, (round(x), round(foot) + 1 - piece.height))
    canvas.alpha_composite(layer)

    return canvas


def strokes(width, rows, seed, long=(6, 26), gap=(10, 60)):
    """Level strokes on water: (row, from, to), longer and further apart the nearer the row is."""
    random = np.random.default_rng(seed)
    top, foot = rows
    out = []
    for row in range(top, foot):
        near = (row - top) / max(1, foot - top)
        x = -random.integers(0, 40)
        while x < width:
            length = int(random.uniform(*long) * (0.45 + near))
            out.append((row, x, x + max(2, length)))
            x += length + int(random.uniform(*gap) * (0.5 + near))

    return out
