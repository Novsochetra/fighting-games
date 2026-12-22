"""The old frangipani on the kerb by the hoist, from its roots in the water to where its crown leaves the picture:
trunk and limbs are drawn, its leaves are the painting's own, whorl by whorl, and its flowers are drawn whole, cream
with a yellow heart. Its boughs reach over the road, and nod."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_hill_kit import without_specks
from pd_hill_terraces import frangipani_branch
from pd_kit_matter import ramp
from pd_zone_terraces_roots import shaded_under, tube

FRAMES = 4
PETAL = ramp('#8f876c', '#b9b092', '#ded5b4', '#f8f0d6')
HEART = ramp('#b9822e', '#f0b848')
# how wide the painting is laid: its leaves are then a little longer than those of the younger tree on the terrace
ACROSS = 236
# where the picture starts in the zone, its size from the screen's first row down, and the row its foot stands on
PLACE = dict(left=186, size=(166, 202), foot=136)
# where the wall its roots lie on ends
LANDING_END = 247
# the great root, over the kerb and down the face, and what forks off it, two of them bare where the terrace beside
# it has washed out; one that keeps to the paving and one fine one over the kerb: [path, thick, seed, how dark]
ROOTS = (
    (((245, 150), (253, 156), (256, 167), (263, 175), (264, 189)), (3, 1), 12, (0.5, 1.5)),
    (((248, 164), (243, 172), (241, 182), (235, 191)), (2.4, 0.9), 13, (0.9, 1.7)),
    (((239, 131), (232, 134), (226, 134), (223, 139)), (4.4, 1.4), 14, (0.1, 1)),
    (((237, 133), (236, 141), (239, 148), (238, 156)), (1.6, 0.8), 17, (0.4, 1.4)),
    (((238, 121), (240, 129), (245, 135), (247, 142), (245, 152), (249, 164), (246, 177), (249, 190), (248, 199)), (10, 1.6), 11, (0, 1.4)),
)
# the limbs before the trunk they grow out of, darker the higher they are in the crown's own shade
LIMBS = (
    (((250, 44), (254, 28), (251, 12), (254, -8)), (5, 4), 21, (0.7, 1.6)),
    (((248, 50), (238, 38), (229, 24), (216, 15), (208, 13)), (4.6, 1.8), 22, (0.5, 1.4)),
    (((250, 46), (260, 34), (274, 24), (290, 17), (303, 17)), (5, 1.8), 23, (0.3, 1.2)),
    (((276, 23), (292, 10), (310, 4), (324, 7)), (3, 1.4), 24, (0.8, 1.4)),
    (((252, 22), (262, 8), (270, -6)), (3, 2), 25, (1.2, 1.7)),
    (((239, 132), (236, 116), (241, 96), (240, 76), (248, 56), (250, 42)), (11, 6.4), 15, (0, 0.5)),
)
# each whorl of leaves: [which of the painting's two, x, row, turned over, how late it nods]
WHORLS = ((1, 262, 2, False, 0.5), (0, 236, 1, True, 0.7), (1, 210, 13, True, 0.1), (1, 324, 8, False, 0.4), (0, 302, 17, False, 0.2))
# each blossom: [x, row, how far it is turned, how wide], and the buds among them
SPRAY = ((331, 3, 0.2, 2.9), (337, 6, 0.9, 3.2), (329, 10, 0.5, 3.3), (335, 13, 0.1, 3.5), (326, 17, 0.8, 3.2), (340, 15, 0.4, 2.9),
         (332, 21, 0.6, 3.4), (338, 23, 0.0, 3.1), (333, 28, 0.3, 2.8), (206, 8, 0.4, 3.0), (212, 17, 0.7, 3.2), (203, 16, 0.1, 2.9))
BUDS = ((327, 23), (336, 30), (341, 10))
STALKS = (((325, 9), (333, 15)), ((331, 14), (333, 27)), ((330, 12), (331, 4)), ((332, 14), (339, 14)))
STALK = (96, 92, 52)


def beat(frame, late=0.0):
    return np.sin(2 * np.pi * (frame / FRAMES + late))


def whorls():
    """The painting's two whorls, each by itself without its wood: (picture, where its middle lies in it)."""
    pixels = np.asarray(graded(frangipani_branch(ACROSS), (0.78, 0.86, 0.76), 0.88)).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    pixels[(red > green - 2) | (columns > 68) & (np.minimum(np.minimum(red, green), blue) > 74)] = 0
    first, second = pixels.copy(), pixels.copy()
    # the leaves of the two cross between them: each keeps those on its own side
    first[((columns > 41) & (rows < 20) & ~((columns < 46) & (rows < 17))) | ((columns > 51) & (rows > 17)) | (columns > 55)] = 0
    second[(columns < 50) | (columns < 54) & (rows > 14)] = 0

    first[:, :17] = 0

    return (without_specks(Image.fromarray(first), 30), (36, 19)), (without_specks(Image.fromarray(second), 30), (66, 12))


