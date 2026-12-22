"""The camp's dog: it sits by the fire at its left and looks into it, seen from its side, its ears up, its
tail curled over its back. 0 it sits still, 1 and 2 its tail beats and it pants, 3 an ear turns."""
from PIL import Image

from pd_zone_fields_tools import blank
from pd_zone_fields_warm import warmed

INK = (24, 19, 17)
FUR = {'k': INK, 'c': (146, 106, 66), 'l': (178, 136, 88), 's': (106, 76, 50), 'w': (206, 186, 146), 'n': (18, 15, 15), 'e': (20, 16, 14)}
BODY = (
    '......kk..kk..............',
    '......kskkck..............',
    '......kcskcck.............',
    '.....klccccck.............',
    '....klcecccck.............',
    '.kkklccccccsk.............',
    'knwwwlcccccsk.............',
    '.kwwwwccccssk.............',
    '..kkkkwwccsck.............',
    '......kwlccsck............',
    '......kwllccsck...........',
    '......kwlccccsckk.........',
    '......kwwlccccccsk........',
    '.......kwlcccccccsk.......',
    '.......kwlccsccccccsk.....',
    '.......kwlccksccllccsk....',
    '........klcckscllccccsk...',
    '........klcckkclccccccsk..',
    '........klcck.klccccccsk..',
    '........klcck.klcccccssk..',
    '.......kllcck.kkllcccssk..',
    '......kwwwcckkwwwwwccssk..',
)
TURNED = ('..........kk..............', '......kkkkck..............', '.....kscckcck.............')
# the tail's middle line from its root out to its tip, beat by beat
TAILS = (((21, 18), (22, 17), (23, 16), (23, 15), (23, 14), (22, 13), (21, 12), (20, 12)),
         ((21, 18), (22, 17), (23, 17), (24, 16), (24, 15), (24, 14), (23, 13), (22, 13)),
         ((21, 18), (22, 17), (22, 16), (22, 15), (22, 14), (21, 13), (20, 12), (19, 12)))


def tailed(out, spots):
    """A tail two pixels thick in one line of ink, pale under its tip."""
    for grown, tone in ((1, 'k'), (0, 'c')):
        for i, (x, y) in enumerate(spots):
            colour = FUR['w' if tone == 'c' and i >= len(spots) - 2 else tone]
            out[y - grown:y + 2 + grown, x - grown:x + 1 + grown] = (*colour, 255)

    return out


def drawn(rows, out):
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            out[y, x] = (*FUR[letter], 255) if letter != '.' else out[y, x]

    return out


def dog(tail, ear=False, tongue=False):
    out = drawn(BODY, tailed(blank(len(BODY[0]), len(BODY)), TAILS[tail]))
    if ear:
        out[:len(TURNED)] = drawn(TURNED, blank(len(BODY[0]), len(TURNED)))
    if tongue:
        out[8, 3:5] = (188, 92, 84, 255)
        out[9, 3] = (188, 92, 84, 255)

    return Image.fromarray(warmed(out, (-24, 6), 52, 0.14, 0.6))


def dog_pieces():
    poses = ((0, False, False), (1, False, True), (2, False, True), (0, True, False))

    return {f'fields-dog-{i}': dog(*pose) for i, pose in enumerate(poses)}
