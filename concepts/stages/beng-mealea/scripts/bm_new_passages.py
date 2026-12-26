"""The whole road of the Passages, out of ChatGPT's four finished screens: the zone's one picture
(`dress/pass-road.png`), its bays open. The screens were painted on maps of the zone (bm_new_layout_passages.py), so
each lies where it was painted; here every floor, deck and wall is brought to the very row it has in the game."""
import numpy as np

from bm_new_faces import as_deep, as_wide
from bm_new_front import as_finished, unblushed
from bm_new_roofs import in_levels, unspecked
from bm_new_sheet import keyed, picture, saved

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
LEFT, RIGHT, HEIGHT = -150, 1300, 216
ROAD, WATER = 184, 204
# each finished screen, what was cut out of it, the pixel of the zone it begins on and the row its water begins on
SCREENS = {'heap': ('heap-b', 'heap-b-front', 0, 201), 'hall': ('hall-a', 'hall-front', 352, 199),
           'niche': ('niche-a', 'niche-front', 676, 199), 'shaft': ('shaft-a', 'shaft-front', 868, 201)}

# (screen, painted columns, from, to in the zone, [(painted row, row in the game), ...]): between two of the rows
# a wall gives or takes courses
PAVING = [(176, 170), (201, WATER)]
HALL_TOP, HALL_DECKS = [(0, 0), (33, 33), (81, 88), (106, 110)], [(106, 110), (141, 144)]
NICHE_TOP = [(5, 0), (140, 135)]
WALLS = [
    ('heap', (0, 84), 0, 84, [(2, 0), (128, 126)]),
    ('heap', (84, 100), 84, 100, [(2, 0), (158, 160)]),
    ('heap', (100, 126), 100, 126, [(2, 0), (169, 163), *PAVING]),
    ('heap', (126, 232), 126, 232, [(2, 0), (142, 140), (169, 163), *PAVING]),
    ('heap', (232, 244), 232, 244, [(2, 0), (169, 163), *PAVING]),
    # the stones he lands on
    ('heap', (0, 75), 0, 84, [(126, 131), (147, 152), (163, 168), (194, 198), (201, WATER)]),
    ('heap', (76, 92), 84, 100, [(158, 160), (194, 198), (201, WATER)]),
    ('heap', (244, 371), 244, 371, [(2, 0), (187, 187), (198, 200), (201, WATER)]),
    ('hall', (19, 340), 371, 692, HALL_TOP),
    ('hall', (19, 36), 371, 388, [*HALL_DECKS, (178, 184)]),
    ('hall', (36, 50), 388, 404, [*HALL_DECKS, (171, 176)]),
    ('hall', (50, 110), 404, 468, [*HALL_DECKS, (186, 192)]),
    ('hall', (110, 145), 468, 500, [*HALL_DECKS, (178, 184)]),
    ('hall', (145, 221), 500, 580, [*HALL_DECKS, (186, 192)]),
    ('hall', (221, 340), 580, 692, [*HALL_DECKS, (178, 184), (192, 200)]),
    ('niche', (16, 30), 692, 706, [(5, 0), (113, 108), (169, 176)]),
    ('heap', (371, 378), 371, 378, [(55, 55), (182, 186)]),
    ('niche', (30, 178), 706, 854, [(5, 0), (160, 155), (193, 192)]),
    ('niche', (178, 256), 854, 932, [(5, 0), (149, 144)]),
    ('niche', (178, 256), 852, 932, [(149, 144), (166, 161), (199, WATER)]),
    ('niche', (256, 272), 932, 948, [*NICHE_TOP, (163, 160)]),
    ('niche', (272, 288), 948, 964, [*NICHE_TOP, (176, 176)]),
    ('niche', (288, 316), 964, 992, [*NICHE_TOP, (190, 200)]),
    ('shaft', (116, 384), 984, 1252, [(0, 0), (175, 174), (187, 187), (201, WATER)]),
]
# (screen, painted columns, its floor's painted row, from, to in the zone, rise): the front of the ground under each
# floor, as deep as that is over the water
FACES = [
    ('heap', (339, 356), 187, 340, 356, -8), ('hall', (5, 35), 177, 356, 388, 0), ('hall', (36, 50), 171, 388, 404, 8),
    ('hall', (50, 110), 185, 404, 468, -8), ('hall', (110, 145), 177, 468, 500, 0),
    ('hall', (145, 220), 185, 500, 580, -8), ('hall', (221, 276), 178, 580, 628, 0),
    ('hall', (276, 291), 185, 628, 644, -8), ('hall', (293, 321), 192, 644, 676, -16),
    ('hall', (323, 340), 178, 676, 692, 0), ('hall', (340, 355), 174, 692, 708, 8),
    ('hall', (221, 270), 178, 708, 757, -8), ('hall', (225, 274), 178, 757, 806, -8),
    ('hall', (222, 268), 178, 806, 852, -8),
    ('niche', (256, 272), 163, 932, 948, 24), ('niche', (272, 288), 176, 948, 964, 8),
]
# the ledge the blind door stands on is a course of the back wall: as dark as that, or one would step on it
COURSE, COURSE_SHADE = ((820, 852), (148, 156)), 0.5
# the way through between the two slabs over the flood
THROUGH = (273, 308), (183, 200)
# the drain the stair has fallen into, off the screen of the shaft: painted columns, from, to, rows
DRAIN = ((96, 125), 964, 996, [(182, 186), (195, 200), (201, WATER)])