def blossom(pixels, x, row, turned, wide):
    """Five petals that lie over one another like a pinwheel, each with its shaded edge, round a yellow heart."""
    for down in range(-5, 6):
        for across in range(-5, 6):
            far, turn = np.hypot(across, down), np.arctan2(down, across)
            part = ((turn + turned * 1.26 + far * 0.12) / (2 * np.pi) * 5) % 1
            if far > wide * (0.6 + 0.4 * np.sin(np.pi * part) ** 0.6):
                continue
            spot = row + down, x + across
            if not (0 <= spot[0] < pixels.shape[0] and 0 <= spot[1] < pixels.shape[1]):
                continue
            tone = 0 if part < 0.14 and far > 1 else 1 if part < 0.4 else 3 if down + across < 1 else 2
            ink = HEART[1 if down < 1 else 0] if far < 1.3 else PETAL[tone]
            pixels[spot] = (*ink.astype(int), 255)


def stood():
    """Its wood: the roots that hold the wall, then the limbs and the trunk over their joints."""
    left, (wide, tall), foot = PLACE['left'], PLACE['size'], PLACE['foot']
    roots, wood = np.zeros((tall, wide, 4), np.uint8), np.zeros((tall, wide, 4), np.uint8)
    here = lambda path: [(x - left, row) for x, row in path]
    for path, thick, seed, dark in ROOTS:
        tube(roots, here(path), thick, seed, dark)
    shaded_under(roots, until=LANDING_END - left)
    for path, thick, seed, dark in LIMBS:
        tube(wood, here(path), thick, seed, dark)
    wood[foot - 2:] = 0
    out = Image.fromarray(roots)
    out.alpha_composite(Image.fromarray(wood))

    return out


def flowered(pixels, nod):
    left = PLACE['left']
    down, aside = nod
    for start, end in STALKS:
        steps = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
        for step in range(steps + 1):
            x, row = (round(start[i] + (end[i] - start[i]) * step / steps) for i in (0, 1))
            pixels[row + down, x + aside - left] = (*STALK, 255)
    for x, row in BUDS:
        x, row = x + aside - left, row + down
        pixels[row, x], pixels[row + 1, x] = (*PETAL[2].astype(int), 255), (*PETAL[0].astype(int), 255)
    for x, row, turned, wide in SPRAY:
        blossom(pixels, x + aside - left, row + down, turned, wide)


def old_tree(frame):
    tree, leaves = stood(), whorls()
    for which, x, row, over, late in WHORLS:
        picture, (middle, line) = leaves[which]
        if over:
            picture, middle = picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT), picture.width - 1 - middle
        x += int(round(1.1 * beat(frame, late))) - PLACE['left'] - middle
        top = row + int(round(1.2 * beat(frame, late + 0.15))) - line
        tree.alpha_composite(picture, (max(x, 0), max(top, 0)), (max(-x, 0), max(-top, 0)))
    pixels = np.asarray(tree).copy()
    flowered(pixels, (int(round(1.2 * beat(frame, 0.55))) + 1, int(round(1.1 * beat(frame, 0.4)))))

    return Image.fromarray(pixels)
