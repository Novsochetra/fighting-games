"""What is drawn straight onto a raider's frame, a pixel at a time: the saw, the hook, a smear. A
thing this thin turned as a painting and then shrunk loses its teeth."""
import numpy as np

from bc_raider_cut import OUTLINE

FEET = (72, 92)
STEEL = [(232, 236, 240), (142, 146, 160)]
WOOD = [(150, 92, 48), (92, 56, 32)]


def pixel_grid(size):
    columns, rows = np.meshgrid(np.arange(size[0]) + 0.5, np.arange(size[1]) + 0.5)

    return columns, rows


def on_frame(point, step, shift=(0, 0)):
    """A point of the rig, painted pixels ahead of the feet and over the floor, on the frame."""
    return (FEET[0] + point[0] / step + shift[0], FEET[1] - point[1] / step + shift[1])


def outlined(solid, colours):
    """The pixels of one thing in their colours with one dark pixel round them."""
    beside = np.zeros_like(solid)
    beside[1:] |= solid[:-1]
    beside[:-1] |= solid[1:]
    beside[:, 1:] |= solid[:, :-1]
    beside[:, :-1] |= solid[:, 1:]
    out = np.zeros((*solid.shape, 4), np.uint8)
    out[solid, :3] = colours[solid]
    out[solid, 3] = 255
    out[beside & ~solid] = (*OUTLINE, 255)

    return out


def lines(size, start, angle):
    """Every pixel as (along, across) a line from `start` at `angle` degrees clockwise."""
    columns, rows = pixel_grid(size)
    radians = np.radians(angle)
    dx, dy = columns - start[0], rows - start[1]

    return dx * np.cos(radians) + dy * np.sin(radians), -dx * np.sin(radians) + dy * np.cos(radians)


def saw(size, start, angle, length):
    """A two-handled stone saw: a pale blade with teeth under it between two wooden grips."""
    along, across = lines(size, start, angle)
    # the teeth face the floor whichever way the blade points
    if np.cos(np.radians(angle)) < 0:
        across = -across
    solid = np.zeros(along.shape, bool)
    colours = np.zeros((*along.shape, 3), np.uint8)
    blade = (along >= 0) & (along <= length) & (across >= -1.5) & (across < 1.0)
    colours[blade] = STEEL[1]
    colours[blade & (across < -0.4)] = STEEL[0]
    teeth = (along >= 1) & (along <= length - 1) & (across >= 1.0) & (across < 2.0)
    teeth &= (np.floor(along) % 2 == 0)
    colours[teeth] = STEEL[0]
    solid |= blade | teeth
    for end in (0, length):
        grip = (np.abs(along - end) <= 1.0) & (across >= -4.0) & (across <= 3.5)
        colours[grip] = WOOD[1]
        colours[grip & (along - end < 0.2)] = WOOD[0]
        solid |= grip

    return outlined(solid, colours)


def smear(size, centre, turn, reach, floor, drop=None):
    """The wake of a swing from angle turn[0] to turn[1]: thin where it began, wide at the blade,
    an arc round his hands squashed so that its lowest point, `drop` under them, scrapes the floor."""
    out = np.zeros((size[1], size[0], 4), np.uint8)
    deepest = floor - centre[1] if drop is None else drop
    for count in range(500):
        share = count / 499
        angle = np.radians(turn[0] + (turn[1] - turn[0]) * share)
        wide = 1 + share * share * 8
        for deep in range(int(wide) + 1):
            x = int(centre[0] + np.cos(angle) * (reach - deep))
            y = int(centre[1] + np.sin(angle) * (deepest - deep * 0.7))
            if 0 <= x < size[0] and 0 <= y < size[1]:
                tone = STEEL[0] if deep < 2 else STEEL[1]
                # the old end of the wake breaks up
                if share > 0.4 or (x + y) % 2 == 0:
                    out[y, x] = (*tone, 255)

    return out
