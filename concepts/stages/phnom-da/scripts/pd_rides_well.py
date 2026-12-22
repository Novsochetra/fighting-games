"""Puts a ride's shaft together out of the hill's matters (pd_rides_shaft.py), without its marks."""
import numpy as np

import pd_kit_cave as cave_kit
from pd_kit_drips import skin, spikes
from pd_kit_matter import calmed
from pd_rides_matter import edges, lay_matter, near, noise, ramp
from pd_rides_shaft import band_of, in_opening

WALL = ('earth', 'stones', 'head', 'cave', 'lining')
CREAM = cave_kit.CREAM
MOSS = ramp('#1c2414', '#2e3a1c', '#475526', '#627034', '#848e46', '#a6aa5e')


def owners(shaft, all_matter):
    """Whose stone each pixel shows: the hill's earth behind, then what lies at the shaft's head, the
    cave's rock at its foot and the lining as a ring a block or three thick."""
    size = (shaft.height, shaft.width)
    owner = np.full(size, 'earth', dtype=object)
    place = all_matter['stones'][0]
    y, x = (np.clip(place[key], 0, size[i] - 1).astype(int) for i, key in enumerate(('y', 'x')))
    owner[noise((shaft.width, shaft.height), (46, 30), 33)[y, x] > 0.34] = 'stones'

    lowest, rough = shaft.head
    owner[band_of(shaft, all_matter['head'][0], lowest, shaft.foot + 99, 13, rough)] = 'head'
    owner[band_of(shaft, all_matter['cave'][0], *shaft.cave, 11, 14)] = 'cave'
    place = all_matter['lining'][0]
    row = np.clip(place['y'], 0, shaft.height - 1).astype(int)
    ring = np.abs(place['x'] - shaft.deck) < shaft.ring + 16 * noise((shaft.height, 8), (30, 8), 5)[0][row]
    owner[band_of(shaft, place, *shaft.lining, 12, 5) & ring] = 'lining'

    return owner


def gathered(all_matter, owner, key):
    """One field for the whole wall: each pixel's own matter's."""
    out = np.zeros(owner.shape)
    for name in WALL:
        mine = owner == name
        out[mine] = all_matter[name][0][key][mine]

    return out


def behind(shaft, tones, solid, up):
    """The wall behind the hero: a tone and more under the masses, softer in its marks, darkest in
    under their edges, with the light of the sky coming down the shaft from above."""
    middle = 2.9
    soft = middle + (tones - middle) * 0.72
    shade = 1.55 - np.interp(up, (shaft.dark[0], shaft.foot), (0, shaft.dark[1]))

    return soft - shade - near(solid, 15) * 1.2


def rim(tones, solid, over_light=1.5):
    """The masses' edges: lit where they face the light, a dark line where they turn from it."""
    ends = edges(solid)
    out = tones.copy()
    out[ends['left']] = np.maximum(out[ends['left']] + 1.3, 3.6)
    out[ends['over']] = np.maximum(out[ends['over']] + over_light, 4.2)
    out[ends['right'] | ends['under']] = 0.0

    return out


def lay_column(picture, spot, column, colours, less):
    """One column of a strip of tones, its first row at `spot`."""
    y, x = spot
    rows = np.flatnonzero(~np.isnan(column))
    there = y + rows
    rows, there = rows[(there >= 0) & (there < len(picture))], there[(there >= 0) & (there < len(picture))]
    steps = np.clip((column[rows] - less).round().astype(int), 0, len(colours) - 1)
    picture[there, x, :3] = colours[steps]


def lay_flowstone(picture, solid, owner):
    """The cave's cream skin over every edge that faces up, its stalactites under those that hang."""
    ends = edges(solid)
    cave = owner == 'cave'
    rock, cream = spikes((256, 32), 23)

    for y, x in zip(*np.nonzero(ends['under'] & cave)):
        lay_column(picture, (y + 1, x), rock[4:, x % 256], cave_kit.ROCK, 0.5)
        lay_column(picture, (y + 1, x), cream[4:, x % 256], CREAM, 0.5)

    fold = np.concatenate([skin(64, 77 + i) for i in range(picture.shape[1] // 64 + 1)], 1)
    for y, x in zip(*np.nonzero(ends['over'] & cave)):
        lay_column(picture, (y - 16, x), fold[:, x], CREAM, 0.4)

    return picture


def streaks(tones, owner, seed=21):
    """Water has run down the masonry for a thousand years: long dark stains, thin at their ends."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for _ in range(46):
        x, top = int(random.integers(4, width - 6)), int(random.integers(30, height - 240))
        long, wide = int(random.integers(24, 90)), int(random.integers(2, 7))
        for row in range(top, min(top + long, height)):
            share = (row - top) / long
            half = wide * (1 - share) / 2 + 0.5
            span = slice(max(round(x - half), 0), min(round(x + half), width))
            out[row, span] -= np.where(owner[row, span] != 'cave', 0.75 * (1 - share * 0.6), 0)

    return out


def lay_moss(shaft, picture, tones, owner, wants):
    """Moss and seepage green where the day reaches, thickest near the roots (`wants`, heights and how
    wet a spot must be there). It holds in the joints and on what lies over them, never across a
    stone's face."""
    height, width = tones.shape
    up = (shaft.foot - np.arange(height))[:, None]
    wet = noise((width, height), (34, 22), 61) + noise((width, height), (4, 3), 62) * 0.55
    joint = tones < np.roll(tones, 3, 0) - 0.9
    held = joint | np.roll(joint, -1, 0) | np.roll(joint, -2, 0)
    grows = (wet > np.interp(up, *wants)) & (owner != 'cave') & held
    steps = np.clip((tones + 0.9).round().astype(int), 0, 4)
    picture[grows, :3] = MOSS[steps[grows]]

    return picture


def hill(shaft, all_matter, wants):
    """The bare shaft: its picture, which of it is solid, whose stone is where and each stone's middle."""
    owner = owners(shaft, all_matter)

    tones = streaks(gathered(all_matter, owner, 'tones'), owner)
    earth = np.isin(owner, ('earth', 'stones'))
    layers = noise((shaft.width, shaft.height), (150, 13), 51) * 0.75 * earth
    place = {key: gathered(all_matter, owner, key) for key in ('x', 'y')}
    solid = ~in_opening(shaft, place)
    deep = np.clip(0.85 - near(~solid, 90), 0, 0.6) * np.where(owner == 'cave', 0.8, 1.35)
    up = shaft.foot - np.arange(shaft.height)[:, None] + np.zeros((1, shaft.width))
    low = np.interp(up, (0, 300, 930), (0.35, 0.3, 0.0)) + (earth & (up < shaft.lining[1])) * 0.7
    tones = np.where(solid, tones + layers - low - deep, behind(shaft, tones, solid, up))
    tones = calmed(rim(tones, solid))

    picture = np.zeros((shaft.height, shaft.width, 4), np.uint8)
    for name in WALL:
        lay_matter(picture, tones, all_matter[name][1], owner == name)
    for name, base in (('odd_lining', 'lining'), ('pale_lining', 'lining'), ('odd_cave', 'cave'), ('odd_head', 'head')):
        lay_matter(picture, tones, all_matter[name][1], (owner == base) & ~np.isnan(all_matter[name][0]['tones']))

    picture = lay_moss(shaft, picture, tones, owner, wants)

    return lay_flowstone(picture, solid, owner), solid, owner, place
