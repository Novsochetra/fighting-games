"""What every standing, hanging or living piece of Sambor Prei Kuk is made with: cut from its sheet by
`sp_art`, calmed into its zone's light, shrunk, folded to 16 colours and stood on its own shadow with
a few blades and crumbs of the zone over its foot.
"""
import sys
import zlib

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

import sp_art as art
from sp_dress_colour import calm_rim, clean, strawed, toned
from sp_dress_sheet import contact

FOLDER = 'backdrops/sambor-prei-kuk'
# rows a grounded piece reaches under the walk line: one of its foot, two of shadow
SINK = 3
SHADE = (24, 40, 48)

# what the zone's air does to a piece, and what grows or lies over its foot
ZONES = {
    'fo': dict(air=(232, 190, 128), share=0.05, sat=0.8, light=0.94, blades=[(190, 152, 82), (140, 116, 58)], crumbs=[(160, 88, 48), (196, 136, 66)]),
    'mo': dict(air=(214, 222, 196), share=0.05, sat=0.78, light=0.96, blades=[(140, 146, 88), (178, 168, 104)], crumbs=[(122, 66, 50), (172, 164, 140)]),
    'ra': dict(air=(240, 214, 168), share=0.07, sat=0.76, light=0.97, blades=[(206, 176, 108), (158, 128, 74)], crumbs=[(150, 86, 56), (194, 132, 84)]),
    'fi': dict(air=(190, 204, 150), share=0.08, sat=0.72, light=0.9, blades=[(128, 136, 74), (168, 164, 92)], crumbs=[(146, 80, 56), (110, 112, 74)]),
    'di': dict(air=(176, 120, 70), share=0.06, sat=0.78, light=0.86, blades=[], crumbs=[(108, 74, 52), (140, 98, 64), (78, 60, 50)]),
    'te': dict(air=(246, 236, 206), share=0.09, sat=0.7, light=1.0, blades=[(206, 190, 134), (162, 148, 96)], crumbs=[(190, 176, 150), (168, 112, 84)]),
    'no': dict(air=(220, 206, 170), share=0.04, sat=0.8, light=0.95, blades=[], crumbs=[]),
}


def dice(name):
    return np.random.default_rng(zlib.crc32(name.encode()))


def trimmed(image):
    box = image.getbbox()

    return image.crop(box) if box else image


def biggest(image, join=1):
    found = art.pieces(image, join=join)

    return max(found, key=lambda one: one[1].width * one[1].height)[1]


def reduced(image, width, height, sharp=0.55, cover=0.5):
    # each pixel is the middle colour of its share of the painting, its edges pulled apart again
    values = np.asarray(image).astype(np.float32)
    solid = (values[..., 3] > 0).astype(np.float32)
    channels = [values[..., i] * solid for i in range(3)] + [solid]
    small = np.dstack([np.asarray(Image.fromarray(one).resize((width, height), Image.Resampling.BOX)) for one in channels])
    share = small[..., 3]
    rgb = small[..., :3] / np.maximum(share, 1e-6)[..., None]

    weight = np.maximum(ndimage.gaussian_filter(share, 0.8), 1e-6)
    blurred = np.dstack([ndimage.gaussian_filter(rgb[..., i] * share, 0.8) / weight for i in range(3)])
    rgb = np.clip(rgb + sharp * (rgb - blurred), 0, 255)
    out = np.dstack([rgb, np.where(share >= cover, 255, 0)])
    out[share < cover] = 0

    return Image.fromarray(np.rint(out).astype(np.uint8), 'RGBA')


def sized(image, height=None, width=None, scale=None, crisp=False, cover=0.5):
    if height is None and width is None and scale is None:
        return image

    scale = scale or (height / image.height if height else width / image.width)
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    if scale >= 0.995:
        return image

    return art.shrunk(folded(image), height=size[1]) if crisp else reduced(image, *size, cover=cover)


def folded(image, colours=16):
    solid = np.asarray(image)[..., 3] > 0
    kinds = len(np.unique(np.asarray(image)[solid], axis=0))

    return art.onto(image, art.palette_of([image], colours)) if kinds > colours else image


