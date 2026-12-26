"""What sends the raft up: the old water gate beside the well (`ride/np-well-sluice`) and its board hauled up in
three steps (`np-sluice-1..3`), from the shut gate and the open one of ChatGPT's `rework/d-sluice-open`: behind the
board an old channel runs in, a candle on its wall till the water puts it out. The water that bursts from under
it is np_water_rides.py's."""
import numpy as np
from PIL import Image

from np_rides_matter import saved
from np_settle import settled
from np_water_rides import mouth
from np_zone_conduit_cells import art
from np_zone_conduit_tone import toned

# the painting so wide that a gate in it is as wide as its place; the rows and the columns of its opening
WIDE, COLOURS, GATE = 106, 48, (37, 43)
ROWS, COLUMNS = (10, 41), (10, 27)
# the board's wood against the frame's stone: redder and a little darker
WOOD = np.array((1.06, 0.86, 0.72))
# the drain's shade on it, and the candle's own light on the channel's wall: its rows, its columns, what is as red as this
SHADE, LAMP_LIT, LAMP_ROWS, LAMP_COLUMNS, RED = 0.5, 0.92, (21, 34), (10, 16), 40
LIFTS = (10, 19, 27)


def gates():
    """The shut gate and the open one, each on its place's own size, its foot on the last row."""
    both = art('d-sluice-open', WIDE, COLOURS)
    middle = WIDE // 2
    out = []
    for half in (both[:, :middle], both[:, middle:]):
        solid = half[..., 3] > 0
        stone = half[solid.any(1)][:, solid.any(0)][-GATE[1]:, :GATE[0]]
        whole = np.zeros((GATE[1], GATE[0], 4), np.uint8)
        whole[GATE[1] - len(stone):, :stone.shape[1]] = stone
        out.append(whole)

    return out


def in_the_drain(gate, burns):
    lit = np.zeros(gate.shape[:2], bool)
    if burns:
        spot = slice(*LAMP_ROWS), slice(*LAMP_COLUMNS)
        values = gate[spot].astype(int)
        lit[spot] = values[..., 0] - values[..., 2] > RED

    return toned(gate, np.where(lit, LAMP_LIT, SHADE))


def boarded(shut):
    board = shut[ROWS[0] + 1:ROWS[1], slice(*COLUMNS), :3]
    board[:] = (board * WOOD).round()

    return shut


def drawn(shut, opened, lift):
    """The board `lift` rows up in its frame, painted water pressing out under it from the open channel."""
    (top, foot), (left, right) = ROWS, COLUMNS
    out = opened.copy()
    if lift < LIFTS[-1]:
        out[top + 1:foot - lift, left:right] = shut[top + 1 + lift:foot, left:right]

    picture = Image.fromarray(out)
    heap = lift * 5 // 9
    picture.alpha_composite(mouth(right - left, heap), (left, foot - heap))

    return picture


def build():
    shut, opened = gates()
    shut, opened, drowned = boarded(in_the_drain(shut, False)), in_the_drain(opened, True), in_the_drain(opened, False)
    saved(settled(Image.fromarray(shut)), 'np-well-sluice', 40)
    for step, lift in enumerate(LIFTS, start=1):
        behind = opened if lift < LIFTS[-1] else drowned
        saved(drawn(shut, behind, lift), f'np-sluice-{step}', 48)
