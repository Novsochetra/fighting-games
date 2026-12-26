"""What marks the way in to the Four Pools: fallen blocks at the causeway's end, as grey-brown as the quay they lie on."""
from np_art import MISSION, graded, painting, pieces
from np_fit import folded, toward

QUAY = ((0.9, 0.87, 0.84), 0.68)


def layers():
    things = pieces(painting(MISSION / 'chatgpt/drowned-things.png', width=300, colours=24), gap=2, smallest=20)
    blocks = graded(toward(things[6], (150, 124, 90), 0.2), *QUAY)

    return {'dress/pool-way-blocks': folded(blocks, 16)}