# from the dark of the hall into the light of the niche: columns, what is left of that at the first of them, in how
# many steps it comes back
SHADED, LEAST, STEPS = (692, 716), 0.58, 6

# the shelf over the thorns was painted a little higher than a hero jumps from the camp's floor: what it is made of,
# (columns, rows), and how far it comes down
SHELF, LOWER = [((880, 942), (87, 103)), ((884, 896), (103, 107)), ((906, 917), (103, 107)), ((927, 938), (103, 107))], 8


class Road:
    def __init__(self):
        self.values = np.zeros((HEIGHT, RIGHT - LEFT, 4), int)

    def lay(self, part, x, y):
        left = x - LEFT
        part = part[: HEIGHT - y, : self.values.shape[1] - left]
        spot = self.values[y : y + part.shape[0], left : left + part.shape[1]]
        solid = part[..., 3] > 0
        spot[solid] = part[solid]

    def box(self, columns, rows):
        return self.values[slice(*rows), columns[0] - LEFT : columns[1] - LEFT]


def cut(name, known={}):
    if name not in known:
        whole, front, _, _ = SCREENS[name]
        known[name] = unspecked(as_finished(unblushed(keyed(front)), picture(whole)), picture(whole))

    return known[name].copy()


def wall(screen, columns, start, end, rows):
    return in_levels(as_wide(cut(screen)[:, slice(*columns)], end - start), rows), start, rows[0][1]


def face(screen, columns, floor, start, end, rise):
    body = as_wide(cut(screen)[floor : SCREENS[screen][3], slice(*columns)], end - start)

    return as_deep(body, WATER - ROAD + rise), start, ROAD - rise


def shaded(road):
    start, end = SHADED
    back = np.floor(np.linspace(0, STEPS, end - start, endpoint=False)) / STEPS
    spot = road.box(SHADED, (0, ROAD))
    spot[..., :3] = spot[..., :3] * (LEAST + (1 - LEAST) * back)[None, :, None]


def lowered(road):
    columns, (top, _) = SHELF[0]
    parts = [(columns, rows, road.box(columns, rows).copy()) for columns, rows in SHELF]
    road.box(columns, (top, top + LOWER))[:] = road.box(columns, (top - LOWER, top))[::-1]
    for columns, rows, part in parts:
        road.box(columns, [row + LOWER for row in rows])[:] = part


def turned_ends(road):
    # what one sees of the zone past its ends, while the fall and the hoist go by: its own stones, turned round
    begins, ends = -LEFT, 1252 - LEFT
    road.values[:, :begins] = road.values[:, begins : 2 * begins][:, ::-1]
    beyond = road.values.shape[1] - ends
    road.values[:, ends:] = road.values[:, ends - beyond : ends][:, ::-1]


def main():
    road = Road()
    for part in WALLS:
        road.lay(*wall(*part))

    road.box(*COURSE)[..., :3] = road.box(*COURSE)[..., :3] * COURSE_SHADE
    for part in FACES:
        road.lay(*face(*part))

    road.box(*THROUGH)[:] = 0
    columns, *rest = DRAIN
    road.lay(*wall('shaft', columns, *rest))
    shaded(road)
    lowered(road)
    turned_ends(road)

    saved(road.values, f'{GAME}/dress/pass-road.png')


if __name__ == '__main__':
    main()
