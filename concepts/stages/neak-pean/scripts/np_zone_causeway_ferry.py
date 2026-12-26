"""The rope ferry over the last gap of the Drowned Causeway (`cwFerry32`), out of ../chatgpt/rework/cw-ferry-c.png:
a low bamboo raft, its floats seen on their ends and lying in the water up to a third.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_ferry.py"""
from np_art import pieces, save
from np_settle import settled
from np_zone_causeway_lookout import inked
from np_zone_causeway_painted import cut, tinted

# so wide the raft fills the gap it lies in but for a step of water at each end
WIDE = 50
# the old brown of the crane's bamboo
DRY = dict(multiply=(0.76, 0.8, 0.74), saturation=0.76)


def raft():
    painted = tinted(cut('rework/cw-ferry-c', WIDE, 28), **DRY)

    return settled(inked(pieces(painted, gap=2, smallest=30)[0]), 0.02)


if __name__ == '__main__':
    picture = raft()
    print(save(picture, 'decks/cwFerry32.png').name, picture.size)
