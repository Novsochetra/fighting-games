"""One small set of colours for each place of the mission, and no loose pixels.
`~/flux3-env/bin/python -B pb_true_pixels.py <zones-of.json> [--write]` reads which zone uses which picture
(tools/zones-of.mjs), finds each place's colours and gives its pictures those."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve()
ART = HERE.parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/phnom-banan'
OUT = HERE.parents[1] / 'palettes'
LEVEL = 256
# the first zone that shows a picture gives it its colours
COLOURS = {'river': 64, 'bridge': 64, 'stair': 64, 'shrine': 64, 'deep': 64, 'towers': 56}
# a strong colour is rare in a painting and is what the eye goes to: it counts for more than its size
ACCENT = 8
RARE = 12
OWN = {'sh-': 'shrine', 'zs-': 'shrine', 'cv-': 'shrine', 'dp-': 'deep', 'tw-': 'towers', 'st-': 'stair', 'cliff': 'stair',
       'naga': 'stair', 'gallery': 'stair', 'frangipani': 'stair', 'deep': 'deep', 'evening': 'towers', 'towers': 'towers',
       'shrine': 'shrine', 'hill-br': 'bridge', 'hill': 'river', 'bridge': 'bridge', 'br-': 'bridge', 'river': 'river', 'rb-': 'river', 'valley': 'stair', 'stair': 'stair'}
# light, water and flames keep their own few colours: they are drawn over everything
# a sky is one soft ramp that a zone's own colours would break: each has a small set of its own
SKIES = {'river-plate': 24, 'br-plate': 24, 'valley-plate': 32, 'evening-sky': 24, 'evening-clouds': 16}
# what stands far off is pale with haze, and near colours would grey it: each place's distance has its own set
FAR = {'river': ('river-far', 'river-mid', 'river-shore', 'hill-'), 'bridge': ('br-far', 'br-mid', 'bridge-far', 'bridge-mid', 'hill-br'),
       'stair': ('st-far', 'st-mid', 'stair-far', 'stair-mid', 'stair-towers', 'cliff-spurs'),
       'shrine': ('shrine-hall', 'shrine-haze', 'shrine-falls', 'shrine-day'),
       'deep': ('deep-dusk', 'deep-far', 'deep-haze', 'deep-columns'), 'towers': ('evening-five', 'evening-plain', 'towers-five', 'towers-plain')}
FAR_COLOURS = 40
LEFT_ALONE = ('fx/', 'glow-halo')
GRAIN = 0.11


def oklab(rgb):
    part = rgb.astype(float) / 255
    line = np.where(part <= 0.04045, part / 12.92, ((part + 0.055) / 1.055) ** 2.4)
    cone = np.cbrt(line @ np.array([[0.4122214708, 0.2119034982, 0.0883024619], [0.5363325363, 0.6806995451, 0.2817188376],
                                    [0.0514459929, 0.1073969566, 0.6299787005]]))

    return cone @ np.array([[0.2104542553, 1.9779984951, 0.0259040371], [0.793617785, -2.428592205, 0.7827717662],
                            [-0.0040720468, 0.4505937099, -0.808675766]])


def place_of(name, zones):
    base = name.split('/')[-1]
    own = next((place for start, place in OWN.items() if base.startswith(start)), None)

    return own or (zones[0] if zones else 'river')


def read(name):
    return np.asarray(Image.open(ART / f'{name}.png').convert('RGBA')).copy()


def weighed_of(pictures):
    """every colour of the pictures and how much it counts: a small thing's colours count for more than its size"""
    tally = {}
    for values in pictures:
        seen, count = np.unique(values[values[..., 3] > 0][:, :3], axis=0, return_counts=True)
        share = len(seen) and count.sum() ** 0.6 / count.sum()
        for colour, times in zip(map(tuple, seen), count):
            tally[colour] = tally.get(colour, 0) + times * share

    return np.array(list(tally)), np.array(list(tally.values()))


def nearest(lab, inks):
    out = np.empty(len(lab), int)
    for start in range(0, len(lab), 20000):
        part = lab[start:start + 20000]
        out[start:start + 20000] = ((part[:, None] - inks[None]) ** 2).sum(-1).argmin(1)

    return out


def grown(lab, inks, many, weight):
    while len(inks) < many:
        far = ((lab[:, None] - inks[None]) ** 2).sum(-1).min(1)
        inks = np.vstack([inks, lab[np.argmax(far * weight)]])

    return inks


def palette_of(names, many):
    return chosen_from(*weighed_of([read(name) for name in names]), many)


