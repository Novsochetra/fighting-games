"""What stands in the crypt under the fallen bay of the Carved Gallery: a lotus bud of stone on its three
steps, with the gold sash the villages still tie round it. It is laid over the crypt's light, so day
falls on it.
"""
from bc_ec_lib import RAMPS
from bc_zone_gallery_under import Under

RAMPS['sash'] = [(70, 46, 30), (120, 78, 38), (168, 114, 44), (208, 152, 56), (236, 188, 84), (250, 222, 140)]


def stand(stone, x, foot=184):
    """A lotus bud of stone on three steps: what is left of a small shrine."""
    for y, half in ((foot - 4, 15), (foot - 8, 12), (foot - 12, 9)):
        stone.rect(x - half, y, x + half, y + 3, 3)
        stone.rect(x - half, y, x + half, y, 5)
        stone.rect(x + half - 1, y + 1, x + half, y + 3, 1)

    top = foot - 23
    for row, half in enumerate((0, 1, 2, 3, 4, 5, 5, 5, 4, 3, 5)):
        stone.rect(x - half, top + row, x + half, top + row, 3)
        stone.rect(x - half, top + row, x - half + half // 2, top + row, 4)
        stone.rect(x + half - half // 3, top + row, x + half, top + row, 1)

    stone.rect(x, top + 3, x, top + 8, 2)


def sash(cloth, x, row):
    """Wound round the bud's widest part and knotted in front, its two ends hanging down."""
    cloth.rect(x - 5, row, x + 5, row, 4)
    cloth.rect(x - 5, row + 1, x + 5, row + 1, 3)
    cloth.rect(x - 5, row + 2, x + 5, row + 2, 2)
    cloth.rect(x + 4, row, x + 5, row + 2, 1)
    cloth.rect(x - 1, row, x + 1, row + 1, 5)
    cloth.rect(x - 2, row + 3, x - 1, row + 6, 4)
    cloth.rect(x + 1, row + 3, x + 2, row + 5, 3)


def shrine(width):
    stone = Under(width, 'gallery', 3)
    stand(stone, 394)

    return stone.image


def gold(width):
    cloth = Under(width, 'sash', 3)
    sash(cloth, 394, 166)

    return cloth.image
