"""The four paintings of the Causeway's ground, toned and cut for Pixelize's tile maker (`chatgpt/way/cut/`).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_ground.py
"""
import numpy as np
from PIL import Image

from road_earth import CELL, OVER, cells_of, winding
from sd_art import MISSION, cleared, graded, grown

WAY = MISSION / 'chatgpt/way'
CUT = WAY / 'cut'
MAGENTA = (255, 0, 255)
# a strip of straw is painted beside the block; laid on every slab it would hide them, so it stays out of the tiles
STRAW = (860, 100, 1536, 260)
# two carved stones are painted, and the inside comes again every fifteen metres: a plain block of the same painting lies over
# one of them
PLAIN = (787, 500, 1146, 653)
CARVED = (73, 586, 433, 755)
# pale star-shaped spots of lichen, the same each time: at game size they read as signs
SPOTS = [
    (360, 0, 530, 120), (10, 310, 145, 455), (1330, 70, 1392, 120), (960, 420, 1005, 465), (1055, 680, 1125, 745),
    (1240, 765, 1325, 870), (400, 905, 485, 985), (560, 670, 612, 720),
]
SHIFTS = (72, -72, 104, -104, 48, -48)
# a grey stone of the ring is cut through at an inner corner and stays there as a pale bar: the red stone under it covers it
RING_GREY = (1358, 604, 1430, 676)
RING_RED = (1358, 676, 1430, 748)
LICHEN_SHIFTS = (32, -32, 48, -48, 64, -64)
MARGIN = 40
# the tile maker keeps 15 pixels of a long top: this fits the pale slabs and a little of the red blocks in there
TOP_SCALE = 0.62
FLAT = (65, 30, 22)
DEEP = {'multiply': (0.8, 0.82, 0.8), 'saturation': 0.9}
# moved so that only red stone, and no cut grey one, comes to lie at the corners
MOVED = (736, 1024)
# the inside is the quiet part: a hero fights before it
TONES = {
    'block': {'multiply': (0.9, 0.92, 0.9), 'saturation': 0.8},
    # painted a little pink; the sandstone of Banteay Srei is a warm sand
    'top': {'multiply': (0.88, 0.95, 0.8), 'saturation': 0.86},
    'earth': {'multiply': (0.84, 0.86, 0.8), 'saturation': 0.72},
    'under': {'multiply': (0.62, 0.62, 0.6), 'saturation': 0.72},
}


def filled(block, earth):
    """the block's flat dark middle shows at every inner corner of the ground, so the painted inside goes in there"""
    rgb = np.asarray(block).astype(int)
    flat = np.abs(rgb - np.array(FLAT)).sum(-1) < 40

    deep = np.roll(np.asarray(graded(earth, **DEEP).convert('RGB')), MOVED, (0, 1))

    return Image.fromarray(np.where(flat[..., None], deep, rgb).astype(np.uint8))


def grey(rgb):
    return rgb[..., 1] > rgb[..., 0] * 0.66


def without_white_lichen(block):
    """the same small white stars lie on many of the block's stones and come back at every edge"""
    rgb = np.asarray(block).astype(int).copy()
    white = grown((rgb[..., 1] > rgb[..., 0] * 0.9) & (rgb.sum(-1) > 250), CELL)
    for shift in LICHEN_SHIFTS:
        beside, free = np.roll(rgb, shift, 0), ~np.roll(white, shift, 0)
        stone = (beside[..., 1] > 30) & (beside.sum(-1) > 150) & (rgb[..., 1] > 30)
        use = white & free & stone
        rgb[use], white = beside[use], white & ~use

    return Image.fromarray(rgb.astype(np.uint8))


def without_spots(painted):
    """each spot takes the red stone painted a hand beside it"""
    rgb = np.asarray(painted).astype(int).copy()
    for left, top, right, foot in SPOTS:
        for shift in SHIFTS:
            box = slice(top, foot), slice(left, right)
            beside = np.roll(rgb, shift, 1)[box]
            use = grown(grey(rgb[box]), CELL) & ~grey(beside) & (beside.sum(-1) > 150)
            rgb[box] = np.where(use[..., None] & grey(rgb[box]).any(), beside, rgb[box])

    return Image.fromarray(rgb.astype(np.uint8))


def toned(name):
    painted = Image.open(WAY / f'way-{name}.png').convert('RGB')
    if name == 'block':
        painted.paste(painted.crop(RING_RED), RING_GREY)
        painted = without_white_lichen(painted)
        painted = filled(painted, Image.open(WAY / 'way-earth.png').convert('RGB'))

    if name == 'earth':
        painted = without_spots(painted)
        left, top, right, foot = CARVED
        painted.paste(painted.crop(PLAIN).resize((right - left, foot - top), Image.Resampling.NEAREST), (left, top))

        return graded(painted, **TONES[name]).convert('RGB')

    out = Image.new('RGBA', painted.size, MAGENTA)
    out.alpha_composite(graded(cleared(painted), **TONES[name]))

    return out.convert('RGB')


def end_to_end(sheet):
    """the two painted rows of slabs in one, each from its slabs' tops to a little of the blocks under them"""
    rgb = np.asarray(sheet).astype(int)
    solid = ~((rgb[..., 0] > rgb[..., 1] + 90) & (rgb[..., 2] > rgb[..., 1] + 90))
    full = np.nonzero(solid.mean(1) > 0.5)[0]
    gap = np.nonzero(np.diff(full) > 40)[0][0]
    tops = full[0], full[gap + 1]

    out = Image.new('RGB', (sheet.width * 2, 250), MAGENTA)
    for i, top in enumerate(tops):
        out.paste(sheet.crop((0, top - 60, sheet.width, top + 190 - 60)), (i * sheet.width, 0))

    return out.resize(tuple(round(side * TOP_SCALE) for side in out.size), Image.Resampling.BOX)


def going_down(painted):
    cells = cells_of(painted)
    cost = np.abs(cells[:OVER] - cells[-OVER:]).sum(-1) ** 1.5
    _, way = min((winding(cost, start) for start in range(4, OVER - 4)), key=lambda found: found[0])

    pixels = np.asarray(painted)
    out = pixels[: -OVER * CELL].copy()
    for column, row in enumerate(way):
        across = slice(column * CELL, (column + 1) * CELL)
        out[: row * CELL, across] = pixels[-OVER * CELL :][: row * CELL, across]

    return Image.fromarray(out)


def hanging(sheet):
    strip = sheet.crop((0, 150, sheet.width, 560))
    free = Image.new('RGB', (strip.width + MARGIN * 2, strip.height + MARGIN * 2), MAGENTA)
    free.paste(strip, (MARGIN, MARGIN))

    return free


if __name__ == '__main__':
    CUT.mkdir(exist_ok=True)
    block = toned('block')
    block.paste(MAGENTA, STRAW)
    made = {
        'way-block': block,
        'way-top': end_to_end(toned('top')),
        'way-earth': going_down(toned('earth')),
        'way-under': hanging(toned('under')),
    }
    for name, picture in made.items():
        picture.save(CUT / f'{name}.png')
        print(name, picture.size)
