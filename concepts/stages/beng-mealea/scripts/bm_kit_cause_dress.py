"""What grows on the causeway and stands or lies by it: tufts and pads of moss, chips out of its kerb,
collars of moss and a cracked drum for its columns, round columns whole and broken. The run of the kit has
none of it, so nothing comes round again: the zone's builder sets each piece where he wants it, at uneven
distances.

    python bm_kit_cause_dress.py          # into the game, dress/moat-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_ashlar import wall_of
from bm_kit_cause import GREEN, STONES
from bm_kit_cause_columns import PLANES, drum
from bm_kit_cause_marks import marked
from bm_kit_cause_moss import creeping
from bm_kit_cause_relief import AIR, relief
from bm_kit_grass import tufts
from bm_kit_matter import calmed, paint

BLADES = dict(blades=(4, 7), tall=(4, 9), spread=1.8, tip=5.5, root=1)
LOW = dict(blades=(4, 7), tall=(1, 4), spread=3.4, tip=5.2, root=1)
# name: how wide its strip is, its pads (first column, wide, how far they hang), low tufts, tall ones
GROWTH = {
    'tuft-0': (20, ((5, 9, 2),), (), (9,)), 'tuft-1': (20, ((4, 11, 4),), (13,), (7,)),
    'tuft-2': (26, ((3, 7, 3), (12, 10, 5)), (17,), (5, 14)), 'moss-0': (18, ((2, 13, 4),), (6,), ()),
    'moss-1': (28, ((2, 10, 3), (11, 14, 6)), (8, 19), ()), 'moss-2': (24, ((3, 17, 7),), (5, 16), ()),
}
# drums from the top down: (how wide, how tall, how far the one over it has slid)
COLUMNS = {
    'column-0': ((20, 5, 0), (15, 12, 0), (15, 10, 0), (17, 3, 0), (15, 13, 0), (15, 11, 0)),
    'column-1': ((14, 8, 2), (15, 11, 1), (16, 9, -1), (15, 12, 0)),
    'column-2': ((15, 9, 5), (15, 12, 3), (15, 11, 2), (16, 13, 0)),
}
# how much of its top drum each column has lost, from the left
BROKEN = {'column-1': (0, 0, 1, 0, 1, 2, 2, 4, 4, 5, 5, 6, 6, 7), 'column-2': (6, 5, 5, 3, 3, 2, 2, 3, 1, 0, 0, 1, 1, 0, 2)}
DRUM = dict(base=3.5, own=0.3, round=0.2, rough=0.14, fine=0, top=0.9, left=0.4, low=0.8, joint=0.4, faint=0.45)


# laid over the kerb, its first row on the walk line: a corner gone, a slab split and sunk, a stretch of the
# moulding gone
CHIPS = {
    'chip-0': ('1123...', '00124..', '.00126.', '..0114.', '...000.'),
    'chip-1': ('..11.......', '..016......', '...0126....', '....01.....', '....010....', '.....0.....'),
    'chip-2': ('00000000000', '1121112116.', '1122211215.', '0011110110.'),
}
# laid round a drum, a pixel over either rim of it
COLLARS = {
    'collar-0': (
        '..44...33.........', '.4554443344..33.2.', '455444433333332322', '34433333323322221.', '.32.332.2232.21.1.',
        '.2...2...21..1....', '.1.......1........',
    ),
    'collar-1': ('........33..2.....', '..44..44332332.2..', '.4544443333222221.', '43433.332.22211.1.', '.2.3...2...1......', '...2..............'),
}
def pixels(rows):
    art = np.array([list(row) for row in rows])

    return np.where(art == '.', '0', art).astype(float) + np.where(art == '.', np.nan, 0)


def split_drum():
    """A drum of the column with a split down it, as wide as the shaft and lit as it is."""
    wall = wall_of((32, 32), 91)
    drum(wall, (0, 0), 12, 'split')
    art = wall.tones[:12, :16]
    art[:, 0], art[:, 15] = 5.2, 0.7

    return paint(calmed(art), STONES)


def turned(wide):
    """The three planes of a round shaft, as far from the middle one's tone as the kit's own."""
    across = np.arange(wide) / (wide - 1)

    return np.select([across < 0.36, across < 0.66], [PLANES[0] - PLANES[1], 0], PLANES[2] - PLANES[1])


def trimmed(pixels):
    rows, columns = np.nonzero(pixels[..., 3])

    return pixels[rows.min():rows.max() + 1, columns.min():columns.max() + 1]


def growth(spec, seed):
    width, pads, low, tall = spec
    out = tufts(creeping(width, pads, seed), LOW, seed + 1, False, low)

    return paint(tufts(out, BLADES, seed + 2, False, tall), GREEN)


def column(drums, lost, seed):
    """Round drums one on the other; `lost` is what is gone of the top one, column by column."""
    room = max(wide for wide, _, _ in drums) + 12
    labels = np.full((sum(tall for _, tall, _ in drums), room), AIR)
    light = np.zeros(labels.shape)
    top = 0
    for name, (wide, tall, slid) in enumerate(drums):
        left = (room - wide) // 2 + slid
        labels[top:top + tall, left:left + wide] = name
        light[top:top + tall, left:left + wide] = turned(wide)
        top += tall

    for x, down in enumerate(lost, (room - drums[0][0]) // 2 + drums[0][2]):
        labels[:down, x] = AIR

    tones = relief(labels, DRUM, seed, wrap=False) + light

    return paint(calmed(marked(calmed(tones), labels, dict(stain=0.5, chip=0.4, lichen=0.4), seed + 1)), STONES)


def pieces():
    made = {name: growth(spec, 60 + i * 7) for i, (name, spec) in enumerate(GROWTH.items())}
    made |= {name: column(drums, BROKEN.get(name, ()), 81 + i) for i, (name, drums) in enumerate(COLUMNS.items())}

    made |= {name: paint(pixels(rows), STONES) for name, rows in CHIPS.items()}
    made |= {name: paint(pixels(rows), GREEN) for name, rows in COLLARS.items()}
    made['drum'] = split_drum()

    return {name: Image.fromarray(trimmed(art)) for name, art in made.items()}


if __name__ == '__main__':
    for name, picture in pieces().items():
        save(picture, f'backdrops/beng-mealea/dress/moat-kit-{name}.png', 16)
        print(name, picture.size)
