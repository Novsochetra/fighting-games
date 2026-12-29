"""Writes the Gravity Warden's sheet, assets/sprites/enemies/warden.png, and his effects, assets/sprites/fx/warden*.png,
from ChatGPT's paintings (chatgpt/boss/warden-*.png): every pose on the game's pixels (pb_warden_poses.py), in one small set
of colours, no pixel alone, stood in its cell by the point of his drive. Nothing is drawn. Then:
`python3 tools/pack_enemy_sheets.py warden` for the packed sheet and its atlas."""
import numpy as np
from PIL import Image

from pb_art import CACHE, GAME, MISSION, painting, pieces, trimmed
from pb_true_pixels import lone_share, nearest, oklab, settled, swatch, weighed_of, chosen_from
from pb_warden_poses import pose

CELL, FEET = (304, 248), (160, 240)
INKS = 28
# how far his lowest part floats over the floor: his hammers hang low, the point of his drive hangs higher; on the floor, none
HAMMERS, DRIVE, DOWN = 4, 15, 0

# (painting, which of its two): what is lowest in it
POSES = {
    'idle': [((1, 0), HAMMERS), ((1, 1), HAMMERS)],
    'hammer': [((9, 0), HAMMERS), ((2, 0), HAMMERS), ((9, 1), HAMMERS), ((2, 1), DOWN)],
    'twin': [((10, 0), DRIVE), ((3, 0), DRIVE), ((10, 1), DRIVE), ((3, 1), DOWN)],
    'sweep': [((4, 0), HAMMERS), ((11, 0), HAMMERS), ((4, 1), HAMMERS)],
    'throw': [((11, 1), HAMMERS), ((5, 0), HAMMERS), ((5, 1), HAMMERS)],
    'pull': [((12, 0), DRIVE), ((6, 0), DRIVE)],
    'rest': [((6, 1), DOWN), ((12, 1), HAMMERS)],
    'hurt': [((7, 0), DRIVE)],
    'ko': [((7, 0), DRIVE), ((6, 1), DOWN), ((7, 1), DOWN)],
}
# with his drive dark, or lying on his chest, there is no lit point to find: the column it is in
UNLIT = {(6, 1): 100, (12, 0): 108, (7, 1): 118}


def drive_of(picture):
    """the column of the point of his drive: the lowest of the lit cone under his waist"""
    values = np.asarray(picture).astype(int)
    solid = values[..., 3] > 0
    lit = solid & (values[..., 0] > 200) & (values[..., 2] < 90)
    tall, wide = solid.shape
    best = None
    for x in range(wide // 5, wide * 5 // 6):
        column = np.nonzero(lit[tall * 2 // 3:, x])[0]
        # the cone is the one light with rows of dark between its rows of light
        steps = np.diff(column)
        rungs = (steps > 1).sum()
        if best is None or (rungs, len(column)) > best[0]:
            best = ((rungs, len(column)), x)

    return best[1]


def in_inks(picture, chosen):
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    index = np.full(solid.shape, -1)
    inks = oklab(chosen)
    index[solid] = nearest(oklab(values[solid][:, :3]), inks)
    values[solid, :3] = chosen[settled(index, inks)][solid]
    values[solid, 3] = 255
    values[~solid] = 0

    return Image.fromarray(values.astype(np.uint8))


def stood(picture, spot, hover):
    middle = UNLIT.get(spot) or drive_of(picture)
    cell = Image.new('RGBA', CELL)
    left, top = FEET[0] - middle, FEET[1] - hover - picture.height
    assert min(left, top, CELL[0] - left - picture.width) >= 0, (spot, picture.size, left, top)
    cell.alpha_composite(picture, (left, top))

    return cell


def write_sheet():
    spots = sorted({spot for row in POSES.values() for spot, _ in row})
    drawn = {spot: pose(*spot)[0] for spot in spots}
    chosen = chosen_from(*weighed_of([np.asarray(picture) for picture in drawn.values()]), INKS).astype(np.uint8)
    swatch(chosen, 'warden')
    drawn = {spot: in_inks(picture, chosen) for spot, picture in drawn.items()}

    sheet = Image.new('RGBA', (CELL[0] * max(map(len, POSES.values())), CELL[1] * len(POSES)))
    for y, row in enumerate(POSES.values()):
        for x, (spot, hover) in enumerate(row):
            sheet.alpha_composite(stood(drawn[spot], spot, hover), (x * CELL[0], y * CELL[1]))
    sheet.save(GAME / 'sprites/enemies/warden.png', optimize=True)
    alone = np.mean([lone_share(np.asarray(picture).astype(int)) for picture in drawn.values()])
    print(sheet.size, len(chosen), f'colours, alone {alone:.1%}')

    return chosen


def strip(name, pictures, chosen, foot=False):
    """pictures side by side in cells of one size: about their middle, or stood on the cell's last row"""
    wide, tall = max(picture.width for picture in pictures), max(picture.height for picture in pictures)
    out = Image.new('RGBA', (wide * len(pictures), tall))
    for at, picture in enumerate(pictures):
        top = tall - picture.height if foot else (tall - picture.height) // 2
        out.alpha_composite(in_inks(picture, chosen), (at * wide + (wide - picture.width) // 2, top))
    out.save(GAME / f'sprites/fx/{name}.png', optimize=True)
    print(name, (wide, tall), len(pictures))


def write_effects(chosen):
    whole = painting(str(MISSION / 'chatgpt/boss/warden-fx.png'), 384, 48)
    suns, waves, rubble = (whole.crop((0, top, 384, foot)) for top, foot in ((0, 110), (115, 170), (180, 250)))
    parts = pieces(rubble, gap=1)
    strip('wardenSun', pieces(suns), chosen)
    # each step of the wave has loose stones in the air over it
    strip('wardenWave', [trimmed(waves.crop((x, 0, x + 96, 55))) for x in range(0, 384, 96)], chosen, foot=True)
    strip('wardenRing', parts[:6], chosen)
    strip('wardenStone', parts[6:], chosen)


if __name__ == '__main__':
    CACHE.mkdir(parents=True, exist_ok=True)
    write_effects(write_sheet())
