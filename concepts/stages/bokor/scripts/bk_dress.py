"""The pieces Bokor's zones are set with (assets/backdrops/bokor/dress/) and the decks fighters
stand on that are not stone (decks/). Sizes are world pixels from prompts.md: ('h', n) scales a
piece to n rows tall, ('w', n) to n columns wide. Each is keyed, cleared of pink, its greens damped
to the hill's teal and olive, leaned a little toward the cool air, and folded to 32 colours.
"""
from pathlib import Path

import numpy as np
from PIL import Image

import bk_air_pieces
import bk_body
import bk_life
import bk_squeeze
from bk_moon import dark_glass, moon_rimmed
from bk_cut import even, fold, leaned, no_pink, resized, sheet_pieces, trimmed
from bk_kits import damp_greens
from bk_pieces import COLUMNS, JOINS, TABLE
from bk_backdrops import column_cut
from pv_cut import despeckled

AIR = (176, 196, 196)
# the decks drawn from a picture (build spec 1.1, 3.1, 4.1, 6.1): sheet, piece, width in world px
DECKS = {
    'bkStoneBridge': ('bk-bridge-stone', 0, 80),
    'bkDeckPagoda': ('bk-platforms', 2, 64),
    'bkDeckSlab': ('bk-platforms', 1, 32),
    'bkBalcony32': ('bk-tile-terrace-ledges', 1, 32),
    'bkBalcony48': ('bk-tile-terrace-ledges', 2, 48),
    'bkBalcony64': ('bk-tile-terrace-ledges', 2, 64),
    'bkCatwalk48': ('bk-tile-cellar-ledges', 1, 48),
    'bkCatwalk80': ('bk-tile-cellar-ledges', 2, 80),
}


def found(sheet):
    if sheet in COLUMNS:
        return column_cut(sheet, COLUMNS[sheet])

    return [piece for _, piece in sheet_pieces(sheet, join=JOINS.get(sheet, 9))]


def sized(piece, size):
    # ('h', n) n rows tall, ('w', n) n columns wide, ('wh', w, h) w wide and cut to its top h rows,
    # ('fit', w, h) w by h
    if size[0] == 'fit':
        return trimmed(resized(trimmed(piece), size=size[1:]))

    side, length = size[:2]
    scale = length / (piece.height if side == 'h' else piece.width)
    out = trimmed(resized(piece, scale))

    return out.crop((0, 0, out.width, size[2])) if side == 'wh' else out


def finished(piece, colours=32):
    piece = despeckled(no_pink(damp_greens(piece)), 4)

    return even(fold(leaned(piece, AIR, 0.06), colours))


MOON_RIMMED = ('chimney', 'roof-tank')


def pieces():
    cache, out = {}, {}
    for name, (sheet, index, size) in TABLE.items():
        if sheet not in cache:
            cache[sheet] = found(sheet)

        out[name] = finished(sized(cache[sheet][index], size), 48 if size[1] > 80 else 32)

    for name in MOON_RIMMED:
        out[name] = moon_rimmed(out[name])

    # the roof's lamp posts stay dark until the Lamplighter's lamps catch
    out['lamp-post-dark'] = dark_glass(out['lamp-post'])
    # a café table knocked on its side in front of the kitchens' barricade
    out['table-overturned'] = out['terrace-5'].transpose(Image.Transpose.ROTATE_90)
    # its second pose, turned to run off
    out['rat-turned'] = out['rat'].transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    return {**out, **bk_body.pieces(), **bk_life.pieces(), **bk_air_pieces.pieces(), **drawn()}


# the designer's finished pieces in art/, used as they are
DRAWN = ['terr-brick-a', 'terr-brick-b', 'terr-brick-c', 'terr-blind-arch', 'terr-vent-slit', 'heath-skirt-cliff']


PLASTER = np.array((174, 187, 170))


def arcade_pier(brick, width=14, height=112):
    rng = np.random.default_rng(7)
    values = np.zeros((height, width, 4))
    values[..., :3] = PLASTER * (0.96 + 0.05 * rng.random((height, width, 1)))
    values[:, -4:, :3] *= 0.78
    values[:, 0, :3] = np.minimum(PLASTER * 1.08, 255)
    values[:5, :, :3] = PLASTER * 0.9
    values[1, :, :3] = np.minimum(PLASTER * 1.1, 255)
    values[..., 3] = 255
    out = Image.fromarray(values.astype(np.uint8), 'RGBA')
    out.alpha_composite(brick.crop((0, 0, min(brick.width, width - 2), brick.height)), (1, height - brick.height - 4))

    return out


