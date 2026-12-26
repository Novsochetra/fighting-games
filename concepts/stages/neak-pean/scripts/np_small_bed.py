"""The lake's floor under the clear water, and what has fallen on to it: the clear bed of
`rework/e-beds.png` as one strip that joins itself, the net of light on the tops of its stones, and
the drowned temple of `drowned-things.png`, in the painters' own colours under the water's tint.

    fx/lake-floor-0          512 x 52  sand and fallen stones; its sand's top is 40 rows down
    fx/lake-floor-light-0..7 512 x 52  added on the stones' lit tops
    dress/np-sunk-<name>     a fallen thing, its foot on the sand
    dress/np-weed-<a..c>-0..3, np-stems-low-0..3  the painted sway of `c-plants`

    ~/flux3-env/bin/python np_small_bed.py
"""
import numpy as np
from PIL import Image

import np_art
from np_art import BACKDROPS, graded, labelled, painting, save, trimmed
from np_small_cut import CHATGPT, REWORK, lifted, lifted_at
from np_water_light import lit, threads
from np_water_tools import long_runs

BEDS = REWORK / 'e-beds.png'
# the clear bed, the second strip of the sheet, in its own pixels
CLEAR = (441, 594)
PER = 3
WIDTH, CELL, FRAMES = 512, 128, 8
SURFACE = 40
# under the water the sand and stone lose a little warmth
SUNK = (0.9, 0.98, 0.98)
# what stands out of it is dull and wet with age, or it lies yellow before the grey banks: so many rows
AGED, OVER = (0.86, 0.85, 0.76), 24
# and the bleached trunk is dark with what it has drunk
SODDEN = (0.56, 0.62, 0.52)

DROWNED = CHATGPT / 'drowned-things.png'
# each thing's box in the sheet and its width in the game
THINGS = {
    'drum': ((26, 340, 232, 496), 30),
    'finial': ((264, 332, 428, 494), 22),
    'lintel': ((458, 372, 820, 494), 50),
    'jar': ((848, 354, 1058, 500), 26),
    'blocks': ((1716, 378, 1924, 498), 30),
}


C_PLANTS = REWORK / 'c-plants.png'
EELGRASS = [(264, 164, 392, 330), (552, 168, 702, 330), (842, 168, 1012, 330), (1140, 168, 1274, 330)]
# each plant: its painting, the boxes of its four frames and its height in the game
PLANTS = {
    'weed-a': (C_PLANTS, [(234, 24, 424, 138), (528, 28, 722, 138), (824, 34, 1016, 138), (1116, 28, 1298, 138)], 14),
    'weed-b': (C_PLANTS, EELGRASS, 22),
    'weed-c': (C_PLANTS, [(216, 794, 424, 996), (514, 796, 728, 998), (812, 798, 1032, 996), (1112, 794, 1320, 996)],
               30),
    'stems-low': (C_PLANTS, [(220, 538, 428, 774), (516, 544, 730, 774), (808, 548, 1028, 774),
                             (1110, 540, 1316, 774)], 22),
}
# how many columns short each row of the trunk's broken end is
BREAK = [9, 9, 7, 8, 5, 6, 3, 1, 0, 2, 5, 8, 9, 6, 3, 2, 4, 7, 5, 1, 0, 2, 6, 8, 7, 4, 3]


