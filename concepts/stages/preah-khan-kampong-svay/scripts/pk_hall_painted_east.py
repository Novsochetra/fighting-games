"""The court under the last door and its broken stair: whole stones of `gal-court` and of its sheet, laid on the game's own rows, in
one picture that is cut in two where its left half ends.

    ~/flux3-env/bin/python pk_hall_painted.py east
"""
import numpy as np

from pk_hall_painted_east_arches import arched
from pk_hall_painted_east_stones import picked
from pk_hall_painted_keep import kept
from pk_hall_painted_roof_lay import closed, crowned, over, shaded
from pk_hall_painted_roof_stones import JOINT, retoned
from pk_sheet import onto, palette_of
from pk_wall_painted_cut import lay_on, solid

# the zone's offset of the first column, the screen's row of the first row, and the size
LEFT, TOP, WIDE, HIGH = 688, 135, 256, 81
COLOURS = 48
# what each half is, by offsets and rows
HALVES = {'court-west': (688, 804, 143, 216), 'court-east': (804, 944, 135, 216)}
# (stone, kind), and how many columns wider and rows higher; from the offset on, side by side on a row
WALKED = {
    (688, 151): (('p-top-b', 'sand'),),
    (704, 143): (('top-b', 'sand'), ('top-c', 'grey', 1), ('p-top-c', 'sand'), ('top-d', 'sand', 1), ('top-h', 'brown'),
                 ('top-e', 'sand', 1), ('top-i', 'sand')),
    (832, 135): (('p-top-f', 'sand'), ('top-k', 'sand'), ('p-top-a', 'brown'), ('top-g', 'sand')),
    (896, 151): (('step-d', 'sand'),),
    (912, 167): (('step-e', 'sand'),),
    (928, 175): (('step-f', 'sand', 1),),
}
# (stone, kind, offset, row), and how many columns wider and rows higher
# over the openings; the rings under them are whole ones of the painting (`_east_arches`)
OVER_THEM = (('great-over-a', 'umber', 732, 151), ('great-over-b', 'brown', 755, 151, 3), ('small-over-a', 'sand', 831, 155, 3, 1),
             ('step-c', 'brown', 850, 155, 1, 1))
PIERS = (
    # left of the great arch
    ('rust-small', 'rust', 704, 151, -1), ('p-rust-bit', 'brown', 720, 151, 1, -1),
    ('p-wine-a', 'brown', 688, 160, 1, 1), ('p-sand-low', 'sand', 705, 163, 1), ('sand-low', 'umber', 688, 177, 0, 1),
    ('wine-a', 'brown', 688, 190, 4),
    # between both
    ('p-sand-up', 'umber', 777, 151, -2), ('rust-long', 'brown', 793, 151, -1, 3), ('wine-square', 'rust', 817, 151, -1, 1),
    ('sand-square', 'sand', 787, 166, 0, 1), ('wine-high', 'umber', 809, 166, 0, -2), ('sand-wide', 'rust', 788, 183),
    ('p-sand-tall', 'brown', 817, 184, 0, -5), ('wine-b', 'brown', 788, 196), ('p-rust-flat', 'umber', 812, 197, -4),
    # under the high court and its stair
    ('p-rust-top', 'brown', 833, 143, 0, -1), ('p-wine-c', 'wine', 853, 143, 0, -1), ('rust-square', 'umber', 875, 143, 3, -1),
    ('p-sand-long', 'sand', 871, 155, -4, 2), ('rust-tall', 'rust', 896, 159, 2), ('wine-big', 'umber', 872, 171, 1, -4),
    ('sand-left', 'brown', 894, 175), ('p-wine-f', 'sand', 919, 175, -1, -4), ('p-rust-big', 'sand', 928, 183, -2, -5),
    ('rust-low', 'rust', 872, 187, 1, -2), ('wine-low', 'umber', 894, 188, 4, -3), ('p-wine-e', 'brown', 928, 196, 0, -4),
)
# the course they stand on, under the water and across both arches, (stone, kind, offset, tones it is darker by): at its left it is as
# light as the game's own fill under the halls, at its right as dark as the road's, or an upright edge would show in the water
DEEP, DEEP_ROW = (('rust-long', 'sand', 688, 0.5), ('rust-low', 'rust', 710, 0), ('sand-long', 'rust', 731, 0.5), ('wine-low', 'umber', 764, 0.8),
                  ('sand-wide', 'brown', 794, 1), ('wine-big', 'umber', 823, 1.2), ('sand-long', 'brown', 845, 1.4),
                  ('wine-low', 'umber', 879, 1.7), ('sand-wide', 'brown', 909, 2)), 206
