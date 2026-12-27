"""Ten more frames for the bull's head, for where he stands in water: his trunk goes down to it, straight, and
then curls from there to his mouth. They go after the frames `pk_boats_bull.py` wrote, on its palette, and the
sheet grows down to his soles' row, where the water is. Run it after that one.
"""
import numpy as np
from PIL import Image

import pk_boats_bull_head as head
from pk_boats_bull import DECK_LEFT, HEAD_LOW, RISE, lit_parts
from pk_boats_bull_parts import SHIFT, SIZE, SOLES
from pk_boats_lib import BOATS, blank, over, ringed, skin_of
from pk_boats_sheet import saved

FRAME, OWN, TOP_Y, LEFT_X = 136, 28, -12, -132
LOWERS, CURLS = 4, 6
# the trunk's headings from its root to its tip, 0 down, 90 ahead, less than nothing back under him
DOWN = [15, 8, 3, 0, -2, -4, -4, -2]
MOUTH = [22, 16, 2, -34, -84, -132, -172, -196]
# how far his head turns: bowed to the water, up as he drinks
BOWED, RAISED = -5, 3


def eased(share):
    share = np.clip(share, 0, 1)

    return share * share * (3 - 2 * share)


def bent_line(start, end, share):
    """From one set of headings to another, the tip first and the root after it, as a trunk reaches."""
    line, at = head.dense(head.HANGS)
    along = at / at[-1]
    part = eased(share * 1.5 - (1 - along) * 0.5)
    heading = start(along) * (1 - part) + end(along) * part
    moved = np.stack([np.sin(heading), np.cos(heading)], 1) * (at[1] - at[0])

    return line, line[0] + np.cumsum(moved, 0) - moved[0], heading


def headed(degrees):
    return lambda along: np.radians(np.interp(along, np.linspace(0, 1, len(degrees)), degrees))


def hanging(along):
    line, _ = head.dense(head.HANGS)

    return np.interp(along, np.linspace(0, 1, len(line)), head.headings(line))


def crowned(trunk, edge, face):
    """The line a bent trunk gets across its root, where his face goes on over it: one skin with no line in it."""
    ring = (edge[..., 3] > 0) & (trunk[..., 3] == 0)
    under = np.zeros(ring.shape, bool)
    under[:-1] = trunk[1:, :, 3] > 0

    return ring & under & (face[..., 3] > 0)


def posed(parts, line, target, heading, turn):
    """His head turned so far with that trunk on it, put together as `lifting` does."""
    rows, columns = np.mgrid[:SIZE[1], :SIZE[0]] - np.array(SHIFT[::-1])[:, None, None]
    out = head.turned(parts['head'], turn)
    face = ringed(head.turned(head.face_of(parts['head']), turn))
    out[columns > 186] = face[columns > 186]

    trunk = head.turned(head.trunk_bent(parts['trunk'], line, target, heading - head.headings(line)), turn)
    edge = ringed(trunk.copy())
    at_root = (rows < head.PART[0] - 4) & (columns < head.PART[1] + 12) | crowned(trunk, edge, out)
    edge[at_root] = trunk[at_root]
    over(out, edge)
    over(out, ringed(head.turned(skin_of(parts['tusk']), turn)))
    over(out, head.turned(parts['ear'], turn))
    x, y = head.turned_to(head.GLINT, turn)
    out[y, x] = parts['head'][SHIFT[1] + head.GLINT[1], SHIFT[0] + head.GLINT[0]]

    return over(blank(*SIZE), out, 0, HEAD_LOW)


def frames(parts):
    down, mouth = headed(DOWN), headed(MOUTH)
    for i in range(LOWERS):
        share = (i + 1) / LOWERS
        yield posed(parts, *bent_line(hanging, down, share), BOWED * eased(share))

    for i in range(CURLS):
        share = (i + 1) / CURLS
        yield posed(parts, *bent_line(down, mouth, share), BOWED + (RAISED - BOWED) * eased(share))


def on_palette(frame, palette):
    out = frame.copy()
    ys, xs = np.nonzero(frame[..., 3])
    apart = ((frame[ys, xs, None, :3].astype(int) - palette[None].astype(int)) ** 2).sum(-1)
    out[ys, xs, :3] = palette[apart.argmin(1)]
    out[ys, xs, 3] = 255

    return out


def main():
    sheet = np.array(Image.open(BOATS / 'elephant-head.png').convert('RGBA'))[:, :FRAME * OWN]
    palette = np.unique(sheet[sheet[..., 3] > 0][:, :3], axis=0)
    walk_row, deck_left = SHIFT[1] + SOLES + 1 - RISE, SHIFT[0] + DECK_LEFT
    top, left = walk_row - TOP_Y, deck_left - LEFT_X
    height = SHIFT[1] + SOLES + 1 - top

    made = [on_palette(frame, palette) for frame in frames(lit_parts())]
    out = blank(FRAME * (OWN + len(made)), height)
    out[:sheet.shape[0], :sheet.shape[1]] = sheet[:height]
    for i, frame in enumerate(made):
        x = (OWN + i) * FRAME
        part = frame[top:top + height, left:left + FRAME]
        out[:, x:x + part.shape[1]] = part
        spilt = (frame[..., 3] > 0).sum() - (part[..., 3] > 0).sum()
        if spilt:
            print(f'  frame {OWN + i}: {spilt} px under the water or off the sheet')

    saved('elephant-head', out)
    print('elephant-head frame', FRAME, height, 'frames', OWN + len(made), 'drinks from', OWN)


if __name__ == '__main__':
    main()
