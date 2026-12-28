"""The causeway's own planes: the lake's islets with the brick shrine and the storks' tree gone pale behind the
broken spillway, clear of the far temple; and the dark plants of the near bank in the screen's lower corners.

    ~/flux3-env/bin/python bc_zone_causeway_layers.py
"""
from PIL import Image

from bc_art import LAYERS, painting, save
from bc_dress_morning_tools import ORDERED, blank, mirrored, trim
from bc_zone_causeway_tones import is_leaf, ramped

FAR_STONE = ('#86a3a1', '#98b2ab', '#a9bfb4', '#b8cabb', '#c6d4c2', '#d3dcc8')
FAR_LEAF = ('#7f9e99', '#90ae9f', '#a3bda6', '#b5caaf')
# what is moved, by its columns in the lake's own plane, and where its left edge goes: (from, to, new left)
SHRINE = (464, 576, 664)
TREE = (678, 740, 592)
# from here on the plane is the moat's too, and stays as it is
SHARED = 780
NEAR = ('#12282d', '#1a373a', '#234845', '#2f5b4f', '#43705a')
FRONT_WIDE = 2440


def far_and_pale(picture):
    """Its own drawing in the lake's haze: seven tones between the far temple's and the spillway's."""
    return ramped(picture, (FAR_LEAF, FAR_STONE), (is_leaf,), lift=0.85)


def islets():
    lake = Image.open(LAYERS / 'lake-islets.png').convert('RGBA')
    shrine = far_and_pale(lake.crop((SHRINE[0], 0, SHRINE[1], 216)))
    tree = far_and_pale(lake.crop((TREE[0], 0, TREE[1], 216)))
    out = lake.copy()
    for left, right, _ in (SHRINE, TREE):
        out.paste((0, 0, 0, 0), (left, 0, right, 216))
    out.alpha_composite(shrine, (SHRINE[2], 0))
    out.alpha_composite(tree, (TREE[2], 0))
    assert max(SHRINE[2] + shrine.width, TREE[2] + tree.width) <= SHARED

    return out


def plants():
    """reed, lotus pads, fern, arum, grass: each on its own pixels, in the dark of the near bank."""
    whole = painting(ORDERED / 'front-plants.png', colours=48)
    boxes = ((0, 46), (50, 117), (120, 186), (193, 260), (266, 316))

    return [ramped(trim(whole.crop((left, 0, right, 133))), (NEAR,), (), lift=1.25) for left, right in boxes]


def front():
    """(plant, left edge, how many of its rows show, turned round): never two alike side by side, and
    low where the raiders fight on the flat."""
    out = blank(FRONT_WIDE, 216)
    for index, left, tall, turned in GROUPS:
        plant = KINDS[index]
        plant = mirrored(plant) if turned else plant
        out.alpha_composite(plant.crop((0, 0, plant.width, min(plant.height, tall))), (left, 216 - min(plant.height, tall)))

    return out


GROUPS = (
    (2, 548, 44, False), (4, 596, 34, True),
    (1, 806, 62, False), (2, 852, 40, True),
    (2, 1160, 30, True), (4, 1226, 26, False),
    (0, 1452, 34, True), (2, 1478, 30, False),
    (3, 1590, 58, False), (1, 1640, 50, True), (4, 1690, 30, False),
    (1, 1902, 40, False), (2, 1950, 34, True), (4, 2004, 26, True),
    (1, 2160, 54, True), (0, 2210, 50, False),
)
KINDS = plants()


if __name__ == '__main__':
    save(islets(), 'causeway-islets.png')
    save(front(), 'causeway-bank.png')
