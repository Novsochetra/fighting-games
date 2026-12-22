"""One thing out of a painted sheet, at a size of its own, clean and standing: what the cutters of
the hill's dressing (`pd_dress_hill*.py`) share.

A sheet's things are painted large and each is seen at its own size in the game, so a thing is
lifted out of its painting, laid alone on magenta and put onto the game's pixels by itself.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from pd_art import CACHE, cleared, grown, labelled, painting, raw_path, trimmed
from pd_dress_hill_tone import ZONES, stony, toned

MAGENTA = (255, 0, 255)

@lru_cache(maxsize=None)
def parts(name, gap=2, smallest=12):
    """The sheet on its own pixels, and a mask for each of its things, the upper row first."""
    sheet = painting(name)
    solid = np.asarray(sheet)[..., 3] > 0
    labels, count = labelled(grown(solid, gap // 2))
    masks = [(labels == label) & solid for label in range(1, count + 1)]
    masks = [mask for mask in masks if mask.sum() >= smallest]

    def place(mask):
        ys, xs = np.nonzero(mask)

        return ys.min() + ys.max() > sheet.height, xs.min()

    return sheet, sorted(masks, key=place)


def lift(name, index, width, colours=16, crop=None, gap=2):
    """Thing `index` of a sheet, `width` game pixels across. `crop` keeps a part of it, as shares
    of its box (left, top, right, bottom); `gap` 0 parts things that nearly touch."""
    sheet, masks = parts(name, gap)
    mask = masks[index]

    ys, xs = np.nonzero(mask)
    box = np.array([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1], float)
    if crop:
        wide, tall = box[2] - box[0], box[3] - box[1]
        box = np.array([box[0] + crop[0] * wide, box[1] + crop[1] * tall,
                        box[0] + crop[2] * wide, box[1] + crop[3] * tall])

    raw = cleared(Image.open(raw_path(name)))
    only = Image.fromarray((grown(mask, 1) * 255).astype(np.uint8)).resize(raw.size, Image.NEAREST)
    alpha = np.minimum(np.asarray(raw.getchannel('A')), np.asarray(only))
    raw.putalpha(Image.fromarray(alpha))
    scale = raw.width / sheet.width
    cut = raw.crop(tuple(int(edge * scale) for edge in box))

    margin = 14
    alone = Image.new('RGB', (cut.width + 2 * margin, cut.height + 2 * margin), MAGENTA)
    alone.paste(cut.convert('RGB'), (margin, margin), cut.getchannel('A'))
    stem = f'hill-{name}-{index}-{gap}' + (''.join(f'-{share}' for share in crop) if crop else '')
    path = CACHE / f'{stem}.png'
    alone.save(path)

    return trimmed(painting(str(path), max(4, round(width * alone.width / cut.width)), colours))


def without_strays(picture, smallest=4, holes=1):
    """Specks that hang free of the thing are dropped, and pinholes in it, up to `holes` pixels,
    closed with the colour over them."""
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    smallest = max(smallest, (labels > 0).sum() // 90)
    for label in range(1, count + 1):
        mine = labels == label
        if mine.sum() < smallest:
            pixels[mine] = 0

    open_air, count = labelled(np.pad(pixels[..., 3] == 0, 1, constant_values=True))
    open_air = open_air[1:-1, 1:-1]
    for label in range(1, count + 1):
        spots = np.argwhere(open_air == label)
        if len(spots) <= holes:
            for y, x in spots:
                if y:
                    pixels[y, x] = pixels[y - 1, x]

    return trimmed(Image.fromarray(pixels))


def _nearest(pixels, y, x, wanted, reach=2):
    """The colour nearest to a spot among the `wanted` pixels round it, by lightness."""
    top, left = max(y - reach, 0), max(x - reach, 0)
    near = (slice(top, y + reach + 1), slice(left, x + reach + 1))
    fine = pixels[near][wanted[near]]
    if not len(fine):
        return None

    return fine[np.abs(fine[:, :3].sum(1) - pixels[y, x, :3].sum()).argmin()]


def without_blush(picture, plant=False, reach=2):
    """No pink or purple rim: such a pixel takes the colour beside it. On a plant the backdrop left
    brown specks on the leaf tips too, which take the green beside them; its flowers are bright."""
    pixels = np.asarray(picture).astype(int)
    red, green, blue, alpha = pixels.transpose(2, 0, 1)
    solid = alpha > 0
    rim = solid & grown(~np.pad(solid, 1), 1)[1:-1, 1:-1]
    pink = solid & (red > green + 14) & (blue > green + 10)
    pink |= rim & (red > green + 18) & (blue >= green - 2) & (red > 90)
    pink |= rim & (red > green + 26) & (blue > green - 22) & (red > 160)
    out = pixels.copy()
    for y, x in zip(*np.nonzero(pink)):
        colour = _nearest(pixels, y, x, solid & ~pink)
        out[y, x] = colour if colour is not None else 0

    if plant:
        light = red * 0.3 + green * 0.59 + blue * 0.11
        leaf = solid & (green > red + 8)
        specks = solid & (red > green - 4) & (light < 150)
        if reach < 2:
            specks &= rim & (light > 60)
        for y, x in zip(*np.nonzero(specks)):
            colour = _nearest(pixels, y, x, leaf, reach)
            out[y, x] = colour if colour is not None else out[y, x]

    return Image.fromarray(out.astype(np.uint8))


def finished(picture, zone, plant=False, share=0.4, stone=False):
    """A lifted thing made ready to stand in its zone, but for its shadow. One of the zone's own
    `stone` takes the ground's colours, all of it or the share of its height over a sledge."""
    clean = without_blush(picture, plant) if plant else without_strays(without_blush(picture))
    look = toned(standing(clean, 0.2 if plant else share), zone)
    if not stone:
        return look

    rows = round(look.height * stone)
    ground = look.crop((0, 0, look.width, rows))
    look.paste(stony(ground, zone), (0, 0))

    return look


