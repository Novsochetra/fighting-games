"""Writes ox-cart-wreck.png and ox-cart-sacks-wreck.png, each with its -over: two ways for each cart to go over in seven
frames, the last of which stays. The ox is off, so its nose drops and both floors slide off ahead. In one the tail falls
back; in the other its wheel comes off and it drops on its belly (`pk_boats_wreck_off.py`). And ox-free.png and
ox-free-brown.png, the ox trotting away with its yoke and the snapped end of the pole, 3 world px of way a frame as before
the cart.
"""
import numpy as np

import pk_boats_wreck_off as off
from pk_boats_cart import COLOURS, DECK, DECK_ROW, ORIGIN, SIZE, STOREY, both_carts, stage
from pk_boats_lib import LINE, blank, landed, over, ringed, swept
from pk_boats_light import folded
from pk_boats_ox import FRAMES, SOLES, trotting
from pk_boats_sheet import boxed, packed, saved
from pk_boats_timber import beam, lashing, rail
from pk_boats_wheel import MIDDLE, emptied, turned_wheel

# room for what flies over the deck as she goes
BOX = (230, 172)
DECK_AT = (12, 28)
GROUND = ORIGIN[1] + SOLES + 1
# the share of its way each floor has fallen, and the last bounce, in px over where it comes to rest
FALLEN = (0, 0, 0, 0.55, 0.85, 1, 1)
BOUNCE = (0, 0, 0, 0, 0, 3, 0)
STEPS = len(FALLEN)
# both floors still on their posts, as they slide off: how far round, and where their middle is
SLIDES = {1: (13, (112, 122)), 2: (24, (131, 134))}
# a way to go over. `rolls`: how far the wheel has rolled on and how many degrees the nose is down, frame by frame.
# Each floor as it falls: from where it stood to where it lies, and how far round it has gone by then
TAIL_DOWN = {
    'rolls': ((2, 4), (6, 8), (10, 5), (14, -10), (18, -24), (18, -30), (17, -28)),
    'top': ((110, 70), (193, GROUND - 33), 39), 'mid': ((110, 107), (165, GROUND - 11), 4), 'rail': ((62, 58), (211, GROUND - 9), -7),
    'jar': {3: ((44, GROUND - 48), -30), 4: ((36, GROUND - 26), -66), 5: ((31, GROUND - 13), -90), 6: ((29, GROUND - 11), -96)},
    # each step from the fourth on: where it is, how high, and how far round
    'high': (((142, 98, 42), (184, 66, 96), (222, 14, 172), (230, 9, 184)), ((158, 80, 40), (170, 42, 70), (177, 9, 88), (177, 8, 88)),
             ((176, 74, 30), (194, 30, 60), (206, 7, 10), (207, 6, 0))),
}
# the wheel comes off (`pk_boats_wreck_off.py`): a floor flat before it, one across the box, the rail on the pots' side
WHEEL_OFF = {'top': ((110, 70), (196, GROUND - 11), 2), 'mid': ((104, 107), (92, GROUND - 44), -9), 'rail': ((62, 58), (62, GROUND - 7), 0),
             'high': (((142, 98, 42), (150, 60, 96), (158, 14, 170), (161, 8, 180)), ((158, 80, 40), (172, 40, 60), (187, 9, 88), (188, 8, 88)),
                      ((176, 74, 30), (206, 30, 60), (233, 7, 10), (235, 6, 0)))}
POLE_END = 150


def turned(piece, degrees, middle, to):
    """A whole piece turned about its own middle and set down with it at `to`; no pixel is blended."""
    room = 160
    canvas = blank(SIZE[0] + 2 * room, SIZE[1] + 2 * room)
    over(canvas, piece, room, room)
    angle = np.radians(degrees)

    def place(x, y):
        x, y = x - middle[0] - room, y - middle[1] - room
        return to[0] + room + x * np.cos(angle) - y * np.sin(angle), to[1] + room + x * np.sin(angle) + y * np.cos(angle)

    return landed(canvas, place)[room:-room, room:-room]


