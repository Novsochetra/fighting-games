"""No loose pixels on Phnom Banan's boat and its props, and one colour set for each: a prop takes the
colours of the zone it stands in, and a lone pixel takes a neighbour's colour. Nothing is painted.
`~/flux3-env/bin/python -B pb_true_raiders.py [--write]`, after any script that makes one of them. The
three raiders and the thrown pot do not come here: Pixelize makes theirs (pb_raider_sheet.py)."""
import sys

import numpy as np
from PIL import Image

from pb_art import GAME
from pb_true_pixels import OUT, neighbours, nearest, oklab

# the zone whose colour set each one takes
ZONED = {
    'boats/pb-raiders': 'bridge', 'lake/pb-span': 'bridge', 'lake/pb-planks': 'river',
    'lake/pb-breakables': 'river', 'lake/pb-barricade': 'stair', 'lake/pb-boulder': 'stair',
    'lake/pb-cliff-planks': 'shrine', 'props/doors/phnom-banan': 'towers',
    'props/doors/phnom-banan-out': 'towers',
}
# a lone pixel this much lighter than all round it is a glint or an eye, and stays
GLINT = 0.14


def is_glint(light, mine, around):
    return light[mine] - light[around].max() > GLINT


def joined(index, inks, passes=4):
    """Each lone pixel takes the neighbour's colour nearest its own, one at a time so two never swap."""
    for _ in range(passes):
        padded = np.pad(index, 1, constant_values=-1)
        lone = (index >= 0) & ((neighbours(index) == index).sum(0) == 0)
        for y, x in np.argwhere(lone):
            window = padded[y:y + 3, x:x + 3].ravel()
            around = np.delete(window, 4)
            around = around[around >= 0]
            mine = padded[y + 1, x + 1]
            if len(around) and mine not in around and not is_glint(inks[:, 0], mine, around):
                found, times = np.unique(around, return_counts=True)
                far = np.sqrt(((inks[found] - inks[mine]) ** 2).sum(-1))
                index[y, x] = padded[y + 1, x + 1] = found[(far - 0.02 * times).argmin()]

    return index


def lone_share(index):
    lone = (index >= 0) & ((neighbours(index) == index).sum(0) == 0)

    return lone.sum() / max(1, (index >= 0).sum())


def zone_set(zone):
    text = (OUT / f'{zone}.txt').read_text().split()

    return np.array([[int(line[at:at + 2], 16) for at in (1, 3, 5)] for line in text])


def cleaned(values, chosen):
    """The picture in `chosen` with no lone pixels, and the share before and
    after."""
    solid = values[..., 3] > 0
    colours, own = np.unique(values[solid][:, :3], axis=0, return_inverse=True)
    before = np.full(solid.shape, -1)
    before[solid] = own.ravel()
    inks = oklab(chosen)
    index = np.full(solid.shape, -1)
    index[solid] = nearest(oklab(colours), inks)[own.ravel()]
    index = joined(index, inks)

    out = np.zeros_like(values)
    out[solid, :3] = chosen[index[solid]]
    out[solid, 3] = 255
    used = chosen[np.unique(index[solid])]

    return out, index, used, (lone_share(before), lone_share(index))


def saved(path, picture, index, colours):
    """Indexed stays indexed, its first colour clear, as the packer keeps a sheet."""
    if Image.open(path).mode != 'P':
        Image.fromarray(picture).save(path, optimize=True)
        return

    image = Image.fromarray((index + 1).astype(np.uint8), 'P')
    palette = [0, 0, 0, *(int(part) for colour in colours for part in colour)]
    image.putpalette(palette + [0] * (768 - len(palette)))
    image.save(path, transparency=0, optimize=True)


def redo(path, chosen, write):
    values = np.asarray(Image.open(path).convert('RGBA')).copy()
    picture, index, used, (before, after) = cleaned(values, chosen)
    if write:
        saved(path, picture, index, chosen)

    print(f'{path.name}: {len(used)} colours, alone {before:.1%} -> {after:.1%}')


def main(write):
    for name, zone in ZONED.items():
        redo(GAME / f'sprites/{name}.png', zone_set(zone), write)


if __name__ == '__main__':
    main('--write' in sys.argv)
