"""The raft's wake and bow, seen from the side, and the drips of the passages; and every picture of
water in the two colours of water it is used on."""
import numpy as np

from bm_fx_splash import stamped
from bm_fx_tools import painted
from bm_fx_water import DRIPS, clear, dash, glints, large_splash, ring_line, rings, small_splash
from bm_inks import WATER

WAKE = (112, 11)
# the flood's ramp has one step less than the moat's
PALE = [0, 1, 2, 3, 3, 4, 5, 6]
STERN = (
    '''
    ...7...7..
    ..767.76.7
    7665676677
    5655655665
    ''',
    '''
    .7...7....
    ..77.677..
    7766766.77
    5566556665
    ''',
    '''
    .....7..7.
    .77.767...
    7667666777
    6556655665
    ''',
    '''
    ..7.....7.
    .767.77.67
    7667766766
    5665655655
    ''',
)
BOW = (
    '''
    ....777......
    ..7766.7.....
    .7665........
    7665477......
    765445667777.
    6555666665566
    ''',
    '''
    ....7777.....
    ..776655.7...
    .7665...7....
    76654.6......
    7654456667777
    6655566666556
    ''',
    '''
    .............
    ..777777.....
    .76655567....
    7665...5.7...
    7655466.77677
    6655566566656
    ''',
    '''
    .............
    ...7777......
    .7766..77....
    766557...6...
    76554566776.7
    6665555666666
    ''',
)


def wake(count=4):
    """The churn at the stern on the right, drawn out into level strokes that slip away to the left."""
    random = np.random.default_rng(5)
    # eight strokes again and again, and the loop carries them along by just those eight
    lanes = list(zip(random.permutation(np.linspace(-1, 1, 8)), random.uniform(0.7, 1.3, 8)))
    strokes = [(i * 3.5, *lanes[i % 8]) for i in range(32)]
    frames = []
    for frame in range(count):
        tones = clear(*WAKE)
        for left, lane, size in strokes:
            near = ((left - frame * 28 / count) % 112) / 112
            fades = near < 0.1 + 0.12 * (lane + 1)
            long = round((3 + 8 * near) * size)
            row = round(6 + lane * (3.6 - 2 * near))
            if not fades and near * 112 + long / 2 < 102:
                dash(tones, near * 112, row, long, 4 + round(2.6 * near ** 1.3 + 0.4 * lane))

        stamped(tones, STERN[frame], 105, 7)
        frames.append(tones)

    return frames


def bow():
    """The curl under the raft's nose as it goes right: it stands up, leans over and breaks."""
    frames = []
    for i, drawing in enumerate(BOW):
        tones = clear(26, 11)
        for streak, row in enumerate((8, 9, 7)):
            dash(tones, 14 + streak * 3 + i, row, 8 - 2 * streak, 6 - streak)

        stamped(tones, drawing, 7, 8)
        frames.append(tones)

    return frames


def bead(tones, row, long):
    """One drop: a bright head low on it, a thin dim tail above."""
    for i in range(long):
        tones[row + i, 6] = 7 if i >= long - 2 else 5

    if long > 2:
        tones[row + long - 1, 5] = 5


def drip(fall, steps):
    """It swells, stretches, lets go, falls faster and faster, and rings what it lands in."""
    frames = []
    for long in (1, 2, 4):
        frames.append(clear(13, fall + 4))
        bead(frames[-1], 0, long)

    for step in range(1, steps + 1):
        frames.append(clear(13, fall + 4))
        bead(frames[-1], round((step / (steps + 0.35)) ** 2 * fall), 3 + (step > 1))

    foot = fall
    for up, wide in (((-3, -2), 5), ((-4, 3), 9), ((), 13)):
        tones = clear(13, fall + 4)
        ring_line(tones, (6, foot), (wide, 3), 7 - wide // 6, 0.3 * (wide > 9))
        for i, column in enumerate(up):
            tones[foot - 2 - i, 6 + column] = 7
            tones[foot - 3 - i, 6 - column] = 6

        frames.append(tones)

    return frames


def pictures():
    """The moat's own colours by the plain name, the flooded gallery's with `-flood`; a drip is pale
    everywhere."""
    touched = dict(glints=glints(), ring=rings(), splash=small_splash(), **{'splash-large': large_splash()})
    pale = {f'drip-{name}': drip(*size) for name, size in DRIPS.items()}
    pale |= {f'{name}-flood': frames for name, frames in touched.items()}
    golden = {**touched, 'wake': wake(), 'bow': bow()}
    inked = lambda drawings, ramp: {name: [painted(tones, ramp) for tones in frames] for name, frames in drawings.items()}

    return inked(golden, WATER['moat']) | inked(pale, WATER['flood'][PALE])
