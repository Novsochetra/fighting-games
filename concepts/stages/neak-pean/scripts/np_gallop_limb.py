"""The drowned tree that leans over the raft in the last wave, from chatgpt/rework/g-dead.png: two
sheet px to a world px, its roots and trunk as they were painted."""
from np_art import graded, trimmed
from np_gallop_horse import LAKE
from np_gallop_own import REWORK, own_pixels, without_pink
from np_planes import firmed_up

SIZE = 4
# a little of the lake's air in it, as it goes by on the far side
LIGHT = {'multiply': (0.82, 0.85, 0.8), 'saturation': 0.75}


def main():
    tree = trimmed(without_pink(own_pixels(REWORK / 'g-dead.png', SIZE)))
    firmed_up(graded(tree, **LIGHT)).save(LAKE / 'np-limb.png', optimize=True)
    print(tree.size)


if __name__ == '__main__':
    main()
