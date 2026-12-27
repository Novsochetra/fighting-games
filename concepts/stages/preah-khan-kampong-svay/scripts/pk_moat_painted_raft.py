"""The raiders' rope raft with its bell (`sprites/boats/rope-raft-swing`, eight frames of 116 x 45, the frame of the raft before it)
and the last post of the causeway (`moat/stump-painted`), both from the sheet `moat-parts`.

    ~/flux3-env/bin/python pk_moat_painted_raft.py
"""
import numpy as np

from pk_hall_painted_east_tones import in_tones
from pk_moat_painted_keep import ASSETS, kept, reduced
from pk_moat_painted_scene import SHEET, SHORE, scene, still
from pk_moat_painted_tones import WOOD, graded, off_the_key, water_at
from pk_wall_painted_cut import LUMA, lay_on, solid
from pk_wall_painted_sheets import numbered

# the raft on the sheet; the sheet's row 31, the top of its boards, is the frame's row 29
RAFT, FRAME, UP = (222, 6, 338, 46), (45, 116), 2
# he can stand on 96 columns: the boards past them, four rows over the logs, are sawn off
BOARDS, WALKED = (31, 36), (232, 328)
# the bell, and where the sheet's own corner of it comes to in the frame, hung on the right post under the rope
BELL, HUNG = (350, 8, 361, 24), (101, 9)
# how far its lip swings, frame by frame; its loop stands still and its shoulder goes half the way
SWING, LOOP, SHOULDER = (0, 1, 2, 1, 0, -1, -2, -1), 4, 8
TONES = 14
# the stump: its box, its stones by a pixel of each and the kind it takes, and how many rows of it the water shows
STUMP = (346, 34, 372, 70)
STONES = (((358, 38), 'pale'), ((353, 48), 'rust'), ((358, 48), 'sand'), ((365, 48), 'umber'), ((353, 58), 'brown'),
          ((358, 58), 'sand'), ((365, 58), 'brown'), ((350, 66), 'umber'), ((358, 66), 'pale'), ((368, 66), 'rust'))
# its likeness is that of the bridge's own stones, on the rows of the screen from its foot on: row by row how many columns narrower
# than the post at each side and how far to the right, and no row at all where a stroke of the sun lies across
LIKENESS, FOOT_ROW, STRONG = (178, 196, 184, 210), 189, 0.8
NONE = (None, 0)
INSETS = ((0, 0), (0, 0), (1, 0), (0, 1), (2, 0), (1, -1), (3, 1), (2, 1), NONE, (3, -1), (4, 0), (3, 2), NONE, (5, 1), (4, -2), NONE,
          (7, 2), (6, 0))
# so many pictures of it, each row a pixel or so to and fro
FRAMES, ROCKS, GLASS = 4, 4, 20


def raft():
    art = graded(off_the_key(SHEET, RAFT), WOOD, TONES, rounds=0)
    top, below = (row - RAFT[1] for row in BOARDS)
    first, past = (column - RAFT[0] for column in WALKED)
    art[top:below, :first] = art[top:below, past:] = 0

    return art


def bell(way):
    art = graded(off_the_key(SHEET, BELL), WOOD, TONES, rounds=0)
    out = np.zeros((len(art), art.shape[1] + 4, 4))
    for row, line in enumerate(art):
        step = 0 if row < LOOP else round(way / 2 + 0.01) if row < SHOULDER else way
        out[row, 2 + step:2 + step + len(line)] = line

    return out


def frames():
    sheet = []
    for way in SWING:
        frame = np.zeros((*FRAME, 4))
        lay_on(frame, bell(way), HUNG[0] - 2, HUNG[1])
        lay_on(frame, raft(), 0, RAFT[1] - UP)
        sheet.append(frame)

    return np.concatenate(sheet, 1)


def stump():
    art = off_the_key(SHEET, STUMP)
    padded = np.pad(art, ((3, 3), (3, 3), (0, 0)))
    numbers = numbered(padded, padded[..., :3] @ LUMA)[0][3:-3, 3:-3]
    kinds = {numbers[row - STUMP[1], column - STUMP[0]]: kind for (column, row), kind in STONES}

    return in_tones(art, numbers, [kinds.get(number, 'brown') for number in range(1, numbers.max() + 1)], most=10, lonely=0)


def likeness(frame):
    """The post in the water before the sun: whole at its foot, then row by row more of the light comes through."""
    first, past, left, right = LIKENESS
    off = scene()[first:past, left:right] - still()[first - SHORE:past - SHORE, None]
    tones = np.clip(water_at(np.arange(past - first) + FOOT_ROW)[:, None] + off * STRONG, 0, 255)
    tones[..., 2] = np.minimum(tones[..., 2], tones[..., 1])

    out = np.zeros((past - first, right - left + 2 * ROCKS, 4))
    for row, line in enumerate(np.dstack([tones, np.full(tones.shape[:2], 255.0)])):
        inset, way = INSETS[row]
        step = ROCKS + way + round(1.4 * np.sin(frame / FRAMES * 2 * np.pi + (row // 2) * 0.9))
        if inset is not None:
            out[row, step + inset:step + len(line) - inset] = line[inset:len(line) - inset]

    return out


def standing(frame):
    return np.concatenate([np.pad(stump(), ((0, 0), (ROCKS, ROCKS), (0, 0))), reduced(likeness(frame), GLASS)])


if __name__ == '__main__':
    assert solid(raft())[BOARDS[0] - RAFT[1], WALKED[0] - RAFT[0]:WALKED[1] - RAFT[0]].all()
    kept('rope-raft-swing', frames(), folder=ASSETS / 'sprites' / 'boats')
    for frame in range(FRAMES):
        kept(f'stump-painted-{frame}', standing(frame))
