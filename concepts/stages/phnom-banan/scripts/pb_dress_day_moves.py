"""How a still cut is made to move without its feet moving: a part of it nudged, its flames shaken,
a painted flame set on a wick."""
import colorsys

import numpy as np
from PIL import Image

from pb_dress_day_tools import canvas, lay, small, trim, whole


def nudged(picture, region, dx=0, dy=0):
    """The pixels in `region` (left, top, right, bottom as shares) moved; what they leave bare keeps
    the pixel that was there."""
    left, top, right, bottom = region
    box = (round(left * picture.width), round(top * picture.height),
           round(right * picture.width), round(bottom * picture.height))
    part = picture.crop(box)
    out = picture.copy()
    clear = Image.new('RGBA', part.size)
    out.paste(clear, box[:2])
    lay(out, part, box[0] + dx, box[1] + dy)
    under = picture.copy()
    under.alpha_composite(out)

    return under if dy > 0 or dx else out


def is_flame(colour):
    hue, sat, value = colorsys.rgb_to_hsv(*(int(part) / 255 for part in colour[:3]))

    return colour[3] > 0 and 8 < hue * 360 < 62 and sat > 0.42 and value > 0.85


def flickered(picture, beat, above=0.5):
    """Flames in the upper part lean and stretch a pixel, each on its own side of the beat."""
    pixels = np.asarray(picture).copy()
    height = round(picture.height * above)
    lit = [(x, y) for y in range(height) for x in range(picture.width) if is_flame(pixels[y, x])]
    out = pixels.copy()
    for x, y in lit:
        if y > 0 and not is_flame(pixels[y - 1, x]):
            move = (beat + x // 5) % 4
            if move == 1:
                out[y - 1, x] = pixels[y, x]
            elif move == 2 and x + 1 < picture.width:
                out[y - 1, x + 1] = pixels[y, x]
                out[y, x] = (0, 0, 0, 0)
            elif move == 3:
                out[y, x] = (0, 0, 0, 0)

    return Image.fromarray(out)


def flames(size):
    """The four frames of the painted flame of one size: 0 a wick's, 1 a torch's, 2 a fire's."""
    sheet = whole('fx-flame', keyed=False)
    pixels = np.asarray(sheet.convert('RGBA')).copy()
    pixels[pixels[..., :3].max(axis=2) < 90] = 0
    keyed = Image.fromarray(pixels)
    top, bottom = [(0, 30), (30, 58), (60, 95)][size]
    quarter = keyed.width / 4
    cuts = [keyed.crop((round(i * quarter), top, round((i + 1) * quarter), bottom)) for i in range(4)]
    boxes = [cut.getchannel('A').getbbox() for cut in cuts]
    width = max(box[2] - box[0] for box in boxes)
    height = max(box[3] - box[1] for box in boxes)

    return [lay(canvas(width, height), trim(cut), (width - trim(cut).width) // 2,
                height - trim(cut).height) for cut in cuts]


def aflame(base, size, factor, wick, frames=4):
    """`base` with the painted flame standing on its wick at (x, y), in `frames` pictures."""
    burning = [small(flame, factor=factor) if factor < 1 else flame for flame in flames(size)]
    lift = max(0, max(flame.height for flame in burning) - wick[1])
    wide = max(base.width, max(flame.width for flame in burning))
    out = []
    for i in range(frames):
        flame = burning[i % len(burning)]
        picture = canvas(wide, base.height + lift)
        lay(picture, base, (wide - base.width) // 2, lift)
        lay(picture, flame, (wide - base.width) // 2 + wick[0] - flame.width // 2,
            lift + wick[1] - flame.height)
        out.append(picture)

    return out
