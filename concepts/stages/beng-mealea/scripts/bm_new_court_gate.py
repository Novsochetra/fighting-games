"""The last gate, the way out of the Fallen Sanctuary and into the next road: as it stands on ChatGPT's finished screen
`court-b`, and, for the road after it, the whole gate it painted alone (`gate-n`), turned round. A door has two pixels
to one of the game (src/data/doors-new-roads.js)."""
import numpy as np

from bm_new_court import cut
from bm_new_roofs import in_levels
from bm_new_sheet import keyed, saved

DOORS = 'apps/web/games/steel-and-dust-2/assets/sprites/props/doors'
WIDE, HIGH, BEFORE = 132, 138, 14
# from the zone's left edge to the door's
AT = 284
# the painted gate goes four columns to the right, and past the screen its own stones come back, turned round
GATE, MOVED = (284, 384), 4
GATE_ROWS = [(21, 17), (102, 98), (142, 138), (157, 152)]
ALONE, ALONE_AT = (56, 176), 19
ALONE_ROWS = [(26, 22), (99, 98), (135, 138), (152, 152)]


def laid(part, x, rows):
    door = np.zeros((HIGH, WIDE, 4), int)
    part = in_levels(part, rows)[:, : WIDE - x]
    top = rows[0][1] - BEFORE
    door[top : top + part.shape[0], x : x + part.shape[1]] = part

    return door


def gate():
    door = laid(cut(GATE, (0, 216)), GATE[0] + MOVED - AT, GATE_ROWS)
    ends = GATE[1] + MOVED - AT
    door[:, ends:] = door[:, 2 * ends - WIDE : ends][:, ::-1]

    return door


def alone(like):
    """The whole gate, as light and as brown as the one on the screen."""
    part = keyed('gate-n')[:, slice(*ALONE)]
    solid, model = part[..., 3] > 0, like[like[..., 3] > 0][:, :3]
    share = model.mean(axis=0) / part[solid][:, :3].mean(axis=0)
    part[solid, :3] = np.minimum(part[solid][:, :3] * share, 255)

    return laid(part, ALONE_AT, ALONE_ROWS)


def doubled(part):
    return part.repeat(2, axis=0).repeat(2, axis=1)


def main():
    door = gate()
    saved(doubled(door), f'{DOORS}/beng-mealea.png')
    saved(doubled(alone(door)[:, ::-1]), f'{DOORS}/beng-mealea-out.png')


if __name__ == '__main__':
    main()