def strip():
    """The clear bed on its own pixels, turned sideways so that a span cut every 128 columns cuts as
    little stone as it can."""
    crop = Image.open(BEDS).convert('RGB').crop((0, CLEAR[0], 1536, CLEAR[1]))
    path = np_art.CACHE / 'e-beds-clear.png'
    np_art.CACHE.mkdir(parents=True, exist_ok=True)
    crop.save(path)
    picture = np.asarray(painting(str(path), width=WIDTH, colours=32))
    solid = picture[..., 3] > 0
    heights = solid.sum(0)
    shift = min(range(CELL), key=lambda at: sum(heights[(at + block * CELL) % WIDTH] for block in range(WIDTH // CELL)))

    return dry_tops(graded(Image.fromarray(unlined(calmed(np.roll(picture, -shift, axis=1)))), SUNK))


def unlined(picture):
    """The painter's outline was kept over some of the stones only, as loose black bars on the lake."""
    out = picture.copy()
    solid = np.pad(out[..., 3] > 0, 1, constant_values=True)
    open_beside = ~(solid[:-2, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:])
    dark = out[..., :3] @ np.array([0.3, 0.59, 0.11]) < 42
    line = dark & open_beside
    line[SURFACE:] = False
    out[line] = 0

    return out


def dry_tops(floor):
    out = floor.copy()
    out.paste(graded(floor.crop((0, 0, floor.width, OVER)), AGED, saturation=0.66), (0, 0))

    return out


def calmed(picture):
    """The bed without its upright weed, whose dry stalks stood out of the water, and its brick as old
    as the stones beside it."""
    out = picture.copy()
    solid = out[..., 3] > 0
    solid[:SURFACE - 2] = long_runs(solid[:SURFACE - 2], 6)
    labels, count = labelled(solid)
    for label in range(1, count + 1):
        if (labels == label).sum() < 400:
            solid[labels == label] = False

    out[~solid] = 0
    colours = out[..., :3].astype(float)
    red = (colours[..., 0] > colours[..., 1] * 1.35)[..., None]
    grey = colours @ np.array([0.3, 0.59, 0.11])
    aged = grey[..., None] * np.array([1.2, 0.98, 0.78])
    out[..., :3] = np.clip(np.where(red, 0.3 * colours + 0.7 * aged, colours), 0, 255)

    return out


def lit_tops(floor):
    """The pale upper faces of the stones: what the ripples' light falls on."""
    pixels = np.asarray(floor).astype(int)
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    stone = pixels[..., 0] >= pixels[..., 1] - 2
    tops = (pixels[..., 3] > 0) & stone & (light > 96)
    tops[SURFACE + 4:] = False

    return tops


def glow(tops, frame):
    height = tops.shape[0]
    net = threads(frame / FRAMES, 131, (WIDTH, height * 2), (17, 5))[height // 2 : height // 2 + height]

    return lit(net * tops * 0.6)


def floor_pictures():
    floor = strip()
    tops = lit_tops(floor)

    return {'fx/lake-floor-0': floor,
            **{f'fx/lake-floor-light-{frame}': glow(tops, frame) for frame in range(FRAMES)}}


def thing(name):
    box, width = THINGS[name]

    return graded(lifted(DROWNED, box, wide=width, colours=20), SUNK)


def fallen_trunk():
    """The gallop's own dead trunk lying on its side, its root end broken into points."""
    standing = Image.open(BACKDROPS / 'dress/drowned-trunk.png').convert('RGBA')
    lying = np.asarray(trimmed(standing.transpose(Image.Transpose.ROTATE_90)))[:27].copy()
    for row, short in enumerate(BREAK):
        lying[row, lying.shape[1] - short:] = 0

    return trimmed(Image.fromarray(lying))


def rooted(frames):
    """The frames on one canvas, their roots on one spot, so that only the leaves move."""
    roots = [int(np.nonzero(np.asarray(one)[-3:, :, 3])[1].mean()) for one in frames]
    left = max(roots)
    width = left + max(one.width - root for one, root in zip(frames, roots))
    out = []
    for one, root in zip(frames, roots):
        canvas = Image.new('RGBA', (width, max(frame.height for frame in frames)))
        canvas.paste(one, (left - root, canvas.height - one.height))
        out.append(canvas)

    return out


def plants():
    out = {}
    for name, (path, boxes, tall) in PLANTS.items():
        per = max(box[3] - box[1] for box in boxes) / tall
        frames = rooted([graded(lifted_at(path, box, per, colours=14), SUNK) for box in boxes])
        out.update({f'dress/np-{name}-{i}': frame for i, frame in enumerate(frames)})

    return out


def sunk_things():
    out = {name: thing(name) for name in THINGS}
    out['drum-tipped'] = trimmed(out['drum'].rotate(90, expand=True))
    out['trunk'] = graded(fallen_trunk(), SODDEN)

    return {f'dress/np-sunk-{name}': picture for name, picture in out.items()}


if __name__ == '__main__':
    for name, picture in {**floor_pictures(), **sunk_things(), **plants()}.items():
        save(picture, f'{name}.png')
        print(name, picture.size)
