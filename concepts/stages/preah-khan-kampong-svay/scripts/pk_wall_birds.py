"""The myna of the Outer Wall, pixel by pixel in the painting's own inks: what it does while it sits (`road/myna-0` stands, here it
looks back over its shoulder and bends to pick). The sparrows are `pk_pixellab_birds.py`'s.

    ~/flux3-env/bin/python pk_wall_birds.py
"""
from pk_shared_flames import drawn_with
from pk_shared_lib import set_on
from pk_shared_save import save
from pk_sheet import clear

MYNA = {
    'a': '161820', 'b': 'efb94e', 'c': '3a352c', 'd': '8b6249', 'e': '655042', 'f': '60483d', 'g': '956744', 'h': '9b5a25', 'w': 'd8c8a4',
}
LOOKS = (
    '...........aaa.', '.........bbaaaa', '..........aaaca', '..........aacca', '.........dddcca', '.......ddddddca', '......eddddddda',
    '.....fffdffgdd.', '....fffacffeda.', '...aaaaffffaa..', '...awbaafaa....', '..aaaa..aaaa...', '.aaa....ahaaa..', '.a.............',
)
PICKS = (
    '..aa..............', '.aawaaa...........', '...affffddd.......', '....afffdddddd....', '....aefffgddddca..', '.....aeeffgdddcca.',
    '......aaaefdddacaa', '.........aaaaaaaaa', '..........ah..aaab', '..........ah...abb', '.........aaaa.....',
)


def myna(rows):
    """In the frame of the one that stands."""
    art = drawn_with(rows, MYNA)

    return set_on(clear(20, 26), art, 4, 20 - len(art))


def main():
    pictures = {'wall/myna-looks': myna(LOOKS), 'wall/myna-picks': myna(PICKS)}
    save(pictures, 26, hanging=tuple(pictures))


if __name__ == '__main__':
    main()