def drawn():
    art = Path(__file__).resolve().parents[1] / 'art'

    out = {name: Image.open(art / f'{name}.png').convert('RGBA') for name in DRAWN}
    # each course of the rock past the skirt's right edge comes from another place along the kit's
    # row, so nothing in it mirrors (a mirrored strip of the skirt made a face)
    out['heath-skirt-side'] = deep_courses(Image.open(art / 'kit-heath-rows.png'), out['heath-skirt-cliff'])
    out['arcade-pier'] = arcade_pier(out['terr-brick-b'])
    out['squeeze-underside'] = bk_squeeze.underside()

    return out


def deep_courses(rows, skirt, width=40, darker=0.7):
    # the skirt's own cover in its last columns, so its foot dissolves as the skirt's does beside it
    height = skirt.height
    deep = np.asarray(rows.convert('RGB').crop((0, 16, rows.width, 32))).astype(float) * darker
    rng = np.random.default_rng(23)
    values = np.zeros((height, width, 4))
    for top in range(0, height, 16):
        left = int(rng.integers(0, deep.shape[1] - width))
        course = deep[:, left:left + width]
        values[top:top + 16, :, :3] = course[: height - top]

    quoin(values, deep.mean(axis=(0, 1)))
    values[..., 3] = np.asarray(skirt.getchannel('A'))[:, skirt.width - width:]

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def quoin(values, stone, joint=0.55, lit=1.45):
    # a retaining wall's corner, built over the seam where the wall meets the cliff
    top, long_block = 0, True
    while top < values.shape[0]:
        height, width = (12, 12) if long_block else (8, 9)
        block = values[top:top + height, :width, :3]
        block[...] = stone * 1.12
        block[:, 0] = np.minimum(stone * lit, 255)
        block[-1:, :] = stone * joint
        block[:, -1] = stone * joint
        top, long_block = top + height, not long_block


def walk_row(image, share=0.6):
    alpha = np.asarray(image.getchannel('A')) > 0

    return next(y for y in range(image.height) if alpha[y].mean() >= share)


def floor_row(image, share=0.75):
    alpha = np.asarray(image.getchannel('A')) > 0
    wide = [alpha[y].mean() >= share for y in range(image.height)]
    y = max(y for y in range(image.height) if wide[y])
    while y > 0 and wide[y - 1]:
        y -= 1

    return y


TIMBER = [(46, 38, 34), (74, 58, 48), (107, 84, 66), (141, 116, 88)]
ROPE = (150, 132, 98)


