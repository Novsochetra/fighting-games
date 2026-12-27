"""The water under the gate's terrace, seen through the drain's mouth, in the tones of the moat before it (`moat/drain-dusk`), and the
strokes of it that run out (`moat/drain-dusk-flow-0` to `-5`): the pictures of `pk_hall_painted_drain.py`, which are the galleries' brown
and are kept in `build/rework/old/moat`.

    ~/flux3-env/bin/python pk_moat_painted_drain.py
"""
import numpy as np
from PIL import Image

from pk_hall_painted_drain import MOAT as BROWN
from pk_moat_painted_keep import kept
from pk_moat_painted_tones import graded

STILL = ((30, (22, 25, 24)), (36, (26, 31, 29)), (42, (32, 38, 35)), (50, (40, 46, 42)))
FLOW = ((50, (44, 50, 45)), (60, (58, 60, 50)), (76, (88, 78, 56)), (98, (132, 104, 66)))
# its lighter half begins on one column: row by row that goes so far to one side or the other
UNEVEN = (3, -4, -1, 6, -7, 1, 4, -2, -9, 5, 0)


def picture(name):
    return np.array(Image.open(BROWN / f'{name}.png').convert('RGBA')).astype(float)


def still():
    own = picture('drain-water')
    columns = np.arange(own.shape[1])

    return np.stack([line[np.clip(columns - UNEVEN[row % len(UNEVEN)], 0, columns[-1])] for row, line in enumerate(own)])


if __name__ == '__main__':
    kept('drain-dusk', graded(still(), STILL, 6, rounds=0))
    for frame in range(6):
        kept(f'drain-dusk-flow-{frame}', graded(picture(f'drain-flow-{frame}'), FLOW, 6, rounds=0))
