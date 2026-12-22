"""The tower's two door guardians in the painting `pd-yeak-statues`, still stone on their pedestals: the parts
`pd_zone_court_guards.py` cuts its own pair with."""
import numpy as np
from PIL import Image, ImageOps

from pd_art import CACHE, raw_path
from pd_door_light import left_edges

PICK = 'yeak-statues'
# 157 game pixels across makes him 90 tall, twice the hero's height on a pedestal as high as his
# waist: he comes to the shoulder of the tower's porch
WIDTH, COLOURS = 157, 20
# a frangipani as big as a head lies on the club of the statue on the right; the statue on the left,
# turned round, is the same there without it: painting pixels, and the sum of a column and its twin
FLOWER = (1000, 462, 1118, 572)
TURNED = 1370
SUN = (248, 206, 104)
# the painting's top edge cut the crowns' tips: the widths of the rows that finish them
TIP = (3, 3, 1)


def without_flower():
    picture = Image.open(raw_path(PICK)).convert('RGB')
    left, top, right, bottom = FLOWER
    twin = picture.crop((TURNED - right, top, TURNED - left, bottom))
    picture.paste(ImageOps.mirror(twin), (left, top))

    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / 'pd-yeak-statues-bare.png'
    picture.save(path)

    return path


def tipped(statue):
    values = np.asarray(statue)
    top = np.flatnonzero(values[0, :, 3])
    middle = int(top.mean().round())
    crown = np.zeros((len(TIP), *values.shape[1:]), np.uint8)
    for up, wide in enumerate(TIP, start=1):
        row = slice(middle - wide // 2, middle + wide // 2 + 1)
        crown[-up, row] = values[0, row] if wide > 1 else values[0, middle]

    return Image.fromarray(np.vstack([crown, values]))


def sun_on_club(statue):
    """The part put in from the other statue has its light on the wrong side."""
    values = np.asarray(statue).copy()
    scale = WIDTH / Image.open(raw_path(PICK)).width
    rows = slice(round(FLOWER[1] * scale), round((FLOWER[3] - 40) * scale))
    edge = left_edges(values[..., 3] > 0)
    outline = edge & (np.cumsum(edge, axis=1) == 1)
    values[rows][outline[rows]] = (*SUN, 255)

    return Image.fromarray(values)
