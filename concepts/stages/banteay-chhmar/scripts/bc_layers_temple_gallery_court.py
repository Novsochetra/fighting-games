"""What stands behind the carved wall: face towers and tall trees in haze, the ruined court with its great
trees and roofless halls, and nearer heaps of fallen blocks. Seen over the wall and through its breaches.
"""
import numpy as np

from bc_art import pieces
from bc_layers_temple_growth import bush, grass
from bc_layers_temple_kit import by_light, canvas, dyed, flipped, image, is_leaf, noise, nth, pixels, put, ramped, smaller
from bc_layers_temple_read import asked

MIST = [(118, 138, 143), (132, 150, 152), (146, 162, 161), (162, 174, 170)]
FAR_STONE = [(104, 124, 131), (120, 139, 143), (138, 154, 154), (164, 174, 166), (190, 194, 178)]
MID_STONE = [(74, 95, 102), (90, 111, 115), (106, 125, 126), (124, 141, 136), (150, 161, 146)]
MID_LEAF = [(68, 91, 95), (82, 106, 105), (97, 119, 112), (115, 134, 119), (140, 153, 129)]
MID_BARK = [(76, 96, 102), (96, 114, 116), (122, 137, 132), (152, 162, 148)]
NEAR_STONE = [(52, 72, 80), (68, 89, 94), (86, 106, 106), (108, 125, 118), (136, 147, 132)]
NEAR_LEAF = [(50, 72, 76), (66, 90, 84), (88, 109, 90), (116, 132, 102)]
FACE_STONE = [(70, 90, 97), (94, 110, 111), (122, 132, 123), (156, 156, 134), (196, 188, 154)]
BARE = [(120, 124, 104), (150, 150, 122), (176, 172, 138)]


def towers():
    """The lead's far temple without its wall: five towers, each cut at its shoulders."""
    whole = asked('far-temple')

    return [whole.crop(box) for box in ((50, 32, 94, 94), (138, 24, 190, 94), (228, 0, 294, 94), (340, 24, 392, 94), (434, 32, 478, 94))]


def only_stone(piece):
    """The trees painted behind a tower are blue-green and pale: they go, its own stone stays."""
    values = pixels(piece)
    red, green, blue = (values[..., channel].astype(int) for channel in range(3))
    tree = (green > red + 14) & (blue > red + 4)
    inner = np.zeros(tree.shape, bool)
    middle = tree.shape[1] // 2
    for y in range(tree.shape[0]):
        half = 5 + int(y * 0.62)
        inner[y, max(middle - half, 0):middle + half] = True

    values[(tree & ~inner) | ~inner & (np.abs(np.arange(tree.shape[1]) - middle) > 24)[None]] = 0

    return image(values)


def treeline(width, base, ramp, seed, tall=(26, 52)):
    """Round crowns one behind another, their feet lost in haze."""
    rng = np.random.default_rng(seed)
    out = canvas(width)
    for row in range(2):
        x = -20
        while x < width:
            wide = int(rng.integers(40, 78))
            high = int(rng.integers(*tall)) - row * 8
            put(out, bush(wide, high, [ramp[max(tone - 1 + row, 0)] for tone in range(4)][:4], seed + x + row * 999, 8),
                x, base + row * 9 + int(rng.integers(-3, 5)))
            x += int(wide * rng.uniform(0.5, 0.9))

    values = pixels(out)
    values[base - 4:, :, :3] = np.where(values[base - 4:, :, 3:] > 0, values[base - 4:, :, :3], ramp[0])
    values[base - 4:, :, 3] = 255

    return image(values)


def gallery_far():
    out = canvas(600)
    whole = [only_stone(tower) for tower in towers()]
    out.alpha_composite(treeline(600, 132, MIST, 11, (22, 40)))
    for index, x, foot in [(0, 34, 134), (1, 104, 138), (2, 214, 140), (4, 330, 132), (3, 404, 136), (0, 526, 134)]:
        put(out, by_light(whole[index], FAR_STONE, (62, 104, 140, 176)), x, foot)

    out.alpha_composite(treeline(600, 146, [MIST[0], MIST[0], MIST[1], MIST[2]], 12, (16, 28)))

    return out


def great_tree():
    return dyed(nth('gallery-mid', 0).crop((0, 0, 158, 203)), MID_STONE, MID_LEAF, MID_BARK)


