"""The land side of the dyke: the painted paddies with their village."""
import numpy as np
from PIL import Image

from np_fit import toward
from np_layers_water_things import big_parts
from np_zone_edge_kit import blank, drawn, few, lay, lit, mirrored
from np_zone_edge_tone import settled

FIELDS_WIDE = 345
# the picture runs on, empty, as far as its plane goes by
FIELDS_LONG = 1040
# where the cut starts in the painted panorama, and how far down its rows are moved
FIELDS_FROM, FIELDS_DOWN = 168, 31
HAZE = (190, 184, 148)
# the paddies hold a hazy sky, no white one, and stand back behind whoever walks before them
MISTED = dict(multiply=(0.8, 0.8, 0.72), saturation=0.72, roof=138, over=0.3)
# the paddies end in a bank that falls away to the lake: its column at this row, and its lean
BANK_AT, BANK_ROW, BANK_LEAN = 292, 72, 0.5
# from this column and row on the fields' end is seen through the culvert
THROUGH = (302, 170)
EARTH = [(92, 44, 32), (142, 66, 40), (188, 100, 54), (150, 140, 66)]


def fields():
    whole = drawn('paddies', 620)
    cut = whole.crop((FIELDS_FROM, 0, FIELDS_FROM + FIELDS_WIDE, whole.height))
    canvas = blank(FIELDS_LONG)
    land = cut.crop((0, 0, FIELDS_WIDE, 216 - FIELDS_DOWN))
    # the wood behind the village again, further on, so that no island shows over a gap in the trees
    wood = land.crop((132, 0, 196, 72))
    canvas.alpha_composite(domed(mirrored(wood), 5), (250, FIELDS_DOWN + 3))
    canvas.alpha_composite(domed(wood, 6), (284, FIELDS_DOWN - 2))
    canvas.paste((0, 0, 0, 0), (FIELDS_WIDE, 0, FIELDS_LONG, 216))
    canvas.alpha_composite(land, (0, FIELDS_DOWN))

    lit_land = bushed(banked(lit(canvas, (1.02, 0.97, 0.9), 0.8, deep=0.3)))
    land = few(hazed(toward(settled(lit_land, **MISTED), HAZE, 0.2)), 32)
    # the painting's path and brick wall, which only the culvert's far mouth would show
    land.paste((0, 0, 0, 0), (THROUGH[0], THROUGH[1], FIELDS_LONG, 216))

    return land


def banked(picture):
    """The end of the fields cut to a slope, with an earth face and grass along it."""
    pixels = np.asarray(picture).copy()
    chance = np.random.default_rng(31)
    edge = BANK_AT
    for row in range(picture.height):
        wanted = BANK_AT + max(0, row - BANK_ROW) * BANK_LEAN
        edge = int(np.clip(edge + chance.integers(-1, 3), wanted - 3, wanted + 3))
        solid = pixels[row, :edge, 3] > 0
        pixels[row, edge:] = 0
        if row > 108 and solid[-6:].all():
            face = 4 + (row // 5) % 3
            pixels[row, edge - face:edge] = (*EARTH[1 + (row % 6 < 2)], 255)
            pixels[row, edge - 1] = (*EARTH[0], 255)
            pixels[row, edge - face - 2:edge - face] = (*EARTH[3], 255)

    return Image.fromarray(pixels)


def bushed(picture):
    clumps = bushes()
    for i, (kind, row) in enumerate([(3, 112), (1, 134), (4, 152), (2, 176), (0, 196)]):
        piece = clumps[kind] if i % 2 else mirrored(clumps[kind])
        edge = int(BANK_AT + (row - BANK_ROW) * BANK_LEAN)
        lay(picture, lit(piece, (1.02, 0.98, 0.9), 0.85, deep=0.3), edge - piece.width + 8, row)

    return picture


def domed(wood, seed, top=24):
    """A cut piece of a wood given the round outline of a wood of its own, leaf by leaf."""
    pixels = np.asarray(wood).copy()
    chance = np.random.default_rng(seed)
    across = np.linspace(-1, 1, wood.width)
    round_top = top + (1 - np.sqrt(1 - across**2 * 0.98)) * 34 + np.sin(across * 9) * 3
    for x in range(wood.width):
        pixels[:int(round_top[x] + chance.integers(-1, 3)), x] = 0

    return Image.fromarray(pixels)


def hazed(picture, horizon=101, reach=60, share=0.4):
    """The air thickens toward the horizon, and over it."""
    pixels = np.asarray(picture).astype(float)
    rows = np.arange(picture.height)
    thick = np.clip(1 - (rows - horizon) / reach, 0, 1) * share
    pixels[..., :3] += (np.array(HAZE) - pixels[..., :3]) * thick[:, None, None]
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def bushes():
    """The hedge clumps of the paddies' own near bank, cleared of the water behind them."""
    whole = drawn('paddies', 620)
    boxes = [(146, 132, 190, 156), (221, 138, 263, 156), (312, 138, 364, 157), (424, 130, 472, 155), (513, 126, 557, 149)]

    return [rounded(leaves_only(whole.crop(box)), i) for i, box in enumerate(boxes)]


def rounded(clump, seed):
    """A clump's outline rounded leaf by leaf, so none ends on the straight side of its cut."""
    pixels = np.asarray(clump).copy()
    height, width = pixels.shape[:2]
    chance = np.random.default_rng(seed + 50)
    ys, xs = np.mgrid[:height, :width]
    far = np.hypot((xs - (width - 1) / 2) / (width / 2), (ys - height + 1) / height)
    pixels[far + chance.random((height, width)) * 0.22 > 1.02] = 0

    return Image.fromarray(pixels)


def leaves_only(cut):
    pixels = np.asarray(cut).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    leaf = (green >= red - 4) & (red + green + blue < 420) & (green > blue)
    pixels[~leaf] = 0

    return big_parts(Image.fromarray(pixels), 60)
