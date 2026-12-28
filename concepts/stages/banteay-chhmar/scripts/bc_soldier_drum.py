"""The Wall Drummer: a barrel drum on a cord before him and only his hands, from stone-drummer."""
import numpy as np

from bc_soldier_frames import Soldier, board
from bc_soldier_legs import Gait, Leg, foot_grid, leg_grid, sunk
from bc_soldier_poses import Pose, breathed
from bc_soldier_wall import wall_rows

NAME = 'stone-drummer'
STEP, FLOOR = 9.6, 668
WIDE = 250


def pose(left, at):
    """Every upright pose stands alike, `left` the column its rear heel begins."""
    x = left - 54

    def lit(pixels):
        """The painting has his legs and the drum's skin in the dark: both come up to the rest of him."""
        out = pixels.astype(float)
        down, across = np.mgrid[: out.shape[0], : out.shape[1]]
        skin = ((across - x - 131) / 35) ** 2 + ((down - 404) / 60) ** 2 < 1
        out[(down > 462) & (across < x + 150), :3] *= 1.5
        out[(down > 484), :3] *= 1.25
        out[skin, :3] *= 1.9

        return out.clip(0, 255).astype(np.uint8)

    return Pose(NAME, (left - 8, 50, left + WIDE, 680), at, FLOOR, STEP, eye=(x + 158, 126), crack=(x + 226, 420),
                flakes=(((x + 86, 208), 'rust', 'wide'), ((x + 90, 420), 'moss', 'long'), ((x + 150, 430), 'moss', 'small'),
                        ((x + 236, 350), 'rust', 'small')), also=lit)


POSES = {
    'left': pose(54, 160),
    'both': pose(418, 524),
    'up': pose(780, 886),
    'right': pose(1141, 1247),
    'rest': pose(1867, 1973),
    'hit': Pose(NAME, (1472, 90, 1806, 680), 1610, FLOOR, STEP, eye=(1568, 128), crack=(1740, 420),
                flakes=(((1550, 222), 'rust', 'wide'), ((1580, 420), 'moss', 'long'), ((1640, 430), 'moss', 'small'),
                        ((1748, 350), 'rust', 'small'))),
}

LEG = (([(88, 440), (142, 440), (142, 500), (126, 552), (74, 552), (76, 520), (88, 500)], ((112, 462), (98, 540))),
       ([(70, 520), (128, 520), (124, 556), (100, 632), (60, 632), (64, 560)], ((98, 540), (80, 626))),
       ([(48, 622), (140, 622), (140, 670), (48, 670)], (80, 626), FLOOR))
GAIT = Gait(pace=4, lift=(2, 4, 2), hips=17, aside={'near': -2, 'far': 2}, drop=(1, 1, 1, 0, 1, 1, 1, 0),
            pitch=(6, 0, 0, 0, -14, -26, -10, 4))
UPPER = [(x + 364, y) for x, y in ((0, 0), (310, 0), (310, 486), (140, 486), (138, 462), (96, 458), (60, 452), (0, 452))]
DRUM = Soldier(POSES, belt=36, neck=50, legs={'near': Leg(NAME, *LEG, light=1.6), 'far': Leg(NAME, *LEG, light=1.6)}, gait=GAIT, upper=UPPER,
               walks='both')


def beat():
    """Both hands high, both down together, then the left and the right on the way out of it."""
    posed = DRUM.posed

    return [posed('left'), posed('up'), posed('up', breath=(0, 1)), posed('both', breath=(1, 2)), posed('both', breath=(1, 1)),
            posed('left'), posed('both', breath=(0, 1)), posed('right')]


def knelt(down, bow=0):
    """On one knee: the rear shin along the floor, the drum lowered with him by `down`."""
    out, near, far = board(), DRUM.legs['near'], DRUM.legs['far']
    origin = np.array([600.0, 500.0])
    folded = down / 9
    for leg, hip, ankle, foot, pitch, darker in (
        (far, (4, 22 - down), (8 + 2 * folded, 5), (round(8 + 2 * folded), 0), 0, 1),
        (near, (-4, 22 - down), (-6 - 8 * folded, 5 - 2 * folded), (round(-6 - 8 * folded), 0), round(-60 * folded), 0),
    ):
        points = [origin + np.array([along, -up]) * STEP for along, up in (hip, ankle)]
        out.lay(leg_grid(leg, *points, STEP, tuple(origin)), darker=darker)
        cells = foot_grid(leg, pitch, STEP)
        out.lay(cells, foot[0], foot[1] + sunk(cells), darker=darker)

    upper = DRUM.poses['both'].grid(keep=DRUM.above_hem)
    out.lay(breathed(upper, (0, bow), DRUM.belt, DRUM.neck), 0, -down)

    return out


def kneel():
    return [knelt(4), knelt(9), knelt(9, 1), knelt(9, 2)]


ROWS = {'idle': DRUM.idle, 'walk': DRUM.walk, 'attack': beat, 'hurt': DRUM.hurt, 'ko': DRUM.fallen, 'kneel': kneel}

ROWS |= wall_rows(DRUM, knelt(8))
