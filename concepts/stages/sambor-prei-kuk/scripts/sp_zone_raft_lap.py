"""The still moat lapping at the islets: uneven runs of foam along each foot, some a row higher or lower, that open,
close and slip with the ripple. A sheet of frames side by side, the `flow` of raft-isles.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_lap.py
"""
import numpy as np

from sp_art import save
from sp_layers_west_kit import FOLDER, folded, image

FOAM = [(240, 248, 232), (196, 226, 214), (142, 194, 182)]
FRAMES, ROWS = 4, 6
# the row of the sheet that lies on the water's line
LINE = 2


def runs(left, right, rng):
    """(first column, how long, rows off the water's line, its beat), never two alike side by side"""
    x, out, last = left, [], 0
    while x < right:
        long, gap = int(rng.integers(3, 15)), int(rng.integers(2, 11))
        off = int(rng.choice([row for row in (-1, 0, 0, 1) if row != last or row == 0]))
        out.append((x, long, off, int(rng.integers(0, FRAMES))))
        x, last = x + long + gap, off

    return out


def broken_foam(columns, rng):
    """how a run lies on a row: bright in its middle, thin at its ends, a hole in a long one"""
    long = len(columns)
    hole = int(rng.integers(3, long - 2)) if long > 8 else -1

    return [(x, 1 if i in (0, long - 1) else 0) for i, x in enumerate(columns) if i != hole]


def lap(width, spans, seed=6):
    """`spans`: (first, last column) of each foot in the water"""
    rng = np.random.default_rng(seed)
    out = np.zeros((ROWS, width * FRAMES, 4))
    for left, right in spans:
        for x, long, off, late in runs(left - 6, right + 7, rng):
            for frame in range(FRAMES):
                beat = (frame + late) % FRAMES
                shorter, slip = (0, 1, max(1, long // 3), 1)[beat], (0, 1, 1, 0)[beat]
                for column, tone in broken_foam(range(x + slip + shorter, x + slip + long), rng):
                    if 0 <= column < width:
                        out[LINE + off, frame * width + column] = (*FOAM[tone + (beat == 2)], 255)

                if beat < 2 and long > 6:
                    # what runs back off it lies a row nearer, paler
                    for column in range(x + 3 + beat, x + 3 + beat + long // 2):
                        if 0 <= column < width:
                            out[LINE + off + 1, frame * width + column] = (*FOAM[2], 255)

    return image(out)


if __name__ == '__main__':
    from sp_zone_raft_isles import ISLES, WATER, WIDTH, outline

    feet = [np.where(outline(*where)[WATER])[0] for where, _ in ISLES]
    done = lap(WIDTH, [(foot[0], foot[-1]) for foot in feet])
    save(folded(done, 8), f'{FOLDER}/raft-isles-foam.png')
    print('raft-isles-foam', done.size)
