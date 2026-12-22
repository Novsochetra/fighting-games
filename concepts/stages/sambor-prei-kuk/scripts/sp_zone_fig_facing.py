"""Where the facing of the enclosure's end wall has come away (`dress/fi-facing.png`): behind the broken edge of its
brick the rough core, a run of laterite blocks through it, ferns rooted in the hole and the fallen brick still
on its lip. Laid on the end wall's face, so no picture but the wall's own shows round it.

    python3 sp_zone_fig_facing.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, blank, brick, dot, looked, only_looking, root
from sp_zone_fig_ledge import bent

SIZE = (56, 46)
# core brick set back in the shade of the wall's own thickness, and the laterite the wall stands on
CORE = [(118, 88, 68), (92, 74, 64), (74, 66, 64), (58, 60, 64), (44, 52, 60)]
LATERITE = [(168, 122, 86), (140, 98, 72), (116, 82, 66), (86, 68, 62), (54, 56, 60)]
FACE = [(170, 116, 78), (138, 92, 64), (114, 78, 60), (86, 64, 58), (56, 56, 60)]
JOINT, SHADE = (36, 46, 54), (28, 38, 46)
PITS = (72, 56, 56)
MOSS = [(132, 140, 68), (96, 112, 62), (62, 80, 60)]
# how far in the hole begins and ends on each run of four rows, from its top
EDGES = [(20, 34), (14, 42), (11, 47), (6, 49), (4, 52), (4, 50), (7, 53), (5, 53), (8, 49), (12, 44)]
TOP = 3


def edge(y):
    return EDGES[min(len(EDGES) - 1, (y - TOP) // 4)]


def core(values, rng):
    """rubble brick laid anyhow, darkest under the wall's upper edge where no light comes"""
    for y in range(TOP, TOP + 4 * len(EDGES)):
        left, right = edge(y)
        course, shift = (y - TOP) // 4, int((y - TOP) // 4 * 5 % 9)
        for x in range(left, right):
            joint = (y - TOP) % 4 == 3 or (x + shift) % 9 == 0
            deep = (y - TOP < 5) + (x - left < 3) + (course < 3 and rng.random() < 0.3)
            tone = 0 if (y - TOP) % 4 == 0 and course > 3 and not deep else 1 + ((x + shift) // 9 + course) % 2
            dot(values, x, y, JOINT if joint else CORE[min(4, tone + deep)])


def pitted(values, box, rng):
    brick(values, box, rng, LATERITE, chipped=0.6)
    x0, y0, wide, high = box
    for _ in range(wide * high // 9):
        dot(values, x0 + int(rng.integers(1, wide - 1)), y0 + int(rng.integers(2, high - 1)), PITS)


def mossed(values, rng):
    """what grows on the laterite's lip, in tufts of their own lengths that run down into the joints"""
    x = 7
    while x < 48:
        for i in range(x, x + int(rng.integers(3, 8))):
            for down in range(int(rng.integers(1, 5))):
                if down or rng.random() < 0.7:
                    dot(values, i, 22 + down, MOSS[min(2, down)])

        x += int(rng.integers(9, 17))


def lipped(values):
    """the thickness of the facing: its broken edge catches the light at the foot, and is dark over the hole"""
    for y in range(TOP, TOP + 4 * len(EDGES)):
        left, right = edge(y)
        dot(values, left - 1, y, SHADE)
        dot(values, right, y, FACE[2 if (y - TOP) % 4 else 0])

    left, right = EDGES[0]
    for x in range(left - 1, right + 1):
        dot(values, x, TOP - 1, SHADE)


def facing():
    rng, values = dice('fi-facing'), blank(*SIZE)
    core(values, rng)
    lipped(values)
    for box in ((5, 23, 14, 7), (20, 23, 12, 7), (33, 23, 17, 7)):
        pitted(values, box, rng)

    # what came off lies where the hole's foot holds it
    for box in ((9, 41, 9, 4), (19, 42, 7, 3), (27, 40, 10, 5), (38, 42, 8, 3), (15, 37, 8, 4), (31, 36, 7, 4)):
        brick(values, box, rng, FACE, chipped=0.7)

    mossed(values, rng)
    # it comes out of a joint of the core and goes back into one
    root(values, bent([(28, 5, 0.6), (33, 9, 1.4), (35, 17, 1.8), (41, 24, 1.6), (40, 33, 1.3), (45, 39, 0.7)]), rng, BARK)
    out = Image.fromarray(values, 'RGBA')
    for name, at in (('wall-fern-b', (3, 10)), ('wall-fern-a', (22, 29))):
        out.alpha_composite(Image.open(art.GAME / f'backdrops/sambor-prei-kuk/dress/{name}.png').convert('RGBA'), at)

    return out


def main():
    made = {'fi-facing': facing()}
    looked(made, 14)
    if not only_looking():
        save(made['fi-facing'], 'fi-facing')

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
