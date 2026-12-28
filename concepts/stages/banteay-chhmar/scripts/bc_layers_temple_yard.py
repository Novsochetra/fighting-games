"""The Numbering Yard's planes in steel-blue dusk: the wall and trees with small lamps far off, the great
heap with its towers and the incline up its side, rows of sorted stone, cranes and sheds, and the nearer
stacks of pale stone.
"""
import numpy as np
from PIL import ImageDraw

from bc_art import pieces
from bc_layers_temple_gallery_court import ground, treeline
from bc_layers_temple_growth import bush, grass
from bc_layers_temple_kit import by_light, canvas, dyed, field, flipped, image, nth, pixels, put, smaller
from bc_layers_temple_masonry import courses, moulding
from bc_layers_temple_read import asked, read
from bc_layers_temple_stones import crane, halo, heap, inked, lamp, stack

HAZE = [(82, 103, 124), (94, 115, 133), (110, 128, 141), (130, 142, 146)]
FAR_STONE = [(84, 104, 123), (94, 113, 130), (107, 124, 136), (124, 136, 142), (152, 152, 147)]
HEAP_STONE = [(58, 80, 102), (74, 96, 115), (94, 114, 128), (126, 138, 141), (184, 174, 152)]
HEAP_TREE = [(54, 77, 98), (66, 90, 109), (82, 105, 119), (106, 124, 130)]
MID_STONE = [(66, 87, 107), (80, 100, 117), (98, 115, 127), (120, 131, 136), (158, 157, 146)]
MID_WOOD = [(52, 66, 80), (76, 80, 84), (112, 100, 88), (152, 128, 100)]
MID_LEAF = [(48, 70, 86), (62, 86, 95), (82, 104, 103), (108, 124, 112)]
NEAR_STONE = [(54, 72, 88), (80, 94, 104), (112, 118, 118), (146, 145, 132), (190, 180, 154)]
CLOTH = [(58, 80, 86), (84, 102, 96), (114, 124, 105), (150, 150, 120)]
NEAR_WOOD = [(48, 58, 68), (84, 74, 66), (124, 99, 74), (166, 133, 94)]
SAND = [(96, 106, 112), (124, 126, 120), (156, 150, 132), (190, 178, 150)]
AMBER, FLAME = (255, 184, 98), (255, 232, 170)
STRAW = [(84, 92, 90), (124, 118, 96), (164, 150, 110), (196, 178, 132)]


def lit(out, x, y, radius):
    out.alpha_composite(halo(radius, AMBER, x), (max(x - radius, 0), max(y - radius, 0)),
                        (max(radius - x, 0), max(radius - y, 0)))


def yard_far():
    """The temple's own wall from the inside, its lamps in uneven groups, trees behind it."""
    out = canvas(500)
    out.alpha_composite(treeline(500, 126, HAZE, 21, (24, 38)))
    face = np.concatenate([moulding(500, [4, 3, 2, 0], 5), courses(500, 22, 6, (5, 7), (9, 18)), courses(500, 74, 7, (6, 8), (9, 18), 1)])
    values = pixels(inked(face, FAR_STONE))
    broken = np.round(field((1, 500), 13, 8)[0] * 5) * 3
    values[np.arange(100)[:, None] < broken[None]] = 0
    out.alpha_composite(image(values), (0, 108))
    draw = ImageDraw.Draw(out)
    for x, y in [(34, 124), (52, 126), (131, 123), (210, 126), (224, 122), (231, 127), (330, 124), (402, 122), (421, 126)]:
        lit(out, x, y, 8)
        draw.rectangle((x - 1, y - 1, x, y), fill=(*FLAME, 255))

    return out


def moved(values, columns, right, up):
    """Paints `columns` over with the heap from `right` columns on and `up` rows higher, so its stones run on."""
    left, end = columns
    rows = np.arange(values.shape[0])
    source = rows - up
    patch = values[np.clip(source, 0, None)][:, left + right:end + right].copy()
    patch[source < 0] = 0
    values[:, left:end] = patch


def cleared(values):
    """The heap alone with its incline: the painting's scaffold and dead trunk read as a rack, and its
    trees on the left hide the pale horizon."""
    height, width = values.shape[:2]
    moved(values, (218, 264), 46, 12)
    moved(values, (172, 190), 20, 14)
    rail = 216 - (np.arange(width) - 64) * 0.708
    above = np.arange(height)[:, None] < rail[None] - 2
    values[above & (np.arange(width) < 222)[None]] = 0
    # the top of the incline rounds off into the heap instead of standing up as a corner
    for x in range(214, 264):
        values[:int(118 - (x - 214) * 0.62 + 3 * np.sin(x / 3)), x] = 0

    # the crown behind the left tower would end in an upright cut
    for x in range(264, 291):
        values[:int(95 - (x - 264) * 0.45), x] = 0

    return values


def yard_heap():
    whole = read('yard-far', 515, True)
    values = pixels(whole)
    # the painting's ground is a flat black band
    values[whole.height - 12:] = 0
    piece = dyed(image(values), HEAP_STONE, None, None, 0.06)
    full = canvas(515)
    put(full, piece, 0, 232)
    out = canvas(564)
    put(out, image(cleared(pixels(full))), -56, 216)
    for x, wide, tall, foot in [(412, 70, 60, 168), (456, 84, 78, 190), (500, 64, 52, 170), (424, 90, 60, 216), (474, 90, 56, 216)]:
        put(out, bush(wide, tall, HEAP_TREE, 500 + x), x, foot)

    return out


