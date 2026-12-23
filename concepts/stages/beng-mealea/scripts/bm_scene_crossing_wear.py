"""What time has done to the great tower's sunny side and to its shoulder: courses broken in the wall beside the
door, a blind window with its balusters, a crack, the green the rain leaves; and higher up a corner that has
come down, its rough heart bare, with a small tree in it. Set down in the temple's own measures (columns out
from the tower's middle, rows of the screen), so every size of it has the same scars."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_crossing_fallen import block

# the shoulder that is gone, course by course from its first row down: how far out the stone still holds
BITE = ((41, 17), (45, 16), (49, 12.5), (52, 14.5), (55, 12), (58, 16), (61, 99))
# the tree in it: its foot and its heart, how far its crown goes to both sides and up
ROOT, HEART, CROWN = (15, 60), (18.6, 49), (6.4, 5.6)
# the blind window: its left and right, its first row and its last; the panels' stones: (left, right, row, last, tone)
WINDOW = (-23, -13.4, 97.6, 107)
STONES = ((-32.6, -28.4, 96, 98.4, 4.0), (-32.6, -30, 101, 104.4, 3.0), (-29, -25, 103, 104.2, 4.0), (-32.6, -26.4, 107, 108.2, 4.0), (-27.6, -26.4, 98.4, 103, 4.5),
          (-11.6, -8.4, 96, 97.2, 4.0), (-12.4, -9.4, 103.4, 106.4, 3.0), (-25, -13, 111, 112.2, 4.0), (-19.6, -18.4, 112.2, 116, 4.0))
CRACK = ((-16, 92.6), (-17.6, 95), (-15.4, 97), (-12, 99.4), (-12.6, 102.6), (-10.4, 105), (-11.4, 109), (-9.8, 113))
# where the rain comes down the wall: (from, to, how far)
STAINS = ((-29.6, -25.4, 8), (-21, -17.6, 4), (-10.6, -7.8, 6))


def measures(away, shape):
    """The temple's own (out, row) of every pixel of a frame."""
    y, x = np.mgrid[0:shape[0], 0:shape[1]]

    return (x - away.across(0)) / away.size, 140 - (away.row(140) - y) / away.size


def bitten(tones, away):
    out, row = measures(away, tones.shape)
    holds = np.full(tones.shape, 99.0)
    for first, edge in BITE:
        holds = np.where(row >= first, edge, holds)

    gone = (out > holds) & (out < np.where(row < 53, 25.5, 22.4))
    solid = ~np.isnan(tones)
    # what the dressed stones left bare: rough courses in the shade, each with a lit lip where the next one broke
    course = np.floor((row - 41) / 3).astype(int)
    bare = solid & ~gone & (out > holds - 4.4) & (row > 49)
    tones[bare] = np.where((course + np.floor(out / 2.6)) % 2 == 0, 3.0, 3.5)[bare]
    tones[gone & (row < 61.4)] = np.nan
    empty = np.isnan(tones)
    lip = bare & np.pad(empty, ((1, 0), (0, 0)))[:-1]
    tones[lip] = 5.5
    for left, foot, wide, tall, tilt, face in ((16.6, 60.6, 6, 4, 0.4, 4.0), (20.4, 60.6, 4, 2.6, 0, 3.5), (28, 74, 5, 3.4, -0.4, 4.0)):
        block(tones, away.across(left), away.row(foot), max(2, away.long(wide)), max(2, away.long(tall)), tilt, face)


def scarred(tones, away):
    """The wall left of the great door."""
    out, row = measures(away, tones.shape)
    for left, right, top, foot, tone in STONES:
        stone = (out >= left) & (out < right) & (row >= top) & (row < foot) & ~np.isnan(tones)
        tones[stone] = tone
        # the course under a stone that is gone catches the sun
        tones[np.pad(stone, ((1, 0), (0, 0)))[:-1] & ~stone & ~np.isnan(tones)] = 6.5

    window(tones, away)
    for (x0, y0), (x1, y1) in zip(CRACK, CRACK[1:]):
        for share in np.linspace(0, 1, 12):
            tones[away.row(y0 + (y1 - y0) * share), away.across(x0 + (x1 - x0) * share)] = 3.0


def window(tones, away):
    """Balusters in a frame, stone behind them: it never let any light in."""
    left, right = away.across(WINDOW[0]), away.across(WINDOW[1])
    top, foot = away.row(WINDOW[2]), away.row(WINDOW[3])
    tones[top - 1, left - 1:right + 2] = 7.0
    tones[top:foot, left - 1], tones[top:foot, right + 1] = 6.5, 4.0
    tones[foot, left - 2:right + 3] = 7.0
    tones[foot + 1, left - 1:right + 2] = 4.0
    tones[top:foot, left:right + 1] = 3.0
    # one of them is broken off
    for number, x in enumerate(range(left + 1, right + 1, 2)):
        tones[top + (max(2, away.long(6)) if number == 2 else 0):foot, x] = 5.5

    tones[top, left:right + 1] = 2.5


def overgrown(tones, moss, away):
    """The tree on the shoulder, and the green down the wall."""
    out, row = measures(away, tones.shape)
    streaks = noise((420, 8), (2.2, 8), 9)[2][np.clip(out * 2 + 200, 0, 419).astype(int)]
    for left, right, long in STAINS:
        runs = (out >= left) & (out <= right) & (row >= 93) & (row < 94.5 + long * (0.6 + streaks)) & ~np.isnan(tones)
        moss[runs] = np.where(row < 93 + long * 0.4, 2, 4)[runs]

    for share in np.linspace(0, 1, 24):
        x, y = (ROOT[i] + (HEART[i] - ROOT[i]) * share for i in (0, 1))
        tones[away.row(y), away.across(x + 1.2 * np.sin(share * np.pi))] = 2.5

    leaf = noise((60, 60), (3, 2.2), 12)
    rough = leaf[np.clip((row - 30) * 1.0, 0, 59).astype(int), np.clip(out + 20, 0, 59).astype(int)]
    off = np.hypot((out - HEART[0]) / CROWN[0], (row - HEART[1]) / CROWN[1])
    crown = off + rough * 0.5 < 0.95
    light = (HEART[0] - out) / CROWN[0] * 0.6 + (HEART[1] - row) / CROWN[1] + rough * 0.8
    tones[crown] = 4.0
    moss[crown] = np.where(light > 0.35, 4, np.where(light > -0.45, 3, 2))[crown]

    return moss
