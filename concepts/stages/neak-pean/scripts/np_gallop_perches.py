"""What the friends of the Gallop wait on, and the old lift net: the stump and the net of
chatgpt/rework/g-stump.png and the long stage of chatgpt/stages.png, two sheet px to a world px. They
stand beyond the raft, so a little of the lake's air lies over them."""
from np_art import BACKDROPS, graded, pieces
from np_gallop_own import REWORK, aired, own_pixels, without_pink
from np_planes import firmed_up

DRESS = BACKDROPS / 'dress'
AIR = 0.16


def things(path, size, **light):
    return pieces(graded(without_pink(own_pixels(path, size)), **light), smallest=200)


def main():
    stump, net = things(REWORK / 'g-stump.png', 5.33, multiply=(0.78, 0.8, 0.74), saturation=0.75)
    *_, stage = things(REWORK.parent / 'stages.png', 3.92, multiply=(0.78, 0.84, 0.78), saturation=0.55)
    for name, thing in {'boy-stump': stump, 'fishing-sweep': net, 'stage': stage}.items():
        firmed_up(aired(thing, AIR)).save(DRESS / f'pale-{name}.png', optimize=True)
        print(name, thing.size)


if __name__ == '__main__':
    main()
