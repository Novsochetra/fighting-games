"""The smallest neighbours: a frog that sits, blinks, swells its throat and leaps; a snail; a fish that
noses the water; a spider that lets herself down and climbs again."""
import numpy as np

from bm_fx_splash import stamped
from bm_fx_tools import painted
from bm_fx_water import ring_line
from bm_inks import BAMBOO, CLAY, EARTH, IRON, LEAF, LOTUS, MARIGOLD, OLD_TIMBER, ROPE, WATER
from bm_life_grid import grid, grids, key, placed, ringed
from bm_life_small_rows import FROGS, LEAPS, SNAILS, SPIDERS

FROG = key(
    g=LEAF['moat'][3], G=LEAF['moat'][5], d=LEAF['moat'][1], b=LOTUS[2], B=LOTUS[4], e=MARIGOLD[3], k=IRON[0], o=BAMBOO[2],
)
SNAIL = key(s=CLAY[2], S=CLAY[4], c=CLAY[1], C=CLAY[5], b=ROPE[3], B=ROPE[4], t=ROPE[2])
# her nose, the long low arc of her back as it rolls over, her tail that flicks up behind it, the water she
# pushes up round her; then rings
FISH = (
    '....5511....|.77.1111.77.', '...55522222...|..5211111111..|77.11111111.77', '.....5522222....|...552111111122.|77..1111111111.77',
    '1..1............|.111....55222...|..11..521111112.|77.1..11111111.77', '11.1.......|.111.......|..11...7...|77.17.7..77', '', '',
)
RIPPLES = (0, 0, 0, 0, 19, 26, 31)
SPIDER = key(s=IRON[0], S=EARTH[2], l=IRON[1], T=OLD_TIMBER[5], t=OLD_TIMBER[2], m=MARIGOLD[3])


def fish():
    frames = []
    for i, drawing in enumerate(FISH):
        tones = np.full((11, 33), np.nan)
        if RIPPLES[i]:
            ring_line(tones, (16, 7), (RIPPLES[i], 5 if i > 4 else 3), 8 - i // 2, (i - 2) * 0.18)

        if drawing:
            stamped(tones, drawing.replace('|', '\n'), 16, 7)

        frames.append(painted(tones, WATER['moat']))

    # the water closed over her again, for as long as she stays down
    frames.append(placed((33, 11), [(grid('gg', {'g': tuple(WATER['moat'][3].astype(int))}), 15, 7)]))

    return frames


def spider(drop, pose):
    """Her thread from the frame's top row, and her on its end: hardly there but where the light catches it."""
    thread = grid('\n'.join('T' if (row + drop) % 9 in (3, 4) else 't' for row in range(drop)), SPIDER)

    return placed((9, 46), [(thread, 4, 0), (grid(SPIDERS[pose], SPIDER), 1, drop - 1)])


def pictures():
    line = lambda drawings, colours, soft: [ringed(each, IRON[0], soft) for each in grids(drawings, colours)]
    sitting, leaping = line(FROGS, FROG, LEAF['moat'][0]), line(LEAPS, FROG, LEAF['moat'][0])

    return {
        'frog': [placed((18, 12), [(each, 1, 0)]) for each in sitting],
        'frog-leap': [placed((18, 12), [(each, 0, 1)]) for each in leaping],
        'snail': line(SNAILS, SNAIL, EARTH[1]),
        'fish-ring': fish(),
        'spider': [spider(12 + 4 * step - step // 5, step % 2) for step in range(8)],
    }
