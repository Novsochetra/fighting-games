"""What the raiders of the passages carry their food in, pixel by pixel (its light is bm_scene_pass_finds.py's): the
ration box, five upright boards with one turn of rope round them, and a basket of palm fruit, woven in rows."""
import numpy as np

from bm_props_matter import blank, drawn, lay

BOX = (
    '...................',
    '........rrr........',
    '.kkkkkkkrRrkkkkkkk.',
    'khhhhhhhrkRhhhhhhhk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kooomkoorRokoomkomk',
    'kommmkmmrRmkmmmkmdk',
    'kkkkkkkkkkkkkkkkkkk',
)
WOOD = dict(k=('new_timber', 0.0), h=('new_timber', 0.86), o=('new_timber', 0.62), m=('new_timber', 0.42), d=('new_timber', 0.28), r=('rope', 0.8), R=('rope', 0.4))

# a basket's frame on its sheet, how wide it is at its rim and at its foot, and how tall
FRAME, RIM, FOOT, HIGH = (48, 30), 29, 21, 15
# so many staves of it are seen
STAVES = 11
# what rolled out of it when it broke: from the frame's middle and up from the floor
ROLLED = ((-19, 3), (-5, 8), (3, 4), (15, 3))
# where each fruit lies: from the basket's middle and up from its rim, those behind first
FRUIT = ((-7, 4), (0, 5), (7, 4), (-11, 1), (-4, 2), (4, 2), (11, 1))


def ration():
    """The box the raiders carry their rations in."""
    box = drawn(BOX, WOOD)
    out = blank(24, 18)

    return lay(out, box, 2, 18 - box.height)


def fruit(out, x, y):
    """A palm fruit: brown and round, darker below, its pale cap on top of it."""
    for down in range(-3, 4):
        for over in range(-4, 5):
            far = np.hypot(over / 4.3, down / 3.5)
            if far <= 1:
                light = 0.06 if far > 0.84 else 0.5 - 0.09 * over - 0.09 * down
                out.light[y + down, x + over], out.ink[y + down, x + over] = np.clip(light * 0.74, 0.05, 0.8), 'clay'

    out.light[y - 2, x - 1:x + 1], out.ink[y - 2, x - 1:x + 1] = 0.9, 'straw'


def basket():
    """Rows of split palm woven through upright staves, over and under by turns, a bound rim on them and a foot under
    them; round, so it goes over into the shade at both sides."""
    out = blank(*FRAME)
    middle, top = FRAME[0] // 2, FRAME[1] - 1 - HIGH
    for across, up in FRUIT:
        fruit(out, middle + across, top - up)

    for row in range(HIGH + 1):
        half = (RIM + (FOOT - RIM) * row / HIGH) / 2
        left, right = round(middle - half), round(middle + half)
        for x in range(left, right + 1):
            # the staves lean in with the sides, and stand closer together where the basket turns away
            round_it = np.clip((x - middle) / half, -1, 1)
            stave = int(np.floor((np.arcsin(round_it) / np.pi + 0.5) * STAVES))
            strand = (row - 3) // 2
            over = (stave + strand) % 2 == 0
            light = (0.8 if over else 0.4) - 0.16 * ((row - 3) % 2)
            if row < 3:
                light = (0.96, 0.7, 0.14)[row] - 0.16 * (row < 2 and (x - left) % 4 == 3)
            elif row >= HIGH - 2:
                light = (0.7, 0.44, 0.02)[row - HIGH + 2]

            light *= 1 - 0.42 * abs(round_it) ** 2.4
            if x in (left, right) or row == HIGH:
                light = 0.02

            out.light[top + row, x], out.ink[top + row, x] = light, 'straw'

    return out


def rolled():
    """The fruit of a basket that broke, to lie over what is left of it."""
    out = blank(*FRAME)
    for across, up in ROLLED:
        fruit(out, FRAME[0] // 2 + across, FRAME[1] - 1 - up)

    return out
