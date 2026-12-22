"""The headman's house at the end of the decks, from the round 2 painting of the houses: its tiles,
bamboo wall and cooking porch as painted, its rooms lit, its stair and stilts gone, as it stands on a
deck of ours."""
import numpy as np

from pd_art import painting
from pd_zone_village_matter import CANE, FIRE, INK, STRAW, box, cane, glow_on, lay, letters
from pd_zone_village_plants import stem, vine
from pd_zone_village_roofs import skirt, upper_roof
from pd_zone_village_rooms import DARK, GOURD, KETTLE, lit_room

# the house in the painting, 522 across: left, top, right, and the row of its floor's lit edge
HOUSE = (388, 82, 508, 179)
TILE = [(20, 22, 30), (34, 40, 48), (52, 58, 60), (76, 78, 74), (100, 98, 86), (130, 124, 104), (160, 150, 124)]
TRIM = [(40, 46, 52), (84, 92, 92), (128, 134, 124), (176, 176, 156), (206, 202, 178)]


def ramped(pixels, mask, ramp, low, high):
    """Puts the marked pixels on a ramp by their brightness."""
    bright = pixels[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    steps = np.clip(np.round((bright - low) / (high - low) * (len(ramp) - 1)), 0, len(ramp) - 1).astype(int)
    pixels[mask, :3] = np.array(ramp, np.uint8)[steps][mask]


def split(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    solid = pixels[..., 3] > 0
    straw = solid & (red > blue + 52) & (red > 120)
    trim = solid & ~straw & (green > 150)

    return solid, straw, trim


def patched(house, solid):
    """Out go the bundle of poles past its corner post and the backdrop's red specks."""
    house[:, 112:][62:] = 0
    red = solid & (house[..., 0].astype(int) > house[..., 1].astype(int) + 62) & (house[..., 2] < 110)
    for y, x in zip(*np.nonzero(red)):
        house[y, x, :3] = STRAW[5 if (x + y) % 3 else 7]


def headman_house():
    left, top, right, foot = HOUSE
    house = np.asarray(painting('village-houses-r2', 522).crop((left, top, right, foot))).copy()
    solid, straw, trim = split(house)
    ramped(house, trim, TRIM, 60, 230)
    ramped(house, solid & ~straw & ~trim, TILE, 6, 150)
    patched(house, solid)

    rng = np.random.default_rng(5)
    window = lit_room(rng, 24, 18, (12, 10))[:, 6:18]
    lay(window, letters(GOURD, DARK), 6, 0)
    lay(house, window, 32, 65)
    door = lit_room(rng, 13, 32, (3, 22))
    box(door, 0, 0, 13, 2, (44, 24, 28))
    lay(house, door, 67, 64)
    lay(house, veranda(rng), 85, 72)
    # the porch's corner post, and the edge the wall ends on
    cane(house, 108, 62, 111, 96, 3)
    box(house, 111, 68, 112, 96, INK)
    box(house, 12, 60, 13, 96, INK)

    below = np.zeros(house.shape[:2], bool)
    below[57:] = True
    glow_on(house, (38, 74), 28, 0.26, only=below)
    glow_on(house, (73, 84), 24, 0.4, only=below)
    glow_on(house, (95, 90), 24, 0.45, only=below)

    return roofed(house, rng)


LANTERN = ['.k.', 'kkk', 'klk', 'kwk', 'klk', 'kkk']
LANTERN_INKS = {'k': (30, 18, 24), 'l': FIRE[4], 'w': FIRE[5]}
STOVE = ['.kkkkkkk.', 'kdddddddk', 'kdkkkkkdk', 'kdkfhfkdk', 'kdkhwhkdk', 'kddddddd k']
STOVE_INKS = {'k': (30, 18, 24), 'd': (110, 50, 32), 'f': FIRE[2], 'h': FIRE[4], 'w': FIRE[5]}


def veranda(rng):
    """The cooking porch, open and lit: the clay stove's fire low on the left, a lantern on its hook,
    pots on the shelf, the cane rail before them."""
    room = lit_room(rng, 22, 25, (6, 21))
    box(room, 0, 0, 22, 2, (44, 24, 28))
    box(room, 10, 9, 22, 10, (30, 18, 24))
    lay(room, letters(KETTLE, DARK), 11, 1)
    lay(room, letters(GOURD, DARK), 18, 2)
    box(room, 6, 2, 7, 6, (30, 18, 24))
    lay(room, letters(LANTERN, LANTERN_INKS), 5, 6)
    lay(room, letters([row.replace(' ', '') for row in STOVE], STOVE_INKS), 1, 19)
    cane(room, 0, 14, 22, 16, 2, 7)
    for x in (0, 11):
        box(room, x, 16, x + 1, 25, CANE[1])

    return room


# rows the new roof stands higher than the painted one did
LIFT = 4


def roofed(house, rng):
    """The painted roofs off, and the house's own clay ones on: the steep one with its ridge and
    finials, the skirt over the walls, the gourd vine over both."""
    out = np.concatenate([np.zeros((LIFT, *house.shape[1:]), np.uint8), house])
    out[:57 + LIFT] = 0
    lay(out, upper_roof(rng, out.shape[1], 50), 0, 0)
    lay(out, skirt(rng, out.shape[1], 13), 0, 44 + LIFT)
    # the porch's back wall reaches its corner post
    box(out, 106, 62 + LIFT, 108, 96 + LIFT, (58, 30, 28))

    return out


# from the skirt's edge up to near the ridge, and one shoot off to the right
VINE = [(106, 55), (100, 52), (94, 49), (88, 45), (87, 39), (84, 34), (79, 30), (75, 25), (70, 22)]
SHOOT = [(93, 49), (97, 45), (102, 44)]


def headman_vine(frame):
    """The pumpkin vine over both of the headman's roofs, on a clear picture of the house's own size;
    its leaves turn over to the right as a gust runs up it."""
    canvas = np.zeros((101, 120, 4), np.uint8)
    for shoot in (VINE, SHOOT):
        stem(canvas, [(x, y + LIFT) for x, y in shoot])
    push = [(frame == 1 + i % 2) + (frame == 2) for i in range(len(VINE + SHOOT))]
    path = [(x + by, y + LIFT) for (x, y), by in zip(VINE + SHOOT, push)]

    return vine(canvas, path, np.random.default_rng(12), ((78, 34 + LIFT), (92, 46 + LIFT)))
