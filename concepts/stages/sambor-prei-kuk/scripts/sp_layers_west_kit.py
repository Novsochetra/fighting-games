"""What the scenery of the western zones (forest, raft, moat, ravine) is put together with: strips joined
on the seam that shows least, air laid over far things, feet hidden in undergrowth, ends that crumble.
"""
from functools import cache

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import FOLDERS, keyed, onto, palette_of, save, shrunk

HEIGHT = 216
FOLDER = 'backdrops/sambor-prei-kuk'


def raw_path(name):
    return next(path for folder in FOLDERS if (path := folder / f'sp-{name}_00001_.png').exists())


def rgba(picture):
    return np.asarray(picture.convert('RGBA')).astype(float)


def image(values):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def turned(picture):
    return picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def unrimmed(picture, reach=2):
    # what is left of the pink ground at an edge takes the colour of the clean paint beside it
    values = rgba(picture)
    solid = values[..., 3] > 0
    red, green, blue = (values[..., i] for i in range(3))
    near = solid & ~ndimage.binary_erosion(solid, np.ones((3, 3)), iterations=reach)
    stained = near & (red > green + 20) & (blue > green - 6)
    _, (rows, columns) = ndimage.distance_transform_edt(~(solid & ~stained), return_indices=True)
    values[stained] = values[rows, columns][stained]

    return image(values)


@cache
def sheet(name):
    return unrimmed(keyed(f'sp-{name}'))


def alone(cut):
    # the biggest thing in a box, without what reaches in from its neighbours
    values = rgba(cut)
    labels, count = ndimage.label(values[..., 3] > 0, np.ones((3, 3)))
    sizes = np.bincount(labels.ravel())[1:]
    beside = [i + 1 for i in range(count) if (labels[:, 0] == i + 1).any() or (labels[:, -1] == i + 1).any()]
    values[np.isin(labels, [i for i in beside if i != sizes.argmax() + 1])] = 0

    return image(values)


def piece(name, box, height=None):
    # one thing of a sheet at its own size (`box` in the painting's raw pixels), or `height` tall
    whole = sheet(name)
    raw = Image.open(raw_path(name)).size
    across, down = whole.width / raw[0], whole.height / raw[1]
    left, top, right, bottom = (round(box[0] * across), round(box[1] * down), round(box[2] * across), round(box[3] * down))
    cut = alone(whole.crop((left, top, right, bottom)))
    cut = cut.crop(cut.getchannel('A').getbbox())

    return shrunk(onto(cut, palette_of([cut], 24)), height=height) if height and height < cut.height else cut


def hazed(picture, colour, share, foot=0.0):
    # `foot` more toward the last row: the dust that lies low
    values = rgba(picture)
    amount = share + foot * np.linspace(0, 1, picture.height)[:, None] ** 2
    values[..., :3] += (np.array(colour) - values[..., :3]) * np.clip(amount, 0, 1)[..., None] * (values[..., 3:] > 0)

    return image(values)


def dusted(picture, colour, share, rows):
    # the air that stands low behind the fight: from no veil at the first of `rows` to `share` at the last
    values = rgba(picture)
    down = np.clip((np.arange(picture.height) - rows[0]) / (rows[1] - rows[0]), 0, 1)[:, None, None]
    values[..., :3] += (np.array(colour) - values[..., :3]) * share * down * (values[..., 3:] > 0)

    return image(values)


def toned(picture, light=1.0, colour=1.0, tint=(255, 255, 255)):
    values = rgba(picture)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = (grey + (values[..., :3] - grey) * colour) * light * np.array(tint) / 255

    return image(values)


def seam_between(left, right):
    # the column of each row where two overlapping pictures differ least, one step a row at most
    cost = np.abs(left[..., :3] - right[..., :3]).sum(axis=2) + np.abs(left[..., 3] - right[..., 3]) * 3
    paths = cost.copy()
    for y in range(1, len(cost)):
        before = np.pad(paths[y - 1], 1, constant_values=np.inf)
        paths[y] += np.minimum(np.minimum(before[:-2], before[1:-1]), before[2:])

    seam = [int(paths[-1].argmin())]
    for y in range(len(cost) - 2, -1, -1):
        low = max(0, seam[-1] - 1)
        seam.append(low + int(paths[y, low:seam[-1] + 2].argmin()))

    return np.array(seam[::-1])


