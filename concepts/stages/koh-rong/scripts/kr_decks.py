"""The decks of Koh Rong drawn from a picture (`decks/<name>.png` with the row their surface is on,
handoff.md): the village's two hanging decks and its punt, the crane's pallet, the hill's rope
bridge and the moored cabin boat. Contact shadows for the dressing are added here too.
"""
import numpy as np
from PIL import Image

from kr_cut import array, keyed, picture, resized, sheet_pieces, trimmed
from kr_props import finished

SHADOW = (12, 30, 38)


def walk_row(image, share=0.6, skip=False):
    alpha = np.asarray(image.getchannel('A')) > 0
    start = image.height // 3 if skip else 0

    return next(y for y in range(start, image.height) if alpha[y].mean() >= share)


def to_width(piece, width):
    return trimmed(resized(piece, width / trimmed(piece).width))


def piece(name, index, join=4):
    return [found for _, found in sheet_pieces(name, join=join)][index]


def bridge(width=112):
    band = trimmed(resized(keyed('kr-tile-hill-bridge'), 0.11))
    unit = band.crop((0, 0, band.width - band.width % 16, band.height))
    out = Image.new('RGBA', (width, unit.height))
    for x in range(0, width, unit.width):
        out.alpha_composite(unit, (x, 0))

    return out


ROPE = ((92, 70, 48), (150, 118, 76))
CHAIN = ((44, 52, 58), (104, 116, 122))
# so a hung deck's ropes run up off the top of the screen from its rings
HUNG = 110


def hung_from_above(image, line=ROPE):
    # a rope (or chain) up from every ring on the picture's top rows to HUNG rows over it
    alpha = np.asarray(image.getchannel('A')) > 0
    tops = np.nonzero(alpha[:3].any(axis=0))[0]
    groups = np.split(tops, np.nonzero(np.diff(tops) > 2)[0] + 1) if len(tops) else []
    out = Image.new('RGBA', (image.width, image.height + HUNG))
    values = np.asarray(out).copy()
    for group in groups:
        x = int(group.mean())
        for y in range(HUNG + 2):
            dark, lit = line
            values[y, x, :3], values[y, x, 3] = (lit if (y // 3) % 2 else dark), 255
            if x + 1 < image.width:
                values[y, x + 1, :3], values[y, x + 1, 3] = dark, 255
    out = Image.fromarray(values, 'RGBA')
    out.alpha_composite(image, (0, HUNG))

    return out


def crates(height):
    # the pier's crate steps: plank crates stacked to the step's height, a crate a 16 square
    crate = piece('kr-tile-pier-dress-b', 1).resize((16, 16), Image.Resampling.LANCZOS)
    out = Image.new('RGBA', (16, height))
    for y in range(0, height, 16):
        out.alpha_composite(crate if (y // 16) % 2 == 0 else crate.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (0, y))

    return out


DUSK_SHADE = (54, 62, 92)


def granite(slab):
    # the two slabs were navy bowls among tan granite: they take the boulders' own granite and the
    # low sun's rim on the right, keeping blue only in the shade under them (round 7, row 13)
    from kr_cut import fold, matched
    from kr_props import boulders, sunlit

    warm = sunlit(matched(slab, boulders()['beach-rock-tall'], 0.85))
    values = array(warm)
    solid = values[..., 3] > 0
    bottoms = np.where(solid.any(axis=0), solid.shape[0] - 1 - np.argmax(solid[::-1], axis=0), 0)
    for x, bottom in enumerate(bottoms):
        for depth in range(5):
            y = bottom - depth
            if y >= 0 and solid[y, x]:
                values[y, x, :3] += (np.array(DUSK_SHADE) - values[y, x, :3]) * (0.55 - depth * 0.1)

    return fold(picture(np.clip(values, 0, 255)), 40)


def decks():
    made = {
        'krHangDeck32': hung_from_above(finished(to_width(piece('kr-tile-village-platforms', 0), 34), 'village')),
        'krHangDeck48': hung_from_above(finished(to_width(piece('kr-tile-village-platforms', 1), 50), 'village')),
        'krPunt': finished(to_width(piece('kr-tile-village-platforms', 3), 36), 'village'),
        'krTrestle': finished(to_width(piece('kr-tile-village-platforms', 2), 34), 'village'),
        'krPallet': hung_from_above(finished(to_width(piece('kr-tile-pier-pieces', 7), 34), 'pier'), CHAIN),
        'krCrate16': finished(crates(16), 'pier'),
        'krSlab48': granite(finished(to_width(piece('kr-tile-beach-ledges', 1), 48), 'beach')),
        'krSlab32': granite(finished(to_width(piece('kr-tile-beach-ledges', 0), 32), 'beach')),
        'krCrate32': finished(crates(32), 'pier'),
        'krRopeBridge': finished(bridge(), 'hill'),
        'krBoat': finished(to_width(piece('kr-tile-pier-boats', 0), 66), 'pier'),
        'krSpar': hung_from_above(finished(to_width(piece('kr-boat-deck-props', 7, 6), 50), 'cove')),
    }

    # the bridge's hand rope and the boat's mast and cabin stand over their walk lines: those are
    # read from the hull's gunwale and the planks, the first rows painted nearly across
    lowest = {'krRopeBridge': 0.8, 'krBoat': 0.9, 'krSpar': 0.7}

    return {name: (image, walk_row(image, lowest.get(name, 0.6), skip=name in lowest)) for name, image in made.items()}


def shadowed(image, rows=2, spread=2, alpha=120):
    # a soft dark oval under a piece's foot, a little wider than it, in `rows` new rows under it:
    # the piece is set `sink` that many rows down, so its foot is on the walk line and the oval on
    # the tile's top under it
    values = array(image)
    height, width = values.shape[:2]
    out = np.zeros((height + rows, width + 2 * spread, 4))
    xs = np.nonzero(values[height - 1, :, 3] > 0)[0]
    if len(xs):
        middle = (xs.min() + xs.max()) / 2 + spread
        half = (xs.max() - xs.min()) / 2 + spread + 1
        for y in range(height - 1, height + rows):
            depth = (y - height + 1) / rows
            for x in range(out.shape[1]):
                reach = 1 - ((x - middle) / half) ** 2
                if reach > 0:
                    out[y, x, :3], out[y, x, 3] = SHADOW, alpha * min(1, reach * 1.8) * (1 - 0.45 * depth)
    under = out[:height, spread:spread + width]
    solid = values[..., 3] > 0
    under[solid] = values[solid]

    return picture(out)