def chosen_from(colours, weight, many):
    """k-means from far-apart starts; each ink ends as a colour the paintings really hold"""
    lab = oklab(colours)
    weight = weight * (1 + ACCENT * np.hypot(lab[:, 1], lab[:, 2])) ** 2
    inks = lab[[np.argmax(weight)]]
    inks = grown(lab, inks, many - RARE, weight ** 0.35)

    for _ in range(40):
        mine = nearest(lab, inks)
        for ink in range(len(inks)):
            own = mine == ink
            if own.any():
                inks[ink] = np.average(lab[own], axis=0, weights=weight[own])

    # what the means passed over: a flower, a glint, the water of one basin
    inks = grown(lab, inks, many, weight ** 0.12)
    found = np.unique(((inks[:, None] - lab[None]) ** 2).sum(-1).argmin(1))
    chosen = colours[found]

    return chosen[np.argsort(oklab(chosen)[:, 0])]


def neighbours(index):
    padded = np.pad(index, 1, constant_values=-1)
    tall, wide = index.shape

    return np.stack([padded[y:y + tall, x:x + wide] for y in range(3) for x in range(3) if (y, x) != (1, 1)])


def settled(index, inks, grain=GRAIN, passes=2):
    """a lone pixel near a neighbour's colour is grain and takes it; one far off is a drawn glint or line and stays"""
    for _ in range(passes):
        near = neighbours(index)
        lone = (index >= 0) & ((near == index).sum(0) == 0)
        for y, x in np.argwhere(lone):
            found = np.unique(near[:, y, x][near[:, y, x] >= 0])
            if len(found):
                far = np.sqrt(((inks[found] - inks[index[y, x]]) ** 2).sum(-1))
                if far.min() <= grain:
                    index[y, x] = found[far.argmin()]

    return index


def lone_share(values):
    packed = values[..., 0] * LEVEL ** 2 + values[..., 1].astype(int) * LEVEL + values[..., 2]
    index = np.where(values[..., 3] > 0, packed, -1)

    return ((index >= 0) & ((neighbours(index) == index).sum(0) == 0)).sum() / max(1, (index >= 0).sum())


def redrawn(values, chosen):
    solid = values[..., 3] > 0
    index = np.full(solid.shape, -1)
    inks = oklab(chosen)
    index[solid] = nearest(oklab(values[solid][:, :3]), inks)
    out = values.copy()
    out[solid, :3] = chosen[settled(index, inks)][solid]

    return out


def swatch(chosen, place):
    side, across = 24, 16
    sheet = Image.new('RGB', (across * side, -(-len(chosen) // across) * side), '#111')
    for i, colour in enumerate(chosen):
        sheet.paste(tuple(int(part) for part in colour), (i % across * side, i // across * side, (i % across + 1) * side,
                                                         (i // across + 1) * side))
    sheet.save(OUT / f'{place}.png')
    (OUT / f'{place}.txt').write_text('\n'.join('#%02x%02x%02x' % tuple(colour) for colour in chosen) + '\n')


def skies(write):
    for name, many in SKIES.items():
        chosen = palette_of([name], many)
        swatch(chosen, name)
        if write:
            better = redrawn(read(name), chosen.astype(np.uint8))
            Image.fromarray(better).save(ART / f'{name}.png', optimize=True)


def groups(zones):
    """the pictures of each place: what is far off, then the rest"""
    for place, many in COLOURS.items():
        names = [name for name, where in zones.items()
                 if not name.startswith(LEFT_ALONE) and name not in SKIES and place_of(name, where) == place]
        far = [name for name in names if name.startswith(FAR[place])]
        yield f'{place}-far', FAR_COLOURS, far
        yield place, many, [name for name in names if name not in far]


def main(used, write):
    OUT.mkdir(exist_ok=True)
    zones = json.loads(Path(used).read_text())
    skies(write)
    for place, many, names in groups(zones):
        shown = [name for name in names if zones[name]] or names
        chosen = palette_of(shown, many)
        swatch(chosen, place)
        before, after = [], []
        for name in names:
            values = read(name)
            better = redrawn(values.astype(np.uint8), chosen.astype(np.uint8))
            before.append(lone_share(values.astype(int)))
            after.append(lone_share(better.astype(int)))
            if write:
                Image.fromarray(better).save(ART / f'{name}.png', optimize=True)

        print(f'{place}: {len(names)} pictures, {len(chosen)} colours, alone {np.mean(before):.1%} -> {np.mean(after):.1%}', flush=True)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