def planks(width=40, thick=5, crack=26):
    values = np.zeros((thick + 1, width, 4))
    for i, (left, right) in enumerate(((0, width // 2), (width // 2, width))):
        values[:thick, left:right, :3] = TIMBER[2 - i % 2]
        values[0, left:right, :3] = TIMBER[3]
        values[thick - 1, left:right, :3] = TIMBER[0]
        values[:thick, right - 1, :3] = TIMBER[0]
        values[:thick, left:right, 3] = 255

    values[1:thick - 1, crack:crack + 1, :3] = TIMBER[0]
    values[2, crack - 2:crack + 3, :3] = TIMBER[0]
    for x in (2, width - 4):
        values[:thick + 1, x:x + 2, :3] = ROPE
        values[:thick + 1, x:x + 2, 3] = 255

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def broken_bridge():
    half = finished(sized(found('bk-bridge-stone')[1], ('w', 40)))
    walk = walk_row(half)
    out = Image.new('RGBA', (80, max(half.height, walk + 46)))
    out.alpha_composite(half, (0, 0))
    out.alpha_composite(trestle(40), (62, walk + 5))
    out.alpha_composite(planks(width=42), (38, walk))

    return out


def trestle(height):
    values = np.zeros((height, 16, 4))
    for x in (1, 12):
        values[:, x:x + 3, :3] = TIMBER[1]
        values[:, x, :3] = TIMBER[3]
        values[:, x + 2, :3] = TIMBER[0]
        values[:, x:x + 3, 3] = 255

    for y in range(4, height - 4):
        x = 3 + (y - 4) * 9 // (height - 8)
        values[y, x:x + 2, :3], values[y, x:x + 2, 3] = TIMBER[1], 255

    values[2:4, 0:16, :3], values[2:4, 0:16, 3] = ROPE, 255

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


IRON_BRACKET = ((43, 65, 70), (95, 127, 127), (28, 44, 48))


def bracketed(deck, depth=14):
    # so a balcony hangs from something and is not a slab in the air
    out = Image.new('RGBA', (deck.width, deck.height + depth))
    values = np.zeros((depth, deck.width, 4))
    for x0 in (3, deck.width - 9):
        for y in range(depth):
            reach = max(1, 6 - y * 6 // depth)
            values[y, x0:x0 + reach, :3], values[y, x0:x0 + reach, 3] = IRON_BRACKET[0], 255
            values[y, x0, :3] = IRON_BRACKET[1]

        values[:, x0 + 2:x0 + 4, :3], values[:, x0 + 2:x0 + 4, 3] = IRON_BRACKET[2], 255

    out.alpha_composite(Image.fromarray(values.astype(np.uint8), 'RGBA'), (0, deck.height - 1))
    out.alpha_composite(deck, (0, 0))

    return out


def posted(deck, height):
    # the small balcony has nothing behind it to bracket onto, so it stands on posts `height` rows
    # down to the terrace's floor
    values = np.zeros((height - deck.height + 1, deck.width, 4))
    for x0 in (3, deck.width - 6):
        values[:, x0:x0 + 3, :3], values[:, x0:x0 + 3, 3] = IRON_BRACKET[0], 255
        values[:, x0, :3], values[:, x0 + 2, :3] = IRON_BRACKET[1], IRON_BRACKET[2]
        values[-2:, x0 - 1:x0 + 4, :3], values[-2:, x0 - 1:x0 + 4, 3] = IRON_BRACKET[2], 255

    out = Image.new('RGBA', (deck.width, height))
    out.alpha_composite(Image.fromarray(values.astype(np.uint8), 'RGBA'), (0, deck.height - 1))
    out.alpha_composite(deck, (0, 0))

    return out


def grating(width, thick=5):
    values = np.zeros((thick, width, 4))
    values[..., :3], values[..., 3] = IRON_BRACKET[0], 255
    values[0, :, :3], values[-1, :, :3] = IRON_BRACKET[1], IRON_BRACKET[2]
    for x in range(5, width - 5, 4):
        values[1:thick - 1, x, :3] = (16, 26, 30)

    for x in (0, width - 3):
        values[:, x:x + 3, :3] = IRON_BRACKET[1]
        values[:, x + 2, :3] = IRON_BRACKET[2]

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def on_legs(plank, height):
    out = Image.new('RGBA', (plank.width, height))
    values = np.zeros((height, plank.width, 4))
    for x0 in (3, plank.width - 7):
        values[:, x0:x0 + 4, :3], values[:, x0:x0 + 4, 3] = IRON_BRACKET[0], 255
        values[:, x0, :3], values[:, x0 + 3, :3] = IRON_BRACKET[1], IRON_BRACKET[2]

    for y in range(plank.height, height - 6):
        x = 7 + (y - plank.height) * (plank.width - 14) // max(1, height - 6 - plank.height)
        values[y, x:x + 2, :3], values[y, x:x + 2, 3] = IRON_BRACKET[0], 255

    out.alpha_composite(Image.fromarray(values.astype(np.uint8), 'RGBA'))
    out.alpha_composite(plank, (0, 0))

    return out


def decks():
    out = {}
    for name, (sheet, index, width) in DECKS.items():
        deck = finished(sized(found(sheet)[index], ('w', width)))
        walk = floor_row(deck)
        if name.startswith('bkCatwalk'):
            # the iron plate alone: its painted posts read as bollards, so its chains are drawn
            # on up to the vault as pieces of their own
            deck, walk = deck.crop((0, walk, deck.width, deck.height)), 0

        if name == 'bkBalcony32':
            deck = posted(deck, walk + 56)
        elif name.startswith('bkBalcony'):
            deck = bracketed(deck)

        out[name] = (deck, walk)

    bridge = broken_bridge()
    out['bkBrokenBridge'] = (bridge, walk_row(bridge, 0.4))
    out['bkGrating'] = (grating(48), 0)
    plank = finished(sized(found('bk-platforms')[2], ('w', 48)))
    out['bkTankDeck'] = (on_legs(plank, floor_row(plank) + 48), floor_row(plank))

    return out
