"""A cut sheet taken apart into its things, and pictures folded onto one palette."""
import numpy as np
from PIL import Image

LINE = 60
WEIGHTS = np.array([0.3, 0.59, 0.11])


def runs_of(mask):
    """Every level run of solid pixels: its row, its first column, one past its last."""
    wide = mask.shape[1] + 1
    flat = np.pad(mask, ((0, 0), (0, 1))).ravel().astype(int)
    edges = np.flatnonzero(np.diff(np.concatenate([[0], flat, [0]])))
    starts, ends = edges[::2], edges[1::2]

    return starts // wide, starts % wide, ends % wide


def joined(rows, firsts, lasts):
    """The run each run belongs with, by touching (corners too) from row to row."""
    parent = list(range(len(rows)))

    def root(run):
        while parent[run] != run:
            parent[run] = parent[parent[run]]
            run = parent[run]

        return run

    above, below = 0, 0
    while below < len(rows) and above < len(rows):
        if rows[above] < rows[below] - 1:
            above += 1
        elif rows[above] >= rows[below]:
            below += 1
        else:
            if firsts[below] <= lasts[above] and firsts[above] <= lasts[below]:
                parent[root(below)] = root(above)

            above, below = (above + 1, below) if lasts[above] < lasts[below] else (above, below + 1)

    return [root(run) for run in range(len(rows))]


def labelled(mask):
    """Connected pieces, 8 ways, numbered from 1."""
    rows, firsts, lasts = runs_of(mask)
    labels = np.zeros(mask.shape, int)
    numbers = {}
    for run, whole in enumerate(joined(rows, firsts, lasts)):
        labels[rows[run], firsts[run]:lasts[run]] = numbers.setdefault(whole, len(numbers) + 1)

    return labels, len(numbers)


def grown(mask, by):
    out = mask.copy()
    for _ in range(by):
        spread = out.copy()
        spread[1:] |= out[:-1]
        spread[:-1] |= out[1:]
        spread[:, 1:] |= out[:, :-1]
        spread[:, :-1] |= out[:, 1:]
        out = spread

    return out


def in_reading_order(found):
    lines = []
    for item in sorted(found, key=lambda item: item[0][1]):
        _, top, _, bottom = item[0]
        if lines and top < lines[-1][0]:
            lines[-1][1].append(item)
        else:
            lines.append((bottom - (bottom - top) // 4, [item]))

    return [item for _, line in lines for item in sorted(line, key=lambda item: item[0][0])]


def pieces(image, join=1, share=0.01):
    """(box, picture) of every separate thing, row by row and left to right. Things nearer than twice
    `join` count as one; what is smaller than `share` of the biggest is dropped."""
    pixels = np.asarray(image.convert('RGBA'))
    solid = pixels[..., 3] > 0
    labels, count = labelled(grown(solid, join))
    labels = np.where(solid, labels, 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)[1:]

    found = []
    for label in np.flatnonzero(sizes >= share * sizes.max()) + 1:
        ys, xs = np.nonzero(labels == label)
        box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        alone = np.where((labels == label)[..., None], pixels, 0).astype(np.uint8)
        found.append((box, Image.fromarray(alone).crop(box)))

    return in_reading_order(found)


def trimmed(image):
    return image.crop(image.getchannel('A').getbbox())


def without_specks(image, smallest=6):
    pixels = np.asarray(image.convert('RGBA')).copy()
    labels, _ = labelled(pixels[..., 3] > 0)
    pixels[np.bincount(labels.ravel())[labels] < smallest] = 0

    return Image.fromarray(pixels)


def palette_of(images, colours):
    """One palette for everything that must sit together: k-means keeps twice as close as the octree."""
    pixels = [np.asarray(image.convert('RGBA')).reshape(-1, 4) for image in images]
    solid = np.concatenate([each[each[:, 3] > 0][:, :3] for each in pixels])
    strip = Image.fromarray(solid[None]).quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4)

    return np.array(strip.getpalette()[:colours * 3], float).reshape(-1, 3)


def onto(image, palette):
    """Every solid pixel in the nearest colour of `palette` (a ramp of bm_inks is one too)."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    colours, place = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    away = ((colours[:, None].astype(float) - palette[None]) ** 2).sum(-1)
    pixels[solid, :3] = palette[away.argmin(1)][place.reshape(-1)].round()

    return Image.fromarray(pixels)
