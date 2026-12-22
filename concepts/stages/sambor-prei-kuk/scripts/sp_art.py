"""What every Sambor Prei Kuk cut is made with: a painting read onto its own pixels, keyed there, cut into
pieces, folded to a palette, shrunk by whole colours and never blended, and saved once it passes.
"""
import sys
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

PIXELIZE = Path.home() / 'Documents/workspace/personal/pixel-ai-engine/pixelize/src'
sys.path.insert(0, str(PIXELIZE))
from pixelize.cuts import flexible_grid  # noqa: E402
from pixelize.repeat import pixel_size  # noqa: E402

PAINTED = Path.home() / 'ComfyUI-Shared/output'
FOLDERS = [PAINTED / 'sambor-prei-kuk', PAINTED / 'round-2/sambor-prei-kuk']
REPO = Path(__file__).resolve().parents[4]
GAME = REPO / 'apps/web/games/steel-and-dust-2/assets'
sys.path.insert(0, str(REPO / 'concepts/stages/banteay-srei-20/scripts'))
from bs_cut import olive_leaves, unpurpled  # noqa: E402
# distance from the ground's own colour that is still ground, and still ground when also pink
NEAR, NEAR_PINK = 60, 110
SKEW = 0.05
LINE = 60


def painting(name):
    return Image.open(next(path for folder in FOLDERS if (path := folder / f'{name}_00001_.png').exists())).convert('RGB')


# what the finder gets wrong, by eye and by the shape that must come out
PIXEL = {
    'sp-ledge-fig': 4.0, 'sp-raft-b': 6.2, 'sp-ravine-far': 2.7, 'sp-tile-fig-fringe-b': 4.5, 'sp-tile-fig-fringe': 3.0,
    'sp-tile-forest-fringe-b': 4.5, 'sp-tile-forest-fringe-c': 4.6, 'sp-tile-forest-fringe': 6.2,
    'sp-tile-terrace-blocks': 5.5, 'sp-tower-fig-b': 5.5, 'sp-bridge-rope-r2': 4.8, 'sp-fig-mid-r2b': 2.9,
    'sp-hide-dig-r2b': 4.7, 'sp-hide-fig-r2b': 4.4, 'sp-raft-r2': 7.7,
}


def inside(cuts, low, high):
    # the painted pixels whose middles lie between two raw lines
    middles = [(start + end) / 2 for start, end in zip(cuts, cuts[1:])]

    return slice(sum(at < low for at in middles), sum(at < high for at in middles))


@cache
def snapped(name):
    # one colour per pixel the painter meant: the median of the middle half of its cell
    image = painting(name)
    pixel = PIXEL.get(name)
    sizes = (pixel, pixel) if pixel else pixel_size(image)
    if sizes is None:
        raise ValueError(f'{name} has no pixels of its own: scale it with `soft`')

    columns, rows = flexible_grid(image, sizes)
    skew = (len(columns) - 1) / (len(rows) - 1) / (image.width / image.height) - 1
    if abs(skew) > SKEW:
        raise ValueError(f'{name} came out {skew:+.0%} skewed at {sizes}: add it to PIXEL')

    values = np.asarray(image)
    out = np.zeros((len(rows) - 1, len(columns) - 1, 3), np.uint8)
    for y, (top, bottom) in enumerate(zip(rows, rows[1:])):
        inset = (bottom - top) // 4
        band = values[top + inset:max(top + inset + 1, bottom - inset)]
        for x, (left, right) in enumerate(zip(columns, columns[1:])):
            side = (right - left) // 4
            cell = band[:, left + side:max(left + side + 1, right - side)]
            out[y, x] = np.median(cell.reshape(-1, 3), axis=0)

    return out, columns, rows


