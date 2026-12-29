"""The evening on the gate tower: each colour of the painting to the summit's own (shade in deep teal,
stone in blue-teal, what the low sun reaches in sandstone gold, never plum), the far wing one step
cooler, and a gold rim where the sun comes over its left and top edges.
"""
import numpy as np
from PIL import Image

LUMA = np.array([0.299, 0.587, 0.114])
# the painting's colour: the evening's colour
EVENING = [
    ((6, 4, 13), (10, 22, 30)), ((12, 9, 21), (14, 29, 38)), ((22, 15, 25), (20, 38, 46)),
    ((35, 22, 31), (32, 46, 50)), ((44, 29, 37), (44, 48, 46)), ((58, 32, 40), (64, 46, 40)),
    ((51, 42, 48), (32, 56, 66)), ((69, 41, 46), (82, 52, 40)), ((63, 53, 58), (40, 66, 76)),
    ((86, 44, 46), (100, 58, 40)), ((79, 54, 56), (84, 68, 56)), ((73, 64, 67), (50, 76, 84)),
    ((99, 56, 51), (118, 68, 42)), ((80, 76, 79), (58, 86, 92)), ((125, 67, 54), (140, 78, 44)),
    ((87, 83, 84), (68, 96, 100)), ((91, 92, 94), (76, 104, 104)), ((133, 83, 65), (146, 90, 52)),
    ((102, 98, 97), (92, 112, 104)), ((129, 95, 79), (132, 108, 78)), ((161, 84, 59), (170, 94, 46)),
    ((164, 97, 68), (166, 102, 54)), ((128, 111, 98), (116, 122, 100)), ((188, 99, 63), (196, 112, 52)),
    ((183, 111, 73), (188, 118, 60)), ((203, 116, 70), (210, 128, 56)), ((147, 138, 115), (140, 134, 100)),
    ((182, 132, 96), (184, 134, 80)), ((208, 134, 83), (222, 144, 66)), ((178, 156, 128), (168, 142, 100)),
    ((202, 153, 111), (204, 156, 92)), ((222, 153, 94), (236, 162, 76)), ((192, 174, 141), (184, 154, 104)),
    ((202, 188, 149), (196, 166, 108)), ((220, 184, 144), (220, 176, 108)), ((203, 194, 170), (200, 172, 118)),
    ((216, 202, 170), (214, 182, 118)), ((228, 214, 187), (232, 196, 126)), ((242, 230, 205), (244, 212, 140)),
    ((249, 240, 219), (253, 228, 160)),
]
# the wing behind the tower stands out of the low sun: this far toward the summit's slate
COOL = np.array((34, 62, 76))
RIM, TOP_LIGHT = (255, 208, 112), (240, 196, 122)
LINE = 40


def evening(picture):
    values = np.asarray(picture.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    old = np.array([cut for cut, _ in EVENING], int)
    new = np.array([lit for _, lit in EVENING], np.uint8)
    nearest = ((values[solid][:, None, :3].astype(int) - old) ** 2).sum(axis=2).argmin(axis=1)
    values[solid, :3] = new[nearest]

    return Image.fromarray(values)


def cooled(picture, steps):
    """`steps` is [from column, share toward slate], left to right; every colour it makes is the
    palette's own again."""
    values = np.asarray(picture).copy()
    palette = np.array([lit for _, lit in EVENING], float)
    for column, share in steps:
        part = values[:, column:]
        solid = part[..., 3] > 0
        mixed = part[solid][:, :3] + (COOL - part[solid][:, :3]) * share
        part[solid, :3] = palette[((mixed[:, None] - palette) ** 2).sum(axis=2).argmin(axis=1)]

    return Image.fromarray(values)


def rim_at(values, x, y, step, colour):
    # past the dark outline, which stays, to the first stone inside it
    for _ in range(4):
        if not (0 <= y < values.shape[0] and 0 <= x < values.shape[1]) or values[y, x, 3] == 0:
            return

        if values[y, x, :3] @ LUMA > LINE:
            values[y, x, :3] = colour
            return

        x, y = x + step[0], y + step[1]


def rimmed(picture):
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    left_edge = solid & ~np.roll(solid, 1, axis=1)
    top_edge = solid & ~np.roll(solid, 1, axis=0)

    for y, x in zip(*np.nonzero(top_edge)):
        rim_at(values, x, y, (0, 1), TOP_LIGHT)

    for y, x in zip(*np.nonzero(left_edge)):
        rim_at(values, x, y, (1, 0), RIM)

    return Image.fromarray(values)