def shed(ramp_roof, stone):
    piece = nth('yard-mid', 1)

    return dyed(piece, stone, None, ramp_roof)


def mid_ground(width, base, ramp, seed):
    out = canvas(width)
    out = ground(out, base, [ramp[0], ramp[1], ramp[2]], seed)
    values = pixels(out)
    ripple = field((216, width), (40, 3), seed + 4)
    solid = values[..., 3] > 0
    rows = np.arange(216)[:, None]
    values[solid & (ripple > 0.62) & (rows > base + 4), :3] = ramp[1]
    values[solid & (ripple > 0.8) & (rows > base + 4), :3] = ramp[2]

    return image(values)


def of_stone(piece, stone, wood, cloth=None):
    """A stack of the lead's: all of it stone but the bearers it stands on, its tag and its cords."""
    out = pixels(by_light(piece, stone, (74, 122, 150, 186)))
    values = pixels(piece)
    red, green, blue = (values[..., channel].astype(int) for channel in range(3))
    timber = (red > green + 30) & (red > blue + 44) & (values[..., 3] > 0)
    timber[-8:] = values[-8:, :, 3] > 0
    if cloth:
        olive = (blue < red * 0.68) & (values[..., 3] > 0) & ~timber
        out[olive] = pixels(by_light(piece, cloth, (84, 108, 128)))[olive]

    tone = np.clip(red // 62, 0, 3)
    out[timber, :3] = np.array(wood, np.uint8)[tone[timber]]

    return image(out)


def stacks(stone, wood, cloth):
    names = ('low', 'tall', 'tarp', 'little', 'wide')
    found = {name: of_stone(piece, stone, wood, cloth if name == 'tarp' else None)
             for name, piece in zip(names, pieces(asked('stone-rows'), smallest=40))}
    # without its loose top stone the tall one ends inside the picture
    found['tall'] = found['tall'].crop((0, 28, 95, 160))

    return found


def fig():
    """The great tree over a doorway, without the shed painted beside it."""
    values = pixels(nth('yard-mid', 3).crop((0, 0, 201, 184)))
    values[76:, 146:] = 0

    return dyed(image(values), MID_STONE, MID_LEAF, MID_STONE)


def yard_mid():
    out = mid_ground(700, 140, [MID_STONE[0], MID_STONE[1], MID_STONE[2]], 51)
    slab = stack(26, 1, MID_STONE, 3).crop((0, 0, 26, 14))
    hoist, small = crane(100, 38, MID_WOOD[1:], slab), crane(66, 26, MID_WOOD[1:])
    heaped = {name: smaller(piece, height=int(piece.height * 0.56)) for name, piece in stacks(MID_STONE, MID_WOOD, MID_LEAF).items()}
    put(out, fig(), 498, 154)
    for name, x, foot, turned in [('low', -10, 146, 0), ('little', 134, 147, 0), ('wide', 190, 146, 0), ('little', 256, 148, 1),
                                  ('low', 312, 146, 1), ('tall', 372, 147, 0), ('tarp', 474, 148, 0), ('little', 648, 149, 0)]:
        put(out, flipped(heaped[name]) if turned else heaped[name], x, foot)

    put(out, small, 26, 146)
    put(out, hoist, 400, 146)
    put(out, smaller(shed(MID_WOOD, MID_STONE), height=58), 286, 151)
    for x, tall, turned in [(106, 40, 0), (250, 44, 1), (366, 40, 1), (494, 42, 0), (668, 40, 1)]:
        pole = lamp(tall, MID_WOOD, FLAME, turned)
        put(out, pole, x, 148)
        lit(out, x + (4 if turned else 15), 148 - tall + 10, 15)

    return out


def yard_near():
    """Low things at the start, where the sun stands; gaps where the heap's three towers pass."""
    out = mid_ground(930, 146, SAND, 61)
    big = stacks(NEAR_STONE, NEAR_WOOD, CLOTH)
    for name, x, foot, turned in [('little', 6, 150, 0), ('tarp', 346, 151, 0), ('low', 452, 150, 0), ('tall', 560, 152, 0),
                                  ('little', 690, 150, 1), ('wide', 806, 151, 1)]:
        put(out, flipped(big[name]) if turned else big[name], x, foot)

    for x, wide_heap, tall_heap in [(150, 74, 26), (262, 50, 16), (524, 44, 16), (752, 50, 18)]:
        put(out, heap(wide_heap, tall_heap, NEAR_STONE, 90 + x, (10, 18)), x, 153)

    for x, tall_pole, turned in [(232, 66, 0), (436, 70, 1), (664, 64, 0), (906, 66, 1)]:
        put(out, lamp(tall_pole, NEAR_WOOD, FLAME, turned), x, 151)
        lit(out, x + (4 if turned else 15), 151 - tall_pole + 10, 22)

    for x in range(4, 930, 53):
        put(out, grass(10 + x % 9, 7, STRAW, 370 + x), x + (x * 7) % 29, 152)

    return out


def layers():
    return {'yard-far': yard_far(), 'yard-heap': yard_heap(), 'yard-mid': yard_mid(), 'yard-near': yard_near()}
