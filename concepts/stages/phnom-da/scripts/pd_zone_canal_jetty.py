"""What still stands of the old jetty off the near landing, 48 over the ferry's deck: one span of grey boards on
three piles, torn off at both ends, with a fisher's trap hung to dry under it and the stumps of the rest going
off to its left. Flat from the side, light from the left; its water is on row LINE, its boards on row WALK."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_drowned import MOSS, in_the_flood, weathered
from pd_zone_canal_gate_growth import creeper
from pd_zone_canal_glow import west_lit
from pd_zone_canal_jetty_hung import ROPE, krama, trap
from pd_zone_canal_limbs import limb, snapped
from pd_zone_canal_things import curve, drawn

WIDTH, LINE, UNDER = 126, 74, 9
WALK = LINE - 51
SPAN = (44, 108)
BOARD = tones('26241f', '4d4a3f', '7b7462', 'a69c80', 'cdc3a0')
BEAM = tones('1d1d1d', '35342f', '55513f')
RING = (178, 170, 138)
SHADED = tones('363b3a', '4b4f4a')
# piles: column of the foot, rows its head stands over the boards (below them if less than 0), lean, how thick
PILES = [(50, -3, 1, 6), (77, -3, -1, 6), (103, 21, 0, 6)]
# what is left of the next spans: column, rows over the water, lean, how thick
STUMPS = [(9, 20, 3, 6), (28, 8, -1, 5), (118, 10, 2, 5)]


def jetty():
    chance = np.random.default_rng(17)
    pixels = drawn(WIDTH, LINE + UNDER)
    limb(pixels, [(11, LINE - 18), (20, LINE - 10), (32, LINE + 1)], (4, 3), 12)
    for x, tall, lean, thick in STUMPS:
        pile(pixels, (x, LINE - tall), lean, thick, chance)
    # the far row of piles, seen between the near ones
    for x in (62, 92):
        far_pile(pixels, x)
    brace(pixels, (53, LINE - 8), (75, WALK + 9))
    for x, over, lean, thick in PILES:
        pile(pixels, (x, WALK - over), lean, thick, chance)

    weathered(pixels)
    for down, share in enumerate((0.5, 0.5, 0.6, 0.6, 0.7, 0.8, 0.88)):
        row = pixels[WALK + 7 + down]
        row[:, :3] = row[:, :3] * share
    boards(pixels, chance)
    trap(pixels, (84, WALK + 7))
    lashings(pixels)
    krama(pixels, (103, WALK - 15))
    for x, top, long in ((47, WALK + 5, 13), (51, WALK + 6, 7), (106, WALK + 6, 9)):
        creeper(pixels, x, top, long, chance)
    west_lit(pixels, 0.3, (0, WALK + 7, WIDTH, LINE - 6))
    in_the_flood(pixels, LINE, (27, 65))

    return picture_of(pixels)


def pile(pixels, head, lean, thick, chance):
    x, top = head
    limb(pixels, [(x, LINE + 2), (x + lean, top)], (thick + 1, thick), int(chance.integers(1, 90)))
    if not WALK - 6 < top < WALK + 6:
        snapped(pixels, (x + lean, top), (int(chance.choice((-1, 1))), -int(chance.integers(2, 5))), int(chance.integers(1, 90)))
        # moss across the tall one's head over the net read as a face
        if top > WALK:
            pixels[top + 2, x + lean - 2:x + lean + 1, :3] = MOSS[1]


def far_pile(pixels, x):
    for row in range(WALK + 4, LINE - 3):
        for across, tone in enumerate((1, 1, 0, 0)):
            pixels[row, x + across] = (*SHADED[tone], 255)
    # its foot goes under in a dim ring, further off than the near ones'
    for step in range(-2, 6):
        if step not in (1, 2):
            pixels[LINE - 3, x + step] = (*RING, 150)


def brace(pixels, start, end):
    path = curve([start, end])
    for x, y in path:
        for down, tone in enumerate((2, 1, 0)):
            pixels[y + down, x] = (*BOARD[tone], 255)


def boards(pixels, chance, span=SPAN, walk=WALK, hangs=True):
    """Boards laid across, seen on their ends, each its own tone, one gone; under them the beam that carries
    them, longer than they are where the next span tore away, and a board left hanging by its last nail."""
    left, right = span
    for x in range(left - 5, right + 9):
        ragged = x < left - 2 or x > right + 5
        for down, tone in enumerate((2, 1, 0)):
            if not (ragged and (x + down) % 2):
                pixels[walk + 4 + down, x] = (*BEAM[tone if x % 23 else 0], 255)

    x = left
    while x < right:
        wide = min(int(chance.integers(5, 9)), right - x)
        warm = int(chance.integers(-1, 2))
        for column in range(x, x + wide):
            joint = column == x + wide - 1
            for down, tone in enumerate((4, 3, 2, 1)):
                tone = (2, 1, 0, 0)[down] if joint else int(np.clip(tone + (warm if down else min(warm, 0)), 1, 4))
                pixels[walk + down, column] = (*BOARD[tone], 255)
        if chance.random() < 0.3:
            pixels[walk, x:x + wide - 1, :3] = MOSS[1]
            pixels[walk + 1, x:x + max(1, wide - 3), :3] = MOSS[0]
        x += wide

    if hangs:
        hanging_board(pixels, (left - 2, walk + 3))


def hanging_board(pixels, corner):
    x, y = corner
    for step in range(15):
        column = x - step // 4
        for across, tone in enumerate((3, 2, 1, 0)):
            if step < 13 or (across + step) % 2:
                pixels[y + step, column + across - 3] = (*BOARD[tone], 255)


def lashings(pixels):
    """Rope round each pile's head and the beam, the turns aslant, one end left hanging."""
    for x, turns in ((51, (5, 8)), (76, (5, 8, 10)), (103, (5, 9))):
        for turn in turns:
            for step in range(-4, 5):
                row = WALK + turn - step // 4
                pixels[row, x + step] = (*ROPE[2 if step < 0 else 1], 255)
                pixels[row + 1, x + step, :3] = pixels[row + 1, x + step, :3] * 0.6
    for step in range(9):
        pixels[WALK + 11 + step, 81 - (step > 5)] = (*ROPE[1 if step % 3 else 2], 255)
