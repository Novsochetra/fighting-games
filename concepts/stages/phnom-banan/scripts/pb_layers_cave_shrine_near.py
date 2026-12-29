"""The near side of the Shrine Cave: folded curtains under the roof, a great dripstone pillar with the
niche at its foot, and the diggers' side turning from mint to amber; and what shows in the roof's holes.
"""
import numpy as np
from PIL import Image

from pb_fit import toward
from pb_layers_cave_kit import TALL, cut, inked, mirrored, placed, read, recoloured
from pb_layers_cave_niche import FLOOR, niche
from pb_layers_cave_pale import bare, shape

NEAR_WIDE, FRONT_WIDE = 1016, 1420
INK = [(0x0e, 0x2a, 0x34), (0x14, 0x38, 0x42), (0x1c, 0x48, 0x50), (0x30, 0x64, 0x64)]
GROUND = 184
DEEPER = (0x4c, 0x80, 0x84)
CAMP = (770, 900)
AMBER = np.array([1.08, 0.86, 0.62])


def warming(picture, stretch=CAMP):
    """Lamp light takes over from day along the road, in whole columns torn at their edges."""
    values = np.asarray(picture).copy()
    rows, columns = np.mgrid[:values.shape[0], :values.shape[1]]
    ragged = columns + ((rows * 5 + columns * 3) % 17) - 8
    share = np.clip((ragged - stretch[0]) / (stretch[1] - stretch[0]), 0, 1)
    share = np.floor(share * 5)[..., None] / 5
    values[..., :3] = np.clip(np.round(values[..., :3] * (1 - share + AMBER * share)), 0, 255)

    return Image.fromarray(values, 'RGBA')


def curtains(width):
    piece = shape('folds', width)

    return piece.crop(piece.getbbox())


def near():
    low, high = curtains(560), curtains(700)
    items = [
        (shape('tall', 700), 336, -34),
        (high, 190, -34),
        (mirrored(low), 262, -30),
        (mirrored(high), 730, -30),
    ]

    return toward(placed(NEAR_WIDE, items), DEEPER, 0.26)


def camp():
    """The diggers' corner under the end of the cave: its terraces lie in lamp light, and their timber
    holds the roof up where the lantern hangs."""
    terraces, low = shape('ledges', 700), curtains(560)
    rocks = placed(NEAR_WIDE, [
        (low, 846, -12),
        (mirrored(terraces), NEAR_WIDE - terraces.width + 8, -46),
        (mirrored(low), 930, -14),
    ])
    timber = read('mine-rail', 420, keyed=True).crop((146, 109, 243, 187))
    timber = toward(timber.crop(timber.getbbox()), DEEPER, 0.3)

    return placed(NEAR_WIDE, [(warming(toward(rocks, DEEPER, 0.2)), 0, 0), (timber, 868, 172 - timber.height)])


def niche_in_its_foot():
    """One great dripstone pillar, the shrine hollowed out of its foot."""
    room = niche()
    whole = Image.new('RGBA', (room.width, TALL))
    whole.alpha_composite(shape('bell', 860).crop((0, 176, 122, 300)), (62, 0))
    values = np.asarray(whole).copy()
    values[GROUND - FLOOR + 22:] = 0
    whole = toward(Image.fromarray(values, 'RGBA'), DEEPER, 0.14)
    whole.alpha_composite(room, (0, GROUND - FLOOR))

    return whole


def olive(colours):
    red, green, blue = colours.T
    leaf = (green > red + 6) & (green > blue + 40)
    out = colours * 1.0
    out[leaf] = colours[leaf] * (0.92, 0.76, 0.86) + (4, 2, 12)

    return out


def limb(corners, width=330):
    """A piece of the roof with its roots and ferns, corners as on the picture read 480 wide."""
    piece = cut(read('cave-roof', width, keyed=True), [(x * width / 480, y * width / 480) for x, y in corners])

    return recoloured(piece.crop(piece.getbbox()), olive)


def openings():
    """Day in the roof's holes: light coming down past the torn rim, its roots and its ferns."""
    arch = bare(shape('hole', 700, whole=True), 62)
    out = placed(384, [(arch, 0, -58), (mirrored(arch).crop((20, 0, 110, arch.height)), 288, -62)])
    values = np.asarray(out).copy()
    ends = np.repeat(np.random.default_rng(8).integers(40, 64, 96), 4)
    values[np.arange(TALL)[:, None] > ends[None]] = 0
    rooted = limb([(0, 0), (112, 0), (112, 60), (84, 66), (84, 92), (62, 96), (90, 128), (88, 156), (56, 172), (0, 172)])
    ferny = limb([(136, 40), (166, 30), (200, 60), (200, 164), (136, 164)])

    return placed(384, [
        (Image.fromarray(values, 'RGBA'), 0, 0),
        (rooted, -26, -34),
        (ferny, 74, -22),
        (mirrored(rooted), 306, -46),
        (mirrored(ferny), 284, -40),
    ])


# left, top, right and foot on the sheet of columns, in shares of its size
CONES = {'group': (0.351, 0.27, 0.494, 0.95), 'mound': (0.503, 0.56, 0.712, 0.95), 'low': (0.351, 0.5, 0.413, 0.95)}


def cones(name, width=430):
    picture = read('columns', width, keyed=True)
    box = [round(share * size) for share, size in zip(CONES[name], (picture.width, picture.height) * 2)]
    piece = picture.crop(box)

    return piece.crop(piece.getbbox())


def front():
    """What stands against the light: a few dark groups in the lower corners and two hanging folds, far
    apart and never two alike beside each other."""
    group, mound, few = cones('group'), cones('mound'), cones('low', 520)
    low, high = curtains(560), curtains(700)
    items = [
        (low, 150, -52),
        (group, 352, 170),
        (mirrored(mound), 470, 186),
        (mirrored(high), 640, -66),
        (mirrored(group), 716, 186),
        (few, 700, 198),
        (mound, 1000, 180),
        (low, 1090, -50),
        (few, 1232, 190),
        (group, 1262, 182),
        (mirrored(mound), 1312, 184),
    ]

    return inked(placed(FRONT_WIDE, items), INK, (140, 180, 212))