def pink(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (red - green > 80) & (blue - green > 40) & (red > 120)


def ground_rows(values, reach=3):
    # the ground's colour row by row, from the picture's two sides: some sheets change it halfway down
    sides = np.concatenate([values[:, :2], values[:, -2:]], axis=1)
    whole = np.median(sides[pink(sides)], axis=0)
    out = np.tile(whole, (len(values), 1))
    for y in range(len(values)):
        near = sides[max(0, y - reach):y + reach + 1]
        if pink(near).sum() >= 8:
            out[y] = np.median(near[pink(near)], axis=0)

    return out


def despilled(values):
    # one mixed pixel at an edge can stay plum: its blue comes down to its green
    solid = values[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(solid, structure=np.ones((3, 3)))
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    plum = edge & (blue > green + 16) & (red > green + 16)
    values[plum, 2] = green[plum]

    return values


def keyed(name, box=None, leaves=True):
    # `box` is in the painting's raw pixels, as the art review gives them
    values, columns, rows = snapped(name)
    distance = np.sqrt(((values.astype(float) - ground_rows(values)[:, None]) ** 2).sum(axis=2))
    clear = (distance < NEAR) | (pink(values) & (distance < NEAR_PINK))
    out = np.dstack([values, np.where(clear, 0, 255).astype(np.uint8)])
    out[clear] = 0
    if box:
        out = out[inside(rows, box[1], box[3]), inside(columns, box[0], box[2])]

    clean = unpurpled(despilled(out).astype(float))
    clean = olive_leaves(clean) if leaves else clean

    return Image.fromarray(np.clip(np.rint(clean), 0, 255).astype(np.uint8), 'RGBA')


def pieces(image, join=1, share=0.01):
    # (box, picture) of every separate thing, rows top to bottom, each left to right
    values = np.asarray(image)
    solid = values[..., 3] > 0
    grown = ndimage.binary_dilation(solid, iterations=join) if join else solid
    labels, count = ndimage.label(grown, np.ones((3, 3)))
    labels = np.where(solid, labels, 0)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    rows = []
    for label in [i + 1 for i, size in enumerate(sizes) if size >= share * sizes.max()]:
        ys, xs = np.nonzero(labels == label)
        box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        alone = values.copy()
        alone[labels != label] = 0
        rows.append((box, Image.fromarray(alone, 'RGBA').crop(box)))

    rows.sort(key=lambda found: found[0][1])
    lines = []
    for found in rows:
        if lines and found[0][1] < lines[-1][0]:
            lines[-1][1].append(found)
        else:
            lines.append((found[0][3] - (found[0][3] - found[0][1]) // 4, [found]))

    return [found for _, line in lines for found in sorted(line, key=lambda item: item[0][0])]


def palette_of(images, colours):
    # one palette for everything that must sit together: k-means keeps twice as close as the octree
    solid = np.concatenate([np.asarray(image)[np.asarray(image)[..., 3] > 0][:, :3] for image in images])
    strip = Image.fromarray(solid[None]).quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)

    return np.array(strip.getpalette()[:colours * 3], float).reshape(-1, 3)


def onto(image, palette):
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    flat = values[solid][:, :3].astype(float)
    nearest = [((flat[i:i + 4096, None] - palette[None]) ** 2).sum(axis=2).argmin(axis=1) for i in range(0, len(flat), 4096)]
    values[solid, :3] = palette[np.concatenate(nearest)]

    return Image.fromarray(values, 'RGBA')


def kept_lines(size, wanted):
    # a texture gives up or repeats lines of its plain middle, and is never scaled
    if wanted <= size:
        return [*range((wanted + 1) // 2), *range(size - wanted // 2, size)]

    middle = size // 2

    return [*range(middle), *range(middle - (wanted - size), size)]


def fitted(image, width, height):
    values = np.asarray(image)

    return Image.fromarray(values[np.ix_(kept_lines(image.height, height), kept_lines(image.width, width))], 'RGBA')


def shares(size, wanted):
    edges = np.linspace(0, size, wanted + 1)
    at = np.arange(size)

    return [np.clip(np.minimum(at + 1, high) - np.maximum(at, low), 0, 1) for low, high in zip(edges, edges[1:])]


def shrunk(image, width=None, height=None):
    # a folded picture made smaller: each pixel takes the colour most of its share holds, a dark line first
    scale = width / image.width if width else height / image.height
    if scale > 1:
        raise ValueError('this would enlarge the art: use it at its own size, or twice it')

    values = np.asarray(image)
    across = np.array(shares(image.width, max(1, round(image.width * scale))))
    down = np.array(shares(image.height, max(1, round(image.height * scale))))
    kinds, inverse = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    inverse = inverse.reshape(values.shape[:2])
    held = np.stack([down @ (inverse == kind) @ across.T for kind in range(len(kinds))])

    clear = kinds[:, 3] == 0
    dark = ~clear & (kinds[:, :3] @ (0.3, 0.59, 0.11) < LINE)
    paint = held[~clear].sum(axis=0)
    lined = held[dark].sum(axis=0) >= 0.45 * paint
    allowed = np.where(lined[None], dark[:, None, None], ~clear[:, None, None])
    out = kinds[np.where(allowed, held, -1).argmax(axis=0)]
    out[paint < 0.5 * held.sum(axis=0)] = 0

    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def soft(name, size, colours=48):
    # a far plate or a picture with no pixels of its own, as missions 17 to 20 made every plate
    image = painting(name).resize(size, Image.Resampling.LANCZOS).convert('RGBA')

    return onto(image, palette_of([image], colours)).convert('RGB')


def laid(width, items, height=216):
    # (picture, x, foot row) each, its last painted row on the foot row
    out = Image.new('RGBA', (width, height))
    for picture, x, foot in items:
        out.alpha_composite(picture, (x, max(0, foot + 1 - picture.height)), (0, max(0, picture.height - foot - 1)))

    return out


def save(image, relative, most=48):
    values = np.asarray(image.convert('RGBA'))
    solid = values[values[..., 3] > 0]
    problems = [
        (not set(np.unique(values[..., 3])) <= {0, 255}, 'half clear pixels'),
        (len(np.unique(solid, axis=0)) > most, f'more than {most} colours'),
        (pink(solid[:, :3]).any(), 'pink left'),
    ]
    if found := [text for bad, text in problems if bad]:
        raise ValueError(f'{relative}: {", ".join(found)}')

    path = GAME / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)