def snapped(piece, seed, end='right'):
    """One end of a timber broken off in splinters."""
    rng = np.random.default_rng(seed)
    bite = np.repeat(rng.integers(0, 7, piece.shape[0] // 2 + 1), 2)[:piece.shape[0]]
    for y, deep in enumerate(bite):
        if end == 'right':
            piece[y, piece.shape[1] - deep:] = 0
        else:
            piece[y, :deep] = 0

    return ringed(np.pad(piece, ((1, 1), (1, 1), (0, 0))))


def tail_down(cells):
    """The cart itself, its posts snapped over the first lashing and its upper floors gone."""
    whole = turned_wheel(emptied(stage(cells), ORIGIN), 8, ORIGIN)
    x, y = ORIGIN
    rng = np.random.default_rng(6)
    whole[:y + 56] = 0
    bite = 4
    for column in range(0, SIZE[0], 2):
        # splinters lean on their neighbours: a lone one would hang in the air
        bite = int(np.clip(bite + rng.integers(-3, 4), 0, 8))
        whole[:y + 56 + bite, column:column + 2] = 0
    # the braces went with the floor they held up
    whole[:y + 80, x + 49:x + 81] = 0
    whole[:y + 80, x + 93:x + 122] = 0
    whole[:y + 80, x + 158:] = 0
    cells.load.lay(whole, 1)

    return ringed(swept(whole, 30))


def lashed(cells, width, joint, tie):
    """A floor's beam with the lashing it still holds."""
    piece = np.pad(beam(cells, width, [joint], foot=49), ((2, 6), (2, 2), (0, 0)))

    return over(piece, lashing(cells, 1 + (tie > 40)), tie, 2)


def floors(cells):
    """What was over the box, each piece with its middle."""
    return ((snapped(lashed(cells, 92, 48, 30), 8), (46, 9)), (snapped(lashed(cells, 78, 30, 52), 5), (40, 9)),
            (snapped(rail(cells, (0, 20, 40)), 3), (24, 7)))


def falling(floor, way, step):
    """A piece on its way down: on at one pace, down faster and faster."""
    piece, middle = floor
    start, end, turn = way
    share = FALLEN[step]
    x = start[0] + (end[0] - start[0]) * share
    y = start[1] + (end[1] - start[1]) * share**2 - BOUNCE[step]

    return turned(piece, 6 + (turn - 6) * share, middle, (x, y))


def upper(cells):
    """Both floors on their posts, broken off the box in one piece."""
    out = stage(cells)
    out[ORIGIN[1] + 60:] = 0

    return ringed(swept(out, 30))


def going_over(cells, step, how):
    rolled, nose = how['rolls'][step]
    middle = (MIDDLE[0] + ORIGIN[0], MIDDLE[1] + ORIGIN[1])
    place = (middle[0] + rolled, GROUND - 30.5)
    if step == 0:
        return turned(turned_wheel(emptied(stage(cells), ORIGIN), 8, ORIGIN), nose, middle, place)

    out = blank(*SIZE)
    box = turned(tail_down(cells), nose, middle, place)
    if step in SLIDES:
        turn, spot = SLIDES[step]
        return over(over(out, box), turned(upper(cells), turn, (100, 120), spot))

    top, mid, side = floors(cells)
    over(out, falling(top, how['top'], step))
    over(out, box)
    over(out, falling(mid, how['mid'], step))
    over(out, falling(side, how['rail'], step))
    if step in how['jar']:
        spot, turn = how['jar'][step]
        over(out, turned(cells.load.fallen(), turn, (13, 10), spot))

    return thrown(cells, out, step, how)


def thrown(cells, out, step, how):
    """What stood on the floor over the box, flung ahead as that comes down."""
    for (piece, *_), way in zip(cells.load.high, how['high']):
        x, y, turn = way[step - 3]
        middle = (piece.shape[1] / 2, piece.shape[0] / 2)
        over(out, turned(piece, turn, middle, (x, GROUND - y)))

    return out


def losing_its_wheel(cells, step):
    """Whole and on both floors for three steps, as the other way is; then it is a box, a wheel and what fell."""
    if step == 0:
        return going_over(cells, 0, TAIL_DOWN)

    pieces = off.parts(cells, tail_down(cells))
    out = blank(*SIZE)
    if step in SLIDES:
        turn, spot = SLIDES[step]

        return over(off.hull(out, pieces, step, turned, GROUND), turned(upper(cells), turn, (100, 120), spot))

    top, mid, side = floors(cells)
    over(out, falling(top, WHEEL_OFF['top'], step))
    off.hull(out, pieces, step, turned, GROUND)
    for floor, way in ((mid, 'mid'), (side, 'rail')):
        over(out, falling(floor, WHEEL_OFF[way], step))

    return thrown(cells, off.load(out, pieces, step, turned, GROUND), step, WHEEL_OFF)


def grounded(frame):
    """Nothing under the ground, and what lies on it has its line there."""
    frame[GROUND:] = 0
    low = frame[GROUND - 1]
    low[low[:, 3] > 0] = LINE

    return ringed(swept(frame, 10))


def free_ox(cells):
    """The trot of the cart's own ox, with a snapped end of the pole at its side."""
    parts = cells.ox()
    body = parts['body']
    columns = np.arange(SIZE[0])[None, :] - ORIGIN[0]
    rows = np.arange(SIZE[1])[:, None] - ORIGIN[1]
    gone = (columns < POLE_END) & (rows >= 104)
    # the cart's shade behind his tail went with the cart
    shade = (columns < np.where(rows < 84, 160, 156)) & (body[..., 0].astype(int) - body[..., 2] < 40)
    body[gone | shade] = 0
    # his tail, where the pole hid it
    for step, tone in enumerate((0.96, 0.9, 0.84, 0.8, 0.76, 0.72, 0.68, 0.64)):
        x = ORIGIN[0] + 143 - step // 2
        body[ORIGIN[1] + 104 + step, x - 1:x + 1] = (*(np.array(cells.hide) * tone).astype(int), 255)

    return [ringed(swept(trotting(blank(*SIZE), parts, frame, ORIGIN), 12)) for frame in range(FRAMES)]


def boxed_in(frames, left, top):
    """The wreck's frames with room ahead; nothing of them may lie outside the box they are cut to."""
    falls = [np.pad(frame, ((0, 0), (0, 40), (0, 0))) for frame in frames]
    for step, frame in enumerate(falls):
        beside = np.ones(frame.shape[:2], bool)
        beside[top:top + BOX[1], left:left + BOX[0]] = False
        if (frame[..., 3][beside] > 0).any():
            raise SystemExit(f'frame {step} of the wreck leaves its box')

    return packed(falls, (left, top, left + BOX[0], top + BOX[1]))


def written(names, cells):
    ways = [going_over(cells, step, TAIL_DOWN) for step in range(STEPS)] + [losing_its_wheel(cells, step) for step in range(STEPS)]
    frames = folded([grounded(frame) for frame in ways] + free_ox(cells), COLOURS)
    walk_row, deck_left = ORIGIN[1] + DECK_ROW - STOREY, ORIGIN[0] + DECK[0]
    left, top = deck_left - DECK_AT[0], walk_row - DECK_AT[1]
    cart, free = names

    saved(f'{cart}-wreck', boxed_in(frames[:STEPS], left, top))
    saved(f'{cart}-wreck-over', boxed_in(frames[STEPS:2 * STEPS], left, top))
    print(f'{cart}-wreck frame', *BOX, 'frames', STEPS, 'deckLeft', DECK_AT[0], 'topY', DECK_AT[1])
    box = boxed(frames[2 * STEPS:], (deck_left, walk_row))
    saved(free, packed(frames[2 * STEPS:], box))
    print(free, 'frame', box[2] - box[0], box[3] - box[1], 'frames', FRAMES, 'deckLeft', deck_left - box[0], 'topY', walk_row - box[1])


def main():
    for (name, cells), free in zip(both_carts(), ('ox-free', 'ox-free-brown')):
        written((name, free), cells)


if __name__ == '__main__':
    main()
