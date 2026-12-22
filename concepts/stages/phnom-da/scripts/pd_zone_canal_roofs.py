"""What is stood on over the old canal's decks: the thatched shelter over the log drum at the near
stage and the mooring frame on the far one. All flat from the side, light from the left; each top is
level to walk on."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_glow import in_lamplight, west_lit
from pd_zone_canal_thatch import thatch
from pd_zone_canal_things import cane, drawn
from pd_zone_canal_wind import shelter_swings

POST = tones('1a1c22', '33372f', '595641', '8d8462')
PLANK = tones('1f1c1c', '4a4438', '736852', 'b39d78', 'dcbe92')
CORD = tones('5a4c38', '9a8460')
RISE = 48
# the near stage's lamp, as it hangs beside the shelter's picture
STAGE_LAMP = (72, 13)


def post(pixels, column, top, foot):
    """A round post three wide and its dark side, lashed under its head."""
    for row in range(top, foot):
        split = (row * 7 + column) % 13 < 2
        for across, tone in enumerate((POST[3], POST[1] if split else POST[2], POST[1], POST[0])):
            pixels[row, column + across] = (*tone, 255)

    for step in range(3):
        pixels[top + 2 + step * 2, column:column + 4] = (*CORD[1 - step % 2], 255)


STRAW = tones('3a352e', '5c5546', '7f755b', '9d9170', 'b8ac86')


def near_shelter():
    """Its ridge cane is walked on, 48 over the stage; weathered greyer than the ferry's canopy, with
    moss where the rain runs off it. Returns it without its hem, and the hem's frames, which the wind has."""
    pixels = drawn(64, RISE + 2)
    for column in (6, 54):
        post(pixels, column, 8, RISE + 2)

    roof = drawn(64, 24)
    thatch(roof, (3, 0), (58, 17), STRAW, 41, [(6, 4), (20, 6), (31, 4), (50, 5)])
    mossy(roof, np.random.default_rng(12))
    west_lit(pixels, 0.5)
    west_lit(roof, 0.5, (0, 0, 9, 24))
    in_lamplight(roof, STAGE_LAMP, 44, 0.46)
    in_lamplight(pixels, STAGE_LAMP, 44, 0.46)
    swings = shelter_swings(roof)
    solid = roof[..., 3] > 0
    pixels[:roof.shape[0]][solid] = roof[solid]

    return picture_of(pixels), swings


def mossy(roof, chance):
    for column in (*range(9, 21), *range(38, 46)):
        for row in range(8, 8 + int(chance.integers(2, 8))):
            if roof[row, column, 3]:
                roof[row, column, :3] = (roof[row, column, :3] * (0.74, 0.84, 0.66)).astype(np.uint8)


FRAME = 44


def mooring_frame():
    """Planks laid from the rope post to a tall mooring post, a knee under them, and an oil lamp hung from
    them over the landing."""
    pixels = drawn(FRAME, RISE + 2)
    post(pixels, FRAME - 5, 4, RISE + 2)
    cane(pixels, [(FRAME - 6, 20), (FRAME - 17, 7)], POST, 2, 99)
    for column in range(FRAME):
        joint = column % 9 == 4
        for row, tone in enumerate((PLANK[4], PLANK[3], PLANK[2], PLANK[0])):
            pixels[row, column] = (*(PLANK[1] if joint and row < 3 else tone), 255)
        pixels[4:6, column] = (*(POST[2] if column % 7 else POST[1]), 255)
        pixels[6, column] = (*POST[0], 255)

    oil_lamp(pixels, FRAME_LAMP)
    in_lamplight(pixels, (FRAME_LAMP[0] + 3, FRAME_LAMP[1] + 7), 30, 0.44)

    return picture_of(pixels)


# the lamp's cord on the frame's picture
FRAME_LAMP = (13, 6)
FLAME = [(196, 104, 44), (255, 190, 96), (255, 236, 176)]
LAMP = ['...#...',
        '...#...',
        '..###..',
        '.#ooo#.',
        '.#oOo#.',
        '.#OOO#.',
        '.#oOo#.',
        '.#####.',
        '..###..']


def oil_lamp(pixels, corner):
    x, y = corner
    colours = {'#': POST[0], 'o': FLAME[1], 'O': FLAME[2]}
    for row, line in enumerate(LAMP):
        for column, mark in enumerate(line):
            if mark in colours:
                pixels[y + row, x + column] = (*colours[mark], 255)


def coil(pixels, head):
    """A few turns of wet rope on a peg."""
    x, y = head
    for row, (left, right) in enumerate(((2, 5), (1, 6), (0, 7), (0, 7), (0, 7), (0, 7), (1, 6), (2, 5))):
        for column in range(left, right + 1):
            hollow = 2 <= row <= 5 and 3 <= column <= 4
            if not hollow:
                pixels[y + row, x + column] = (*CORD[0 if row > 5 or column > 5 else (column + row) % 3 > 0], 255)
