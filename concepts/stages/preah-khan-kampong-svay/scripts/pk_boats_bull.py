"""Writes the bull: elephant.png (his body), elephant-head.png and elephant-deck.png, and prints the numbers
the game needs. See ../build/boats-art.md.
"""
import numpy as np

import pk_boats_bull_head as head
import pk_boats_bull_walk as walk
from pk_boats_bull_deck import MARGIN, SIZE as DECK_SIZE, SWINGS, WALK, WIDTH, decked
from pk_boats_bull_parts import SHIFT, SIZE, SOLES, mask, parts
from pk_boats_lib import blank, over
from pk_boats_light import calmed, far_side, folded, rimmed, shaded
from pk_boats_sheet import boxed, packed, saved
from pk_boats_timber import carts

STANDS = 8
# all four feet down, as near as a standing bull comes to walk frame 4
STANDING = {('hind', 'near'): (9, 0, 0, 2), ('hind', 'far'): (-17, 0, 0, 2), ('fore', 'near'): (15, 0, 0, 2), ('fore', 'far'): (-9, 0, 0, 2)}
# picture px from the walk line to his soles: 66 world px
RISE = 132
DECK_LEFT = 7
HEAD_LOW = 2
COLOURS = 40
# the straw and dust of the bed over his soles: its light, its body and the shade in it
BED = ((236, 198, 135), (206, 165, 101), (162, 120, 71))


def under_deck(image):
    """The deck's shadow on his back and the crown of his head; the low sun still finds his brow."""
    rows, columns = np.mgrid[:SIZE[1], :SIZE[0]]
    down = 1 - np.clip((rows - SHIFT[1] - 28) / 22, 0, 1)
    ahead = 1 - np.clip((columns - SHIFT[0] - 176) / 26, 0, 1)

    return shaded(image, 0.62 * down * ahead)


def lit_parts():
    red = mask([(76, 46), (128, 46), (128, 80), (76, 80)], 1)
    all_parts = {name: calmed(part, cloth=red) for name, part in parts().items()}
    for kind in ('hind', 'fore'):
        all_parts['far-' + kind] = far_side(all_parts[kind])
        all_parts[kind] = rimmed(all_parts[kind], (SHIFT[1] + 100, SHIFT[1] + 143))
    for name in ('cloth', 'body', 'head', 'ear'):
        all_parts[name] = under_deck(all_parts[name])

    return all_parts


def bodies(all_parts):
    walks = [walk.walking(all_parts, frame) for frame in range(walk.FRAMES)]
    stands = []
    for step in range(STANDS):
        turn = 2 * np.pi * step / STANDS
        stands.append(walk.standing(all_parts, STANDING, 0, (5 * np.sin(turn), 0)))

    return walks + stands


def strawed(frame):
    """His soles sunk in the bed: over the last rows of a foot that is down lies its straw, in tufts of uneven height, and
    never the dark line of the foot. It stays where the foot is, as that does on the ground."""
    out = frame.copy()
    last = SHIFT[1] + SOLES
    foot = np.flatnonzero(frame[last, :, 3] > 0)
    for x in foot:
        tall = 2 + (x * 7 % 5 in (0, 3)) + (x * 3 % 7 == 1) * 2
        for up in range(tall):
            if frame[last - up, x, 3]:
                out[last - up, x, :3] = BED[0 if up == tall - 1 else 1 if (x + up) % 4 else 2]

    return out


def heads(all_parts):
    frames = [head.swaying(all_parts, frame) for frame in range(head.SWAY)]
    frames += [head.lifting(all_parts, step) for step in range(head.LIFT)]
    lowered = []
    for frame in frames:
        lowered.append(over(blank(*SIZE), frame, 0, HEAD_LOW))

    return lowered


def build():
    all_parts, cells = lit_parts(), carts()
    decks = [decked(cells, all_parts, step) for step in range(SWINGS)]
    groups = [bodies(all_parts), heads(all_parts), decks]
    flat = folded([frame for group in groups for frame in group], COLOURS)
    cuts = [len(groups[0]), len(groups[0]) + len(groups[1])]

    return flat[:cuts[0]], flat[cuts[0]:cuts[1]], flat[cuts[1]:]


def main():
    walk_row = SHIFT[1] + SOLES + 1 - RISE
    deck_left = SHIFT[0] + DECK_LEFT
    body, faces, decks = build()
    body = [strawed(frame) for frame in body]
    for name, frames in (('elephant', body), ('elephant-head', faces)):
        box = boxed(frames, (deck_left, walk_row))
        saved(name, packed(frames, box))
        print(name, 'frame', box[2] - box[0], box[3] - box[1], 'frames', len(frames),
              'deckLeft', deck_left - box[0], 'topY', walk_row - box[1], 'soles', SHIFT[1] + SOLES + 1 - box[1])
        if name == 'elephant-head':
            print('  trunk tip', [(x - box[0], y + HEAD_LOW - box[1]) for x, y in map(head.lifted_tip, range(head.LIFT))])
            print('  eye', SHIFT[0] + 194 - box[0], SHIFT[1] + 56 + HEAD_LOW - box[1])
    saved('elephant-deck', packed(decks, (0, 0, *DECK_SIZE)))
    print('elephant-deck frame', *DECK_SIZE, 'frames', SWINGS, 'deckLeft', MARGIN, 'topY', WALK, 'width', WIDTH)

    return body, faces, decks


if __name__ == '__main__':
    main()
