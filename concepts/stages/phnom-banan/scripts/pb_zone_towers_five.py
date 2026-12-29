"""The five towers of the last screen, off `chatgpt/towers-evening`: each cut out whole, read at the size its
place asks (the middle one nearest, the outer two farthest), cooled to blue-teal with its gold kept.
"""
import numpy as np
from PIL import Image

from pb_fit import toward
from pb_layers_cave_kit import cut, inside, read, recoloured

SOURCE = 'towers-evening'
SOURCE_WIDE = 1672
HAZE = (0x3c, 0x6e, 0x80)
# columns of the painting with nothing before the sky and the plain
OPEN = [(320, 424), (632, 688), (984, 1048), (1280, 1360), (1568, 1668)]
# each tower: left and right of its crown's room, the row under which its drawn outline takes over
# from the sky's own colours, and that outline down to its foot
TOWERS = {
    'first': (104, 312, 572, [
        (116, 560), (116, 624), (120, 625), (120, 637), (125, 638), (125, 674), (119, 676), (119, 689), (125, 690), (125, 700),
        (115, 701), (115, 714), (112, 716), (112, 729), (126, 731), (126, 771), (312, 771), (312, 733), (299, 731), (299, 716),
        (291, 715), (291, 702), (286, 700), (286, 637), (291, 636), (291, 625), (295, 623), (295, 560)]),
    'second': (424, 632, 562, [
        (434, 548), (434, 617), (438, 618), (438, 632), (444, 633), (444, 700), (438, 701), (438, 713), (432, 714), (432, 730),
        (445, 731), (445, 747), (461, 748), (461, 771), (628, 771), (628, 708), (613, 707), (609, 700), (609, 631), (613, 630),
        (613, 618), (619, 617), (619, 548)]),
    'middle': (688, 984, 560, [
        (717, 540), (717, 566), (721, 567), (721, 580), (725, 581), (728, 588), (728, 665), (718, 667), (718, 682), (711, 684),
        (711, 703), (694, 704), (694, 722), (697, 723), (697, 739), (714, 740), (714, 771), (981, 771), (981, 706), (963, 705),
        (963, 690), (954, 688), (954, 668), (949, 666), (949, 624), (945, 622), (945, 584), (951, 583), (951, 568), (957, 567), (957, 540)]),
    'fourth': (1040, 1272, 562, [
        (1056, 550), (1056, 620), (1061, 621), (1061, 632), (1067, 638), (1067, 700), (1060, 701), (1060, 716), (1055, 717), (1055, 731),
        (1074, 733), (1074, 771), (1261, 771), (1261, 732), (1248, 731), (1248, 716), (1239, 715), (1239, 701), (1234, 700), (1234, 633),
        (1239, 632), (1239, 621), (1244, 620), (1244, 550)]),
    'last': (1360, 1564, 574, [
        (1382, 562), (1382, 628), (1387, 629), (1387, 642), (1392, 643), (1392, 705), (1387, 706), (1387, 720), (1382, 721), (1382, 733),
        (1367, 734), (1367, 750), (1400, 752), (1400, 771), (1548, 771), (1548, 640), (1553, 637), (1553, 629), (1557, 628), (1557, 562)]),
}


def sky_colours(values, row, share):
    spans = [values[max(0, row - 1):row + 2, int(left * share):int(right * share)] for left, right in OPEN]

    return np.unique(np.concatenate([span.reshape(-1, 3) for span in spans]), axis=0)


