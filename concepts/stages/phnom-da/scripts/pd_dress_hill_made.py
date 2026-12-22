"""The hill's pieces that are put together from more than one painted thing, or that move."""
import numpy as np
from PIL import Image

from pd_dress_hill_lift import region, shadowed, without_blush, without_strays
from pd_dress_hill_tone import toned


def leaning(picture, reach, root=0.0, power=1.4):
    """The picture bent to the right by the wind, `reach` pixels at its top; what lies below `root`
    (a share of its height, from the foot) stands still."""
    pixels = np.asarray(picture)
    height, width = pixels.shape[:2]
    out = np.zeros((height, width + 4, 4), np.uint8)
    for row in range(height):
        up = max(0.0, (1 - (row + 1) / height - root) / (1 - root))
        shift = 1 + int(round(reach * up**power))
        out[row, shift : shift + width] = pixels[row]

    return Image.fromarray(out)


def swayed(picture, reach=2, root=0.0):
    """Three frames in the storm's wind, which comes from the left: played there and back."""
    return [leaning(picture, bend, root) for bend in (0, reach / 2, reach)]


def trailing(picture, reach=2):
    """What hangs from an edge, its loose ends moved by the same wind."""
    pixels = np.asarray(picture)
    height, width = pixels.shape[:2]
    out = []
    for bend in (0, reach / 2, reach):
        moved = np.zeros((height, width + 4, 4), np.uint8)
        for row in range(height):
            shift = 1 + int(round(bend * (row / height) ** 1.5))
            moved[row, shift : shift + width] = pixels[row]
        out.append(Image.fromarray(moved))

    return out


PUDDLES = {
    'cut': [(214, 206, 190), (150, 112, 74), (74, 40, 26)],
    'terrace': [(222, 226, 218), (128, 138, 136), (58, 58, 58)],
    'cave': [(196, 208, 204), (104, 112, 108), (44, 42, 42)],
}


def puddle(zone, width, seed):
    """Rain standing in a hollow of the floor, seen from the side: two rows of water in a dark
    hollow, with the sky's light sliding along it."""
    light, water, deep = (np.array(colour) for colour in PUDDLES[zone])
    rng = np.random.default_rng(seed)
    dashes = [(int(rng.integers(2, width - 5)), int(rng.integers(3, 7))) for _ in range(max(2, width // 10))]
    out = []
    for frame in range(3):
        pixels = np.zeros((3, width, 4), np.uint8)
        pixels[0, 1 : width - 1] = (*water, 255)
        pixels[1, 1 : width - 1] = (*(water * 0.55 + deep * 0.45).astype(int), 255)
        pixels[2, 3 : width - 3] = (*deep, 200)
        for start, length in dashes:
            slid = start + frame
            pixels[0, slid : min(slid + length, width - 2)] = (*light, 255)
        pixels[1, 1] = pixels[1, width - 2] = (*deep, 255)
        out.append(Image.fromarray(pixels))

    return out


def frangipani(box, zone):
    """Its crown alone is cleaned as a plant is: the trunk is brown and stays so."""
    tree = without_blush(without_strays(region('summit-near', box)))
    crown = tree.height * 6 // 10
    leaves = without_blush(tree.crop((0, 0, tree.width, crown)), plant=True, reach=1)
    pixels = np.asarray(tree).copy()
    pixels[:crown] = np.asarray(leaves)

    return [shadowed(frame, zone) for frame in swayed(toned(Image.fromarray(pixels), zone), 1, root=0.3)]


def made():
    """The frames each put-together piece plays."""
    out = {'terrace-frangipani-0': frangipani((0, 42, 79, 116), 'terrace')}
    pools = {'cut': (18, 30), 'cave': (16, 28), 'terrace': (18, 34)}
    for zone, widths in pools.items():
        for i, width in enumerate(widths):
            out[f'{zone}-puddle-{i}'] = puddle(zone, width, i + 3)

    return out