def standing(picture, share=0.4):
    """Cut at the foot until its last row carries it: no single toe under a flat base."""
    solid = np.asarray(picture)[..., 3] > 0
    counts = solid.sum(1)
    widest = counts[-8:].max()
    last = len(counts)
    while counts[last - 1] < share * widest:
        last -= 1

    return trimmed(picture.crop((0, 0, picture.width, last)))


def shadowed(picture, zone, rows=2):
    """Two or three rows of shade under it, which the game sinks into the ground (`sink`)."""
    canvas = Image.new('RGBA', (picture.width, picture.height + rows))
    canvas.alpha_composite(picture)

    solid = np.asarray(picture)[..., 3] > 0
    xs = np.nonzero(solid[-3:].any(0))[0]
    left, right = int(xs.min()), int(xs.max()) + 1
    dark = ZONES[zone]['dark']
    pixels = np.asarray(canvas).copy()
    for row in range(rows):
        inset = row * 2
        for x in range(left + inset, right - inset):
            checker = (x + row) % 2 == 0
            near_end = min(x - left, right - 1 - x) < 2 + row
            alpha = 90 if near_end or (row == rows - 1 and checker) else 150
            pixels[picture.height + row, x] = (*dark, alpha)

    return Image.fromarray(pixels)


def region(name, box, width=None, colours=16):
    """The biggest thing inside a box of the sheet's own pixels, for things that touch another."""
    sheet = painting(name)
    if width is None:
        cut = sheet.crop(box)
    else:
        raw = cleared(Image.open(raw_path(name)))
        scale = raw.width / sheet.width
        cut = raw.crop(tuple(int(edge * scale) for edge in box))
        alone = Image.new('RGB', (cut.width + 28, cut.height + 28), MAGENTA)
        alone.paste(cut.convert('RGB'), (14, 14), cut.getchannel('A'))
        path = CACHE / f'hill-{name}-{"-".join(map(str, box))}.png'
        alone.save(path)
        cut = painting(str(path), round(width * alone.width / cut.width), colours)

    pixels = np.asarray(cut).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    biggest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    pixels[labels != biggest] = 0

    return trimmed(Image.fromarray(pixels))


def mirrored(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)