def cut(sheet, box=None, *, whole=False, join=1, leaves=True, rim=True):
    found = trimmed(art.keyed(sheet, box, leaves))
    found = found if whole else trimmed(biggest(found, join))

    return calm_rim(found) if rim else found


def piece(sheet, box, zone='no', *, colours=16, flip=False, whole=False, join=1, crop=None, sat=None, light=None, wash=None, navy=False, straw=False, leaves=True, **size):
    # `crop` takes painted pixels off (left, top, right, bottom) before it is made smaller
    image = cut(sheet, box, whole=whole, join=join, leaves=leaves)
    if crop:
        image = trimmed(image.crop((crop[0], crop[1], image.width - crop[2], image.height - crop[3])))

    air = ZONES[zone]
    image = toned(image, sat or air['sat'], light or air['light'], air['air'], air['share'])
    image = toned(image, air=wash[0], share=wash[1]) if wash else image
    image = strawed(image) if straw else image
    image = folded(clean(trimmed(sized(image, **size)), navy), colours)

    return image.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else image


def blade(draw, x, foot, tall, lean, colour):
    draw.line([(x, foot), (x + (lean if tall > 2 else 0), foot - tall + 1)], fill=colour)


def footed(sheet, zone, foot, left, right, rng, thick=1.0):
    # tufts and crumbs in front of a foot, thickest at its two ends where it meets the ground
    draw = ImageDraw.Draw(sheet)
    look = ZONES[zone]
    count = max(2, round((right - left) / 9 * thick))
    for i in range(count):
        side = left if rng.random() < 0.5 else right
        x = int(side + (1 if side == left else -1) * abs(rng.normal(0, max(3, (right - left) / 6))))
        if look['blades'] and rng.random() < 0.7:
            for step in range(int(rng.integers(2, 4))):
                colour = look['blades'][int(rng.integers(len(look['blades'])))]
                blade(draw, x + step * 2 - 1, foot, int(rng.integers(2, 5)), int(rng.integers(-1, 2)), (*colour, 255))
        elif look['crumbs']:
            colour = look['crumbs'][int(rng.integers(len(look['crumbs'])))]
            draw.rectangle((x, foot - 1, x + int(rng.integers(1, 3)), foot), fill=(*colour, 255))
            draw.point((x, foot - 1), fill=tuple(min(255, c + 36) for c in colour) + (255,))


def grounded(image, zone, name, *, thick=1.0, spread=1.0, shade=118):
    # a hard-edged pool of shade two rows deep, one cover for all of it
    margin = 3
    width, height = image.width + 2 * margin, image.height + SINK - 1
    out = Image.new('RGBA', (width, height))
    values = np.asarray(image)
    foot = np.nonzero(values[-3:, :, 3].any(axis=0))[0]
    left, right = int(foot.min()) + margin, int(foot.max()) + margin
    grow = (right - left) * (spread - 1) / 2
    draw = ImageDraw.Draw(out)
    draw.rectangle((left - 1 - grow, height - 3, right + 2 + grow, height - 2), fill=(*SHADE, shade))
    if right - left > 4:
        draw.rectangle((left + 2 - grow, height - 1, right - 1 + grow, height - 1), fill=(*SHADE, shade))

    out.alpha_composite(image, (margin, 0))
    if zone in ZONES and thick:
        footed(out, zone, height - 2, left, right, dice(name), thick)

    return out


def save(image, name, folder='dress'):
    values = np.asarray(image)
    solid = values[values[..., 3] == 255][:, :3]
    if art.pink(solid).any():
        raise ValueError(f'{name}: pink left')

    path = art.GAME / FOLDER / folder / f'{name}.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)


def write(made, folder='dress'):
    for name, image in made.items():
        save(image, name, folder)

    print(len(made), 'pieces')


def main(build, sheet, folder='dress', scale=3):
    made = build()
    if '--look' not in sys.argv:
        write(made, folder)

    contact(list(made.items()), sheet, scale)
