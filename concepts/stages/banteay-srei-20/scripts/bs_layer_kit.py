"""How a Banteay Srei layer is made from its painting: a band cut by columns, pieces scaled and
stood on their own foot row, far things hazed into the zone's air, fronts darkened to a rimmed
silhouette, smoke made see-through, and the ends of a strip faded so no picture edge shows.
"""
import numpy as np
from PIL import Image

from bs_art import AIR, HEIGHT, array, dithered_alpha, fold, guard, keyed, picture, resized, rimmed, toward, trimmed


def band(name, box, scale):
    # a box of a keyed sheet, scaled, trimmed to what is painted
    return trimmed(resized(keyed(name, box=box), scale))


def columns(image, ranges):
    return [trimmed(image.crop((left, 0, right, image.height))) for left, right in ranges]


def joined(parts):
    # strips laid end to end on one foot row
    height = max(part.height for part in parts)
    out = Image.new('RGBA', (sum(part.width for part in parts), height))
    x = 0
    for part in parts:
        out.alpha_composite(part, (x, height - part.height))
        x += part.width

    return out


def faded_ends(image, columns_=10):
    # the strip's two ends crumble away: each row ends at its own ragged column, the tops sooner than
    # the feet, as a ruin or a tree line falls away, so no end is ever an upright line
    values = array(image)
    height, width = values.shape[:2]
    rng = np.random.default_rng(width)
    reach = columns_ * 3
    rows = np.arange(height)
    taper = (1 - rows / max(1, height - 1)) * reach * 0.7
    wobble = np.convolve(rng.normal(0, reach * 0.18, height + 8), np.ones(9) / 9, 'same')[4:height + 4]
    cut = np.clip(taper + wobble + reach * 0.15, 0, reach)
    xs = np.arange(width)[None, :]
    left = xs >= cut[:, None]
    right = xs <= width - 1 - cut[:, None]
    values[..., 3] *= left & right

    return picture(values)


def hazed(image, zone, share, foot_extra=0.0, top=0):
    rows = (top + 60, top + image.height, foot_extra) if foot_extra else None

    return toward(image, AIR[zone]['haze'], share, rows)


def front(image, zone, dark=0.62):
    # a front piece: near black in the zone's shade, its right edge caught by the sun
    shade = AIR[zone]['shade']
    values = array(image.convert('RGBA'))
    values[..., :3] = values[..., :3] * (1 - dark) + np.array(shade) * dark

    return rimmed(picture(values), AIR[zone]['sun'], width=2, strength=0.45)


def see_through(image, cover=0.7, thin_top=0.5):
    # smoke: see-through, and thinning to nothing over its top `thin_top` share as it climbs
    values = array(image.convert('RGBA'))
    rows = np.linspace(0, 1, values.shape[0])[:, None]
    values[..., 3] *= cover * np.clip(rows / max(thin_top, 1e-6), 0, 1)

    return dithered_alpha(picture(values), levels=(0, int(255 * cover * 0.6), int(255 * cover)))


def strip(width, items, height=HEIGHT):
    # (image, x, foot row) each on a clear strip `width` wide
    out = Image.new('RGBA', (width, height))
    for image, x, foot in items:
        out.alpha_composite(image, (int(x), int(foot - image.height)))

    return out


def veil(name, box, scale, gain=1.0, tint=None, most=200, squash=1.0):
    # mist painted on black as a plain picture whose cover is its brightness (it is drawn as an
    # ordinary layer, not added), stepped and dithered so no smooth blur shows
    from bs_cut import painting

    image = painting(name).crop(box)
    image = image.resize((round(image.width * scale), round(image.height * scale * squash)), Image.Resampling.LANCZOS)
    values = array(image)
    cover = np.clip(values.max(axis=2) * gain, 0, most)
    colour = values / np.maximum(values.max(axis=2, keepdims=True), 1) * 255
    if tint is not None:
        colour[...] = tint

    out = np.dstack([colour, cover])
    out[cover < 12] = 0

    return dithered_alpha(picture(out), levels=(0, 50, 100, 150, 200))


def despeckled_band(image, smallest=8):
    from bs_art import despeck

    return trimmed(despeck(image, smallest))


def finished(image, colours=48):
    return guard(fold(image, colours))


def flipped(image):
    return image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