def shuffled(count, seed):
    # endless picks, never the same twice running nor the one before last
    rng, last = np.random.default_rng(seed), []
    while True:
        pick = int(rng.choice([i for i in range(count) if i not in last[-min(2, count - 1):]]))
        last.append(pick)
        yield pick


def quilted(parts, width, overlap=12, seed=1):
    # parts of one height laid in a shuffled row, each cut into the one before it along the seam least seen
    picks = shuffled(len(parts), seed)
    out = rgba(parts[next(picks)])
    while out.shape[1] < width:
        values = rgba(parts[next(picks)])
        seam = seam_between(out[:, -overlap:], values[:, :overlap])
        keep = np.arange(overlap)[None] < seam[:, None]
        middle = np.where(keep[..., None], out[:, -overlap:], values[:, :overlap])
        out = np.concatenate([out[:, :-overlap], middle, values[:, overlap:]], axis=1)

    return image(out[:, :width])


def stacked(upper, lower, overlap=10):
    # one strip under another, joined level on the seam least seen
    top, bottom = (rgba(part).transpose(1, 0, 2) for part in (upper, lower))
    seam = seam_between(top[:, -overlap:], bottom[:, :overlap])
    keep = np.arange(overlap)[None] < seam[:, None]
    middle = np.where(keep[..., None], top[:, -overlap:], bottom[:, :overlap])
    out = np.concatenate([top[:, :-overlap], middle, bottom[:, overlap:]], axis=1)

    return image(out.transpose(1, 0, 2))


def broken(picture, side='left', reach=26, course=5, seed=4):
    # a wall's end fallen away in steps of whole courses, further the higher
    values, rng = rgba(picture), np.random.default_rng(seed)
    height = picture.height
    for top in range(0, height, course):
        gone = int(reach * (1 - top / height) ** 1.4 + rng.integers(0, 7))
        span = slice(0, gone) if side == 'left' else slice(picture.width - gone, picture.width)
        values[top:top + course, span] = 0

    return image(values)


def repeated(picture, width, shift=0):
    out = Image.new('RGBA', (width, picture.height))
    for x in range(-(shift % picture.width), width, picture.width):
        out.paste(picture, (x, 0))

    return out


def crumbled(picture, reach, side='right', seed=5):
    # one end of a strip thins out ragged, sooner at the top, so it is never an upright line
    values = rgba(picture)
    rows = np.arange(picture.height) / max(1, picture.height - 1)
    noise = np.convolve(np.random.default_rng(seed).normal(0, 1, picture.height + 10), np.ones(5) / 5, 'same')[5:-5]
    cut = np.clip(reach * (1 - rows) + noise * reach * 0.25, 0, reach * 1.3)
    columns = np.arange(picture.width)[None]
    columns = columns if side == 'left' else picture.width - 1 - columns
    values[columns < cut[:, None]] = 0

    return image(values)


def lead(parallax):
    # a layer whose left edge stands on the screen's left as its zone starts already shows while the
    # zone before it fades: it is painted this much further to the left (`shiftX` in the scene)
    return round(parallax * 534)


def strip(width, items, height=HEIGHT, start=0):
    # (picture, x, foot row): the picture's last row stands on the foot row; what falls outside is cut.
    # `start` columns lie to the left of x 0; a picture with x None is as wide as the strip
    out = Image.new('RGBA', (width + start, height))
    for picture, x, foot in items:
        x = 0 if x is None else x + start
        whole = Image.new('RGBA', out.size)
        whole.paste(picture, (round(x), round(foot) + 1 - picture.height))
        out.alpha_composite(whole)

    return out


def folded(picture, colours=32, keep=None):
    # `keep`: a landmark whose own colours a wide green or grey strip would crowd out gets eight of them
    if keep is None:
        return onto(picture, palette_of([picture], colours))

    return onto(picture, np.concatenate([palette_of([picture], colours - 8), palette_of([keep], 8)]))


def finished(picture, name, colours=32, keep=None, top=0):
    # `top`: a picture with nothing over that row is kept from there down (`offsetY` in the scene)
    done = folded(picture, colours, keep)
    if top:
        painted = done.getchannel('A').getbbox()[1]
        if painted < top:
            raise ValueError(f'{name} is painted from row {painted}, over row {top}')

        done = done.crop((0, top, done.width, done.height))

    save(done, f'{FOLDER}/{name}.png', colours)

    return done
