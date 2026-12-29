"""What is left of the diggers' planks on the way down (pb_shrine_planks.py lays them), with the stones that go too."""
import numpy as np
from PIL import Image

from pb_rides_depth import stepped
from pb_rides_draw import GOLD, TIMBER, coloured, round_timber, stamp
from pb_rides_matter import CREAM, MINT, SLATE

WIDE = 112
# the columns where the light finds its way between the planks
GAPS = (28, 44, 71, 89)
BOARD_CELL, STONE_CELL = 44, 22


def plank(long, seed, thick=5):
    """One plank seen along its side: lit along its top, its ends sawn, its grain running."""
    random = np.random.default_rng(seed)
    grain = np.repeat(random.normal(0, 0.5, (thick, long // 4 + 1)), 4, axis=1)[:, :long]
    tones = np.array((6.2, 4.6, 3.8, 3.0, 0.8))[:thick, None] + random.normal(0, 0.45) + grain
    tones[1:, 0], tones[:, -1] = 5.0, 0.6

    return coloured(tones, TIMBER)


def turned(piece, angle, cell):
    big = Image.new('RGBA', (cell * 6, cell * 6))
    picture = Image.fromarray(piece).resize((piece.shape[1] * 6, piece.shape[0] * 6), Image.NEAREST)
    big.alpha_composite(picture, ((big.width - picture.width) // 2, (big.height - picture.height) // 2))

    return np.asarray(big.rotate(angle, Image.NEAREST).resize((cell, cell), Image.NEAREST, (0, 0, cell * 6, cell * 6)))


def boards():
    """Four pieces of plank, each over eight turns."""
    out = np.zeros((BOARD_CELL * 4, BOARD_CELL * 8, 4), np.uint8)
    for row, long in enumerate((30, 21, 14, 25)):
        piece = plank(long, 70 + row)
        if row == 3:
            stamp(piece := np.concatenate([np.zeros((3, long, 4), np.uint8), piece, np.zeros((4, long, 4), np.uint8)]), round_timber(9, 4, 3)[:9], 8, 3)
        for column in range(8):
            stamp(out, turned(piece, column * 45 + row * 12, BOARD_CELL), column * BOARD_CELL, row * BOARD_CELL)

    return out


def stone(half, tall, colours, seed):
    y, x = np.mgrid[-tall - 1:tall + 2, -half - 1:half + 2]
    random = np.random.default_rng(seed)
    corner = random.uniform(0.78, 1.12, 9)
    turn = (np.arctan2(y, x) / (2 * np.pi) * 8) % 8
    edge = np.interp(turn, np.arange(9), np.append(corner[:8], corner[0]))
    far = np.hypot(x / half, y / tall) / edge
    tones = np.where(far < 1, 4.6 - x / half * 1.6 - y / tall * 1.9 - (far > 0.72) * (x + y > 0) * 1.4, np.nan)

    return coloured(tones, colours)


def stones():
    """Six stones: cream and mint off the folds, slate off the walls; four quarter turns each."""
    kinds = ((8, 6, CREAM), (5, 4, CREAM), (3, 3, MINT), (7, 5, SLATE), (4, 4, SLATE), (2, 2, CREAM))
    out = np.zeros((STONE_CELL * 6, STONE_CELL * 4, 4), np.uint8)
    for row, (half, tall, colours) in enumerate(kinds):
        for column in range(4):
            # the light stays where it is: each turn is a stone of its own shape, lit afresh
            piece = stone(half if column % 2 == 0 else tall, tall if column % 2 == 0 else half, colours, row * 5 + column)
            left, top = (STONE_CELL - piece.shape[1]) // 2, (STONE_CELL - piece.shape[0]) // 2
            stamp(out, piece, column * STONE_CELL + left, row * STONE_CELL + top)

    return out


def slits(tall=40):
    """The lantern's light where it falls through between the planks into the hollow: it widens and thins
    out as it goes down."""
    y, x = np.mgrid[0:tall, 0:WIDE]
    down = y / tall
    share = np.zeros((tall, WIDE))
    for at in GAPS:
        half = 1 + down * 3.4
        share = np.maximum(share, (1 - down) * (np.abs(x - at + 0.5 + (WIDE / 2 - at) * down * 0.16) < half))

    return stepped(share, (WIDE, tall), GOLD[3], 5)
