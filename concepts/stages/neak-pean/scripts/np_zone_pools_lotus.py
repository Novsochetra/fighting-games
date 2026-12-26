"""The stone lotuses of the Four Pools: two to step on in the round pool, from `o-pedestals`, and two that
fell and lie broken on the beds, from `i-paving-b`.
"""
from np_art import MISSION, painting, pieces
from np_pools_paint import stonework
from np_zone_pools_heads import CARVED, HEADS, in_garden_stone

# the painting's width at which they are 56 high, as the pool asks
STANDING_WIDE, LYING_WIDE = 244, 256
FALLEN, BROKEN = 3, 5


def found(source, width, colours=28):
    return pieces(painting(source, width=width, colours=colours), gap=2, smallest=60, rows=True)


def layers():
    whole, chipped = found(CARVED, STANDING_WIDE, 32)[len(HEADS):]
    lying = [stonework(piece) for piece in found(MISSION / 'chatgpt/rework/i-paving-b.png', LYING_WIDE)]

    return {'decks/poolLotusLeft': in_garden_stone(whole), 'decks/poolLotusRight': in_garden_stone(chipped),
            'dress/pool-lotus-fallen-a': lying[FALLEN], 'dress/pool-lotus-fallen-b': lying[BROKEN]}
