"""The great blocks of the roof kit's piers and wall ends, painted as the stones of the floor under them are:
flat patches, a light along the top that breaks, a corner gone here and there. And the four columns the
atlas keeps for a wall's end: stone by stone, each with the tone of its block, none of them a pipe."""
import numpy as np

from bm_kit_atlas import CELL, HALF
from bm_kit_pass_rims import END, corner
from bm_kit_road_stones import SIDE_ROWS
from bm_kit_roof_light import COOL, WARM, painted
from bm_scene_roofs_masonry import stone

# across a wall's end from its open edge: the side in the light, the one in the shade
FACE = dict(l=(4.3, 3.7, 3.5, 3.5), r=(1.7, 2.7, 3.2, 3.4))
# an end's two stones: [its first row, how tall, how far it stands back, how much lighter it is]
ENDS = ((0, 13, 0, 0.3), (13, 19, 1, -0.3))
# rows of each where a chip is out of the arris
CHIPS = (4, 5, 20, 26, 27)


def repainted(tones, stones, names, seed):
    """The blocks by name, each over its own box; the joints between them stay as they came."""
    random = np.random.default_rng(seed)
    wide = tones.shape[1]
    for name in names:
        left, top, across, tall = stones.boxes[name]
        if across < 5 or tall < 5:
            continue

        art = stone((tall, across), 3.1 + random.uniform(-0.6, 0.6), random)
        first = max(0, -top)
        rows, columns = np.arange(top + first, min(top + tall, len(tones))), np.arange(left, left + across) % wide
        place = np.ix_(rows, columns)
        mine = stones.labels[place] == name
        art = art[first:first + len(rows)]
        tones[place] = np.where(mine, np.where(np.isnan(art), 0.5, art), tones[place])

    return tones


def end_of_wall(which):
    out = np.full((SIDE_ROWS, CELL), np.nan)
    columns = np.arange(4) if which == 'l' else CELL - 1 - np.arange(4)
    for first, tall, back, own in ENDS:
        rows = slice(first, first + tall)
        out[rows, columns] = np.array(FACE[which]) + own
        out[first, columns] += 1.5
        out[first + 1:first + tall // 3, columns[back]] += 0.9
        out[first + tall - 2, columns] -= 0.6
        out[first + tall - 1, columns] = 0.5
        out[rows, columns[:back]] = np.nan
        out[[first, first + tall - 1], columns[back]] = np.nan

    for row in CHIPS:
        out[row, columns[row > 12]] = 1.2

    return out


def warm_top(tones, which):
    """The low sun on the arris, no farther than the upper third of each stone."""
    band = np.full(tones.shape, COOL)
    if which == 'l':
        for first, tall, back, _ in ENDS:
            band[first:first + tall // 3, back] = WARM

    return painted(tones, band)


def with_ends(parts, lit):
    """The rims of the atlas with these ends for its own."""
    sides = {hand: warm_top(end_of_wall(hand), hand) for hand in 'lr'}
    heads = {}
    for hand in 'lr':
        head = lit(corner(hand), 'corner')
        head[END + 2:] = sides[hand][END + 2:CELL]
        heads[hand] = head

    return {
        **parts, 'sides': sides, 'corners': {**parts['corners'], **heads},
        'post': np.concatenate([sides['l'][:CELL, :HALF], sides['r'][:CELL, HALF:]], 1),
    }