def bare_tree():
    cut = nth('gallery-mid', 0).crop((422, 24, 516, 204))
    # the scaffold beside it leaves a scrap in the air
    whole = max(pieces(cut, smallest=20), key=lambda part: part.width * part.height)

    return dyed(whole, MID_BARK, MID_LEAF, MID_BARK)


def ruin():
    return dyed(nth('gallery-mid', 0).crop((156, 62, 222, 203)), MID_STONE, MID_LEAF, MID_BARK)


def vault():
    """A length of the roofed gallery across the court, in the court's own haze."""
    whole = smaller(asked('gallery-vault'), width=360)

    return ramped(whole.crop((0, 0, 156, whole.height)), MID_STONE, (0.24, 0.5, 0.76, 0.94))


def face_tower():
    """The tower beside the wall's top at the road's end: its calm faces over the walk line, near and whole."""
    whole = max(pieces(asked('drowned-gate'), smallest=200), key=lambda part: part.width * part.height)
    small = smaller(whole.crop((0, 0, whole.width, 236)), height=140)
    values = pixels(by_light(small, FACE_STONE, (62, 100, 132, 172)))
    leaf = is_leaf(pixels(small)) & (values[..., 3] > 0) & (np.arange(small.width) > small.width * 0.76)[None]
    values[leaf] = pixels(by_light(small, MID_LEAF, (60, 90, 120, 150)))[leaf]

    return image(values)


def ground(out, base, ramp, seed):
    """Uneven ground under it all, down to the picture's foot."""
    values = pixels(out)
    rows = np.arange(values.shape[0])[:, None]
    line = base + np.round((noise(values.shape[1], 27, seed) - 0.5) * 9 + (noise(values.shape[1], 6, seed + 1) - 0.5) * 3)
    down = rows - line[None]
    for depth, colour in ((0, ramp[2]), (2, ramp[1]), (7, ramp[0])):
        values[(down >= depth)] = (*colour, 255)

    return image(values)


def gallery_mid():
    """Gaps stand where the sun does: columns 288 to 326, 384 to 432, 526 to 590 and 700 to 760."""
    out = ground(canvas(980), 146, NEAR_STONE[:3], 31)
    tree, bare = great_tree(), bare_tree()
    put(out, vault(), 128, 152)
    put(out, tree, -44, 156)
    put(out, ruin(), 322, 152)
    put(out, bare, 432, 154)
    put(out, smaller(flipped(tree), height=150), 586, 154)
    put(out, face_tower(), 792, 142)
    for x in range(0, 980, 46):
        put(out, bush(30 + x % 27, 14 + x % 9, MID_LEAF[:4], 70 + x), x + (x * 7) % 19, 153)

    return out


def rubble(kind, turned=False):
    """The lead's fallen bay up to its high end, or a few carved stones, some of them aslant."""
    if kind == 'steps':
        piece = asked('fallen-bay').crop((0, 0, 262, 180))
    else:
        piece = pieces(asked('stone-rows'), smallest=40)[3]

    piece = by_light(piece, NEAR_STONE, (52, 88, 120, 156) if kind == 'steps' else (74, 124, 152, 188))

    return flipped(piece) if turned else piece


def gallery_court():
    """Seen only through the breaches: columns 387 to 550, 570 to 790, 833 to 1035 and from 1174 on."""
    out = ground(canvas(1480), 140, NEAR_STONE[:3], 41)
    for kind, x, foot, turned in [('stones', 492, 134, 1), ('steps', 556, 164, 0), ('stones', 956, 142, 1), ('stones', 1196, 136, 0)]:
        put(out, rubble(kind, turned), x, foot)

    door = by_light(nth('gallery-mid', 0).crop((234, 104, 312, 203)), NEAR_STONE, (60, 92, 122, 156))
    put(out, door, 850, 152)
    for x in range(10, 1480, 58):
        put(out, bush(24 + x % 31, 12 + x % 11, NEAR_LEAF, 170 + x), x + (x * 5) % 23, 148)
        put(out, grass(12 + x % 7, 9, [NEAR_LEAF[1], *BARE], 270 + x), x + 30, 146)

    return out


def layers():
    return {'gallery-far': gallery_far(), 'gallery-mid': gallery_mid(), 'gallery-court': gallery_court()}
