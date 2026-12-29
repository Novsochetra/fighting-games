"""The stony islet under the bridge's first long span, 124 x 90, its foot on the screen's: river stones
with moss, reeds and cattails among them, their drowned half the river's own teal. The Riverbank's
water ends and the bridge's begins behind it. And the goods that stand about on the landing, taken out
of the ordered barge: two baskets, two jars."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_dress_day_tools import mirrored, trim
from pb_fit import folded
from pb_zone_bridge_poles import keep
from pb_zone_bridge_things import boat, seasoned

WIDE, TALL, LINE = 124, 90, 70
WET = np.array([(20, 46, 48), (28, 60, 58), (38, 76, 70), (52, 94, 82), (76, 116, 94)], float)


def dress(name):
    return Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA')


def drowned(picture):
    """What lies under the line: the same stones in five tones of the river."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    light = values[solid][:, :3] @ (0.3, 0.59, 0.11)
    values[solid, :3] = WET[np.clip(light / 256 * 5.4, 0, 4).astype(int)].astype(np.uint8)

    return Image.fromarray(values)


def bed():
    """The heap under the water: rows of drowned stones, each row in front of the one over it."""
    out = Image.new('RGBA', (WIDE, TALL))
    stones = [drowned(dress(name)) for name in ('rb-rocks-a', 'rb-rocks-b', 'rb-rocks-c')]
    chance = np.random.default_rng(5)
    for row, reach in ((78, 40), (86, 50), (96, 58), (106, 62)):
        x = WIDE // 2 - reach
        while x < WIDE // 2 + reach - 14:
            stone = stones[int(chance.integers(3))]
            stone = mirrored(stone) if chance.random() < 0.5 else stone
            spot = (max(0, min(WIDE - stone.width, x)), row - stone.height)
            out.alpha_composite(stone.crop((0, 0, stone.width, min(stone.height, TALL - spot[1]))), spot)
            x += int(stone.width * 0.62)

    return out


def islet():
    out = bed()
    reeds, tall, tuft = dress('white-reeds-0'), dress('cattails-tall-0'), dress('bank-grass-0')
    for piece, x, foot in (
        (tall, 66, LINE - 1), (reeds, 26, LINE - 4), (mirrored(dress('cattails-0')), 88, LINE),
        (dress('rb-rocks-b'), 72, LINE + 2), (dress('rb-rocks-a'), 14, LINE + 2), (mirrored(dress('rb-rocks-c')), 52, LINE + 3),
        (tuft, 58, LINE - 6), (dress('bank-grass-low-0'), 20, LINE - 6),
    ):
        out.alpha_composite(piece, (x, foot - piece.height))

    return folded(out, 16)


def goods():
    barge = boat(2)
    baskets, jars = trim(barge.crop((25, 30, 65, 51))), trim(barge.crop((74, 32, 113, 51)))

    return folded(seasoned(baskets, turn=3, fade=0.85, light=0.95), 14), folded(jars, 14)


def build():
    keep('br-islet', islet())
    baskets, jars = goods()
    keep('br-baskets', baskets)
    keep('br-jars', jars)


if __name__ == '__main__':
    build()
