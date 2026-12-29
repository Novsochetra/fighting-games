"""The cliff of the plank walk, one wall from its foot over the valley to the mouth of the cave: the
fluted face, the brow the cave opens under, the ledge half way, and the timber that holds the walk.
Run it to write `cliff-face.png` and the planks' sheet."""
import numpy as np
from PIL import Image

from pb_art import grown, labelled, save
from pb_fit import folded
from pb_layers_day_cliff import BLUE_SHADE, FROM, edge, rock
from pb_layers_day_kit import TALL, mix, rgb
from pb_zone_shrine_hollow import hollow
from pb_zone_shrine_walk import FLOOR, WALK, lip, rock_ledge, walk_timber, worn_corners

WIDE = 560
# the painted face lies this far left of the zone's own columns, and up
SOURCE = (184, 14)
OPEN_EDGE = [(0, -152), (18, -148), (32, -126), (48, -114), (70, -106), (92, -108), (106, -116), (124, -128), (142, -133),
             (158, -140), (172, -152), (184, -170), (196, -196), (206, -224), (216, -256)]
# the hole of the cave's mouth, column by column: where its brow ends and where its floor begins
BROW = [(8, 92), (14, 72), (22, 58), (34, 46), (52, 38), (76, 33), (104, 27), (140, 22)]
JAMB = [(92, 8), (104, 6), (120, 9)]
END = 128
INDOORS = '#3c6466'


def columns_of(row, stops):
    return np.interp(row, *zip(*stops))


def tree_of(source):
    """The fig's own pixels, leaves and wood in one piece, so that its crown may stand out over the
    valley past the edge of the rock."""
    red, green, blue = (source[..., i].astype(int) for i in range(3))
    leaf = (green > red + 4) & (green > blue + 22)
    dark = (red + green + blue < 190) & (green >= blue - 6)
    close = grown(leaf | dark, 1)
    close = ~grown(~close, 1)
    labels, count = labelled(close[:64, :170])
    sizes = [(labels == label).sum() for label in range(1, count + 1)]
    crown = np.zeros(close.shape, bool)
    crown[:64, :170] = labels == 1 + int(np.argmax(sizes))

    return crown


def wander(rows, seed, most=7):
    chance = np.random.default_rng(seed)
    walk = [0]
    for _ in range(rows - 1):
        walk.append(int(np.clip(walk[-1] + chance.choice([-1, 0, 0, 1]), -most, most)))

    return walk


def is_open(offset, row, brow):
    """Inside the mouth: under the brow, right of the jamb and over the floor's steps."""
    if offset < 5 or offset >= END:
        return offset >= END and brow[offset] <= row < WALK

    floor = next((WALK - rise for first, last, rise in FLOOR if first * 16 <= offset < last * 16), 120)
    jamb = columns_of(row, JAMB) if row >= 92 else 5

    return brow[offset] <= row < floor and offset >= jamb


def brow_rows():
    """The brow's lower edge: it follows its bow in short teeth, as the rock breaks off in flutes."""
    chance = np.random.default_rng(12)
    rows = {}
    offset = 5
    while offset < 146:
        wide = int(chance.integers(3, 8))
        tooth = int(chance.choice([0, 0, 2, 3, 5, 8]))
        for column in range(offset, offset + wide):
            middle = 1 - abs(column - offset - wide / 2) / (wide / 2 + 0.5)
            rows[column] = round(columns_of(max(column, 8), BROW) + tooth * middle)

        offset += wide

    return rows


def face():
    source = np.asarray(rock())
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    left = edge(OPEN_EDGE, 5) + FROM
    brow = brow_rows()
    tree, sway = tree_of(source), wander(TALL, 21)
    for row in range(TALL):
        for offset in range(-200, END + 12):
            column, line = offset + SOURCE[0], row + SOURCE[1]
            if not 0 <= column < source.shape[1] or line >= source.shape[0]:
                continue

            outside = offset < left[row]
            leafy = outside and row < 60 and tree[line, column]
            if (outside and not leafy) or is_open(offset, row, brow):
                continue

            colour = source[line, column, :3].astype(float)
            out[row, offset - FROM, :3] = lit(colour, offset, row, (left[row], brow, sway[row]))
            out[row, offset - FROM, 3] = 255

    return out


def lit(colour, offset, row, edges):
    left, brow, sway = edges
    if 0 <= offset - left < 2 and row > 40:
        colour = mix(colour, rgb('#fff0c4'), 0.55)

    # it turns out of the sun into the cave, a flute at a time
    inside = np.clip((offset + sway * 1.4 + (offset * 5 % 7) - 14) / 118, 0, 1)
    colour = mix(colour, rgb(INDOORS), round(inside * 5) / 5 * 0.66)

    # the under side of the brow and the cheek of the jamb lie in shade
    if offset >= 5 and offset in brow and row < brow[offset]:
        near = np.clip(1 - (brow[offset] - row) / 16, 0, 1)
        colour = mix(colour, rgb('#26484c'), round(near * 4) / 4 * 0.62)
    elif -12 < offset and 60 <= row < 120:
        near = np.clip((offset + 12) / 20, 0, 1)
        colour = mix(colour, rgb(BLUE_SHADE), round(near * 4) / 4 * 0.6)

    return colour


def cliff():
    out = face()
    hollow(out, (26 - FROM, 150, 108 - FROM, 230), seed=6, water=204, texture=205, down=98)
    walk_timber(out)
    rock_ledge(out)
    lip(out)
    worn_corners(out)

    return folded(Image.fromarray(out, 'RGBA'), 48)


if __name__ == '__main__':
    save(cliff(), 'cliff-face.png')
