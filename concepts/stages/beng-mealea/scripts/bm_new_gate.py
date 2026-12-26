"""The ruined gate house on its vaults, off the finished screen `gate-a`: the picture's left edge is this many
pixels into the zone. The vaults are painted a little too low for a man to run through: their piers are longer
here, so that their floors lie where the game has them. What one stands on over the terrace is cut out of it,
each a deck of its own (onGate in 24-beng-mealea-causeway-stones.js)."""
from bm_new_front import front
from bm_new_join import boxed, taller

AT = 404
# the vaults, and the row their floors are painted on
VAULTS, PAINTED_FLOOR, DEEPER = (77, 241), 185, 7
STEPS_END = 302
SUNKEN = ((128, 185), (194, 199))
COLUMN = ((340, 359), (151, 206))
NEXT_PIER = ((361, 384), (160, 206))
# (columns, rows) of each deck, in the order they come off the painting: the house is what is left
DECKS = {
    'fallen': ((35, 69), (114, 143)),
    'drum': ((231, 257), (115, 143)),
    'eave-left': ((59, 89), (75, 91)),
    'eave-right': ((215, 245), (75, 91)),
    'gate': ((58, 246), (52, 143)),
}


def cut():
    # the terrace without its decks, and the decks
    painted = front('gate')
    decks = {}
    for name, (columns, rows) in DECKS.items():
        decks[name] = boxed(painted, columns, rows)
        painted[slice(*rows), slice(*columns)] = 0

    return painted, decks


def lay(road):
    house, _ = cut()
    house[slice(*SUNKEN[1]), slice(*SUNKEN[0])] = 0
    house[:, STEPS_END:] = 0
    house[:, :16] = 0

    house[:, slice(*VAULTS)] = taller(house[:, slice(*VAULTS)], PAINTED_FLOOR, DEEPER)[:216]
    road.lay(house, AT, 0)


def lonely_column():
    return boxed(front('gate'), *COLUMN)


def next_pier():
    return boxed(front('gate'), *NEXT_PIER)