# from this row down a stone is wet: half a tone darker, and without a light edge
WET, DRYEST = 183, 3
# (walk row, first offset, past the last)
WALKS = ((152, 688, 704), (144, 704, 832), (136, 832, 896), (152, 896, 912), (168, 912, 928), (176, 928, 944))
# past the last row of the wall
WATER = 206
# between the ring of the great arch and its pier no stone fits: the joint there, first offset and row, past the last
GAP = (784, 177, 788, 179)
# under the water, from this row on, each row begins a column later, or an upright edge would show through the pool; not sooner, as
# the game's own fill of the ground before it ends upright a few columns further on
UNDER, LATER = 198, 1


def walked():
    for (offset, row), stones in WALKED.items():
        for name, kind, *longer in stones:
            yield name, kind, offset, row, *longer
            offset += picked(name, kind, *longer).shape[1] + 1


def worn(stone, nth):
    """Feet have worn its light edge: it is dimmer at both ends and here and there, and of every second stone a corner is off."""
    columns = np.arange(stone.shape[1])
    from_an_end = np.minimum(columns, columns[::-1])
    top = np.zeros(solid(stone).shape, bool)
    top[0] = (from_an_end < 2) | ((columns * 5 + nth * 3) % 11 < 2)
    out = retoned(stone, top & solid(stone), lambda _tone: 4)
    if nth % 2:
        off = np.zeros_like(top)
        off[0, :3] = off[1, :1] = True
        out = retoned(out, off[:, ::-1 if nth % 4 == 1 else 1] & solid(stone), lambda _tone: 1)

    return out


def carrying(name, kind, row, longer):
    stone = picked(name, kind, *longer)

    return shaded(retoned(stone, solid(stone), lambda tone: max(tone - 0.5, 0)), DRYEST) if row >= WET else stone


def earth():
    """All the wall from the walk down into the water, whose arches are opened later."""
    on = np.zeros((HIGH, WIDE), bool)
    for row, first, past in WALKS:
        on[row - TOP:WATER - TOP, first - LEFT:past - LEFT] = True

    return on


def under_water(on):
    on[DEEP_ROW - TOP:] = (*JOINT[1], 255)
    for name, kind, offset, darker in DEEP:
        stone = picked(name, kind, 1)[:HIGH + TOP - DEEP_ROW]
        stone = shaded(retoned(stone, solid(stone), lambda tone, by=darker: max(tone - by, 0)))
        lay_on(on, stone[:, :WIDE + LEFT - offset], offset - LEFT, DEEP_ROW - TOP)

    return on


def picture():
    on = np.zeros((HIGH, WIDE, 4))
    for name, kind, offset, row, *longer in (*PIERS, *OVER_THEM):
        over(on, carrying(name, kind, row, longer), offset - LEFT, row - TOP)
    for nth, (name, kind, offset, row, *longer) in enumerate(walked()):
        over(on, worn(crowned(picked(name, kind, *longer)), nth), offset - LEFT, row - TOP)

    on = closed(on, [(row - TOP, first - LEFT, past - LEFT) for row, first, past in WALKS])
    on[earth() & ~solid(on)] = (*JOINT[0], 255)

    on = under_water(arched(on, (LEFT, TOP), WET))
    first, row, past, below = GAP
    on[row - TOP:below - TOP, first - LEFT:past - LEFT] = (*JOINT[1], 255)
    for row in range(UNDER, TOP + HIGH):
        on[row - TOP, :(row - UNDER) * LATER] = 0

    return on


def halves():
    """In one palette, as a stone may lie in both."""
    on = picture()
    on = onto(on, palette_of([on], COLOURS))

    return {name: on[top - TOP:below - TOP, first - LEFT:past - LEFT] for name, (first, past, top, below) in HALVES.items()}


if __name__ == '__main__':
    for name, half in halves().items():
        first, _, top, _ = HALVES[name]
        kept(name, half, COLOURS, camera=first, top=top, anchor='left', behind=False)
