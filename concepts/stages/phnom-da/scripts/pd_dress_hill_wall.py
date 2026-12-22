"""What is set into the hill's bare faces: roots, dripstone, a socket and the marks of
`pd_dress_hill_marks.py`. None stands on the ground, so none has a shade under it."""
import numpy as np
from PIL import Image

from pd_art import graded, labelled, painting, trimmed
from pd_dress_hill_lift import lift, without_blush, without_strays
from pd_dress_hill_marks import crack, creeper, moss
from pd_dress_hill_tone import DRIPSTONE, RAMPS, ZONES, ramped, toned


def kept(picture, wanted, smallest=22):
    """Only the pixels of a wanted colour, without the crumbs that share it; of
    roots, without the leaves that grow between them."""
    pixels = np.asarray(picture).copy()
    keep = wanted(*pixels[..., :3].astype(int).transpose(2, 0, 1))
    labels, count = labelled(keep)
    for label in range(1, count + 1):
        mine = labels == label
        leafy = (pixels[mine, 0].astype(int) - pixels[mine, 1]).mean() < 22 and mine.sum() < 90
        if mine.sum() < smallest or (leafy and wanted is is_root):
            keep[mine] = False
    pixels[~keep] = 0

    return trimmed(Image.fromarray(pixels))


# a root is never the brightest thing on its wall
ROOT_SHADE = (0.84, 0.84, 0.82)


def is_root(red, green, blue):
    light = red * 0.3 + green * 0.59 + blue * 0.11

    return (light > 74) & (red - green < 52) & (red > green + 8) & (green - blue > 14)


def is_drip(red, green, blue):
    return (red * 0.3 + green * 0.59 + blue * 0.11 > 118) & (red - blue > 34)


def undercut(picture, zone):
    """A dark edge on its right and under it, so it stands off the wall it grows on."""
    pixels = np.asarray(picture)
    solid = np.pad(pixels[..., 3] > 0, ((0, 1), (0, 1)))
    out = np.pad(pixels, ((0, 1), (0, 1), (0, 0))).copy()
    edge = np.zeros_like(solid)
    edge[1:, 1:] |= solid[:-1, :-1]
    edge[:, 1:] |= solid[:, :-1]
    out[edge & ~solid] = (*ZONES[zone]['dark'], 190)

    return Image.fromarray(out)


def shaft(name, box, wanted, zone):
    """A growth off the painted shaft's wall, freed of the wall by its colour."""
    piece = kept(painting(name, None, 48, keyed=False).crop(box), wanted)
    look = ramped(piece, DRIPSTONE) if wanted is is_drip else graded(toned(piece, zone), ROOT_SHADE)

    return undercut(look, zone)


def rooted():
    """Roots of whatever grows on the terraces."""
    return {'terrace-roots-3': shaft('shaft-quarry', (76, 62, 112, 119), is_root, 'terrace')}


def dripping():
    boxes = {
        '0': ('shaft-quarry', (22, 218, 45, 273)),
        '1': ('shaft-quarry', (108, 218, 146, 273)),
        '2': ('shaft-quarry', (80, 218, 102, 262)),
        '3': ('shaft-quarry', (44, 218, 58, 246)),
    }

    return {f'cave-flow-{key}': shaft(*box, is_drip, 'cave') for key, box in boxes.items()}


def hollowed(picture, colours, limit=52):
    """A painted black opening gets a bed: `colours` from its top row to its foot."""
    pixels = np.asarray(picture).copy()
    black = (pixels[..., 3] > 0) & (pixels[..., :3].max(-1) < limit)
    labels, count = labelled(black)
    biggest = max(range(1, count + 1), key=lambda label: (labels == label).sum())
    mine = labels == biggest
    rows = np.nonzero(mine.sum(1) > mine.sum(1).max() / 2)[0]
    columns = np.nonzero(mine.sum(0) > mine.sum(0).max() / 2)[0]
    box = (slice(rows[0], rows[-1] + 1), slice(columns[0], columns[-1] + 1))
    mine[:] = False
    mine[box] = pixels[box][..., :3].max(-1) < limit * 2
    ys = np.nonzero(mine)[0]
    top, tall = ys.min(), np.ptp(ys) + 1
    for y, x in zip(*np.nonzero(mine)):
        band = min((y - top) * len(colours) // tall, len(colours) - 1)
        pixels[y, x] = (*colours[band], 255)

    return Image.fromarray(pixels), mine


def socket():
    """A beam hole of the quarry, off the painted pier."""
    piece = lift('foot-near', 0, 24, 16, crop=(0.36, 0.71, 1, 0.98))
    done = ramped(without_strays(without_blush(piece)), RAMPS['cut'][:7])

    return hollowed(done, [(42, 16, 16), (56, 20, 17), (76, 27, 18)], 62)[0]


def marks():
    out = {'cut-crack-1': crack('cut', 26, 6), 'cave-crack-1': crack('cave', 26, 12), 'cave-moss-1': moss(24, 9, 12)}
    for i, (wide, tall) in enumerate(((15, 6), (24, 9), (34, 13))):
        out[f'cut-moss-{i}'] = moss(wide, tall, 5 + i)

    for zone, seed in {'cut': 3, 'terrace': 13}.items():
        for i, (wide, tall) in enumerate(((12, 16), (18, 26), (26, 38))):
            out[f'{zone}-creeper-{i}'] = creeper(wide, tall, seed + i)

    return out


def walls():
    return {
        **rooted(),
        **dripping(),
        **marks(),
        'cut-socket': socket(),
    }
