"""What the scenery of the day zones (river, bridge, stair, cliff path) shares: cuts from the
paintings by box, haze, colour ramps, taking plum out of the shade, and laying pieces on a layer."""
import numpy as np
from PIL import Image

from pb_art import MISSION, painting, pieces
from pb_fit import folded, toward

TALL = 216
LIGHT = np.array([0.3, 0.59, 0.11])
ORDERED = MISSION / 'chatgpt'


def rgb(value):
    return np.array([int(value[i:i + 2], 16) for i in (1, 3, 5)], float)


def ramp(stops):
    """Row -> colour, straight between the (row, '#rrggbb') stops."""
    rows = np.array([row for row, _ in stops], float)
    colours = np.array([rgb(colour) for _, colour in stops])

    return lambda row: np.array([np.interp(row, rows, colours[:, i]) for i in range(3)])


def mix(colour, other, share):
    return colour * (1 - share) + other * share


def blank(width, height=TALL):
    return Image.new('RGBA', (width, height))


def mirrored(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def art(name, width=None, keyed=True, colours=48):
    """A painting, or a picture that was ordered (its file lies in `chatgpt/`), on its pixels."""
    ordered = ORDERED / f'{name}.png'

    return painting(str(ordered) if ordered.exists() else name, width, colours, keyed)


def without_plum(picture, toward_colour='#24424a'):
    """Shade that leans to purple goes over to teal at the same light."""
    values = np.asarray(picture.convert('RGBA')).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    light = values[..., :3] @ LIGHT
    plum = np.clip((np.minimum(red, blue) - green) / 18, 0, 1) * np.clip((150 - light) / 60, 0, 1)
    teal = rgb(toward_colour)
    teal = teal[None, None] * (light / (teal @ LIGHT))[..., None]
    values[..., :3] = mix(values[..., :3], teal, plum[..., None])

    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def aired(piece, air, share, colours=24):
    """A far thing: `share` of the way into the air's colour, on few colours again."""
    return folded(toward(piece, rgb(air), share), colours)


def cut(picture, box, gap=1):
    """The biggest single thing in a box of the painting, cut to its edges."""
    found = pieces(picture.crop(box), gap=gap)

    return max(found, key=lambda piece: np.count_nonzero(np.asarray(piece)[..., 3]))


def laid_on(canvas, piece, x, foot):
    """Left edge at x, last row just above `foot`; what stands over an edge is left off."""
    canvas.alpha_composite(piece, (max(x, 0), max(foot - piece.height, 0)), (max(-x, 0), max(piece.height - foot, 0)))

    return canvas


def tapered(piece, left=0, right=0, seed=3):
    """The ends of a strip of land run out: its top sinks to its foot in uneven steps, so that no
    end is an upright cut."""
    values = np.asarray(piece).copy()
    height, width = values.shape[:2]
    chance = np.random.default_rng(seed)
    wave = np.cumsum(chance.normal(0, 0.9, width))
    wave -= np.linspace(wave[0], wave[-1], width)

    for x in range(width):
        near = min(x / left if left else 1, (width - 1 - x) / right if right else 1)
        if near >= 1:
            continue

        keep = max(0, near ** 0.7 * height + wave[x] * 0.6)
        values[:max(0, round(height - keep)), x] = 0

    return Image.fromarray(values, 'RGBA')