def reached(open_air):
    """The open pixels that hang together with the first row's."""
    seen = np.zeros_like(open_air)
    stack = [(0, x) for x in range(open_air.shape[1]) if open_air[0, x]]
    while stack:
        y, x = stack.pop()
        if seen[y, x]:
            continue

        seen[y, x] = True
        near = [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
        stack += [(row, column) for row, column in near
                  if 0 <= row < seen.shape[0] and 0 <= column < seen.shape[1] and open_air[row, column] and not seen[row, column]]

    return seen


def cut_out(name, width):
    """The tower at that width of the whole painting; sky and plain round it are clear."""
    left, right, line, corners = TOWERS[name]
    picture = read(SOURCE, width, colours=96)
    share = width / SOURCE_WIDE
    values = np.asarray(picture).copy()
    colours = values[..., :3].astype(int)

    open_air = np.zeros(values.shape[:2], bool)
    for row in range(int(line * share)):
        kinds = sky_colours(colours, row, share)
        open_air[row] = np.abs(colours[row][:, None] - kinds[None]).sum(-1).min(axis=1) <= 14

    solid = ~reached(open_air)
    solid[int(line * share):] = inside(picture.size, [(x * share, y * share) for x, y in corners])[int(line * share):]
    solid[:, :int(left * share)] = solid[:, int(right * share):] = False
    solid[int(771 * share):] = False
    solid[:int(line * share)] &= largest(solid)[:int(line * share)]
    values[~solid] = 0
    piece = Image.fromarray(values, 'RGBA')

    return piece.crop(piece.getbbox())


def largest(solid):
    # loose wisps of cloud beside a crown are not the crown: only what hangs together with the body
    seen, stack = np.zeros_like(solid), []
    foot = np.nonzero(solid)[0].max()
    stack = [(foot, x) for x in range(solid.shape[1]) if solid[foot, x]]
    while stack:
        y, x = stack.pop()
        if seen[y, x]:
            continue

        seen[y, x] = True
        near = [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
        stack += [(row, column) for row, column in near
                  if 0 <= row < seen.shape[0] and 0 <= column < seen.shape[1] and solid[row, column] and not seen[row, column]]

    return seen


def dusk(colours):
    """Stone cools to blue-teal, moss to sage, and what the last sun touches keeps its gold."""
    red, green, blue = colours.T
    light = colours @ np.array([0.3, 0.59, 0.11])
    steps = np.array([0, 24, 48, 74, 100, 132, 255])
    cool = np.array([(0x08, 0x20, 0x2e), (0x0e, 0x2c, 0x3e), (0x18, 0x3e, 0x52), (0x2a, 0x56, 0x68), (0x46, 0x70, 0x7a), (0x74, 0x92, 0x8e), (0xa8, 0xb4, 0x9c)], float)
    stone = np.stack([np.interp(light, steps, cool[:, i]) for i in range(3)], axis=1)
    out = stone * 0.62 + colours * 0.38

    gold = (red > blue + 60) & (red > green + 14)
    out[gold] = colours[gold] * (1.02, 0.96, 0.92)
    leaf = (green > blue + 34) & (green >= red - 14) & ~gold
    out[leaf] = colours[leaf] * (0.62, 0.66, 0.8) + (6, 14, 18)
    bright = leaf & (light > 118)
    out[bright] = colours[bright] * (0.86, 0.8, 0.9)

    return out


# where each stands on the screen: its middle, the row of its foot, how wide the whole painting
# would be at its size, and how far it is into the air
PLACES = {
    'first': (19, 151, 316, 0.2),
    'last': (270, 151, 316, 0.2),
    'second': (72, 151, 356, 0.09),
    'fourth': (212, 151, 356, 0.09),
    'middle': (142, 153, 400, 0),
}
# the painted terrace they stand on: its first row, and the row of the screen that comes to
GRASS = 192
GROUND = 150
# what lies on the terrace between them: its room on the painting, where its middle and its foot come
BETWEEN = {
    'tree': [(73, 152), (108, 152), (110, 176), (96, 180), (97, 192), (84, 192), (87, 180), (74, 176)],
    'other tree': [(310, 153), (346, 153), (346, 172), (334, 179), (335, 191), (324, 191), (324, 180), (310, 172)],
    'stones': [(141, 188), (147, 176), (158, 176), (158, 167), (169, 167), (170, 192), (141, 192)],
    'low stones': [(242, 184), (250, 184), (250, 176), (262, 176), (262, 192), (242, 192)],
    'end stones': [(4, 185), (12, 184), (12, 177), (23, 177), (31, 181), (31, 192), (4, 192)],
}


def tower(name):
    *_, width, haze = PLACES[name]

    return toward(recoloured(cut_out(name, width), dusk), HAZE, haze)


def between(name):
    piece = cut(read(SOURCE, 418, colours=96), BETWEEN[name])
    values = np.asarray(piece).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    # what is blue round a crown is the plain behind it
    values[(blue > green + 4) & (blue > red + 22)] = 0
    piece = Image.fromarray(values, 'RGBA')

    return recoloured(piece.crop(piece.getbbox()), dusk)


def terrace():
    strip = recoloured(read(SOURCE, 418, colours=96).crop((0, GRASS, 418, 226)), dusk)
    values = np.asarray(strip).copy().astype(float)
    # it lies in the shade of the paving before it
    for row in range(values.shape[0]):
        share = min(0.62, max(0, row - 3) * 0.04)
        values[row, :, :3] = values[row, :, :3] * (1 - share) + np.array([0x0a, 0x20, 0x2c]) * share

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def five(wide=416):
    out = Image.new('RGBA', (wide, 216))
    ground = terrace()
    out.alpha_composite(ground.crop((0, 0, wide, ground.height)), (0, GROUND))
    laid = [
        ('tree', 45, GROUND + 1), ('other tree', 304, GROUND + 1), ('first',), ('last',), ('second',), ('fourth',),
        ('middle',), ('stones', 190, GROUND + 2), ('end stones', 106, GROUND + 2), ('low stones', 326, GROUND + 2),
    ]
    for name, *where in laid:
        piece = tower(name) if name in PLACES else between(name)
        x, foot = where or PLACES[name][:2]
        out.alpha_composite(piece, (max(0, x - piece.width // 2), foot - piece.height))

    return out
