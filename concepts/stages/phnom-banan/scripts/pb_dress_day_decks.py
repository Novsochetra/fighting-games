"""The picture decks of the river, the bridge and the stair, each on its own legs: a picture's walk
row is the surface a fighter stands on, and its legs stop where the ground under that span lies."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_dress_day_tools import (BARK, FROND, LATERITE, PALE_ROOT, bit, calm, canvas, cool, graded, lay, mirrored,
    ramped, rows, small, specks, stand, tiled)
from pb_fit import folded
from pb_dress_day_cliff import strut
from pb_dress_day_river import post
from pb_dress_day_bridge import rope

DECKS = BACKDROPS / 'decks'
SHADE = (0.72, 0.7, 0.78)


def save(name, picture):
    """Never trimmed: the walk row and the span's middle are measured on the whole picture."""
    DECKS.mkdir(parents=True, exist_ok=True)
    folded(specks(calm(picture), 3), 16).save(DECKS / f'{name}.png', optimize=True)


def floor(width):
    """The bamboo floor seen from the side: round pole ends over the beam that carries them."""
    band = bit('bridge-span-break', 0).crop((0, 12, 59, 27))

    return tiled(band, width, band.height)


def legs(out, spots, top, braces=True):
    """A pole under each (x, depth), crossed braces between neighbours, both set back in shade."""
    dim = [(x, depth) for x, depth in spots]
    if braces:
        for (left, deep), (right, other) in zip(dim, dim[1:]):
            low = min(deep, other) - 8
            strut(out, (left + 3, top + 4), (right + 1, top + low), 3)
            strut(out, (right + 3, top + 4), (left + 5, top + low), 3)
        out.paste(graded(out, SHADE, 0.95))
    for x, depth in dim:
        pole = graded(post(depth - top).crop((1, 0, 8, depth - top)), (0.84, 0.8, 0.8), 1.0)
        lay(out, pole, x, top)
        for row in range(top, min(depth, top + 13)):
            for column in range(x, x + 7):
                if row < 18 and out.getpixel((column, row))[3]:
                    out.putpixel((column, row), (52, 36, 30, 255))


def stage(width, spots, walk=0):
    deep = max(depth for _, depth in spots)
    out = canvas(width, walk + deep)
    under = canvas(width, deep)
    legs(under, spots, 6)
    lay(out, under, 0, walk)
    lay(out, floor(width), 0, walk)

    return out


def river():
    # over the culvert: the end posts stand on its lips, the rest down in its bed
    loading = stage(144, [(2, 40), (34, 56), (80, 56), (112, 56), (134, 40)])
    basket = small(bit('tile-bank-dress', 3), factor=0.6)
    lay(loading, rope(14, 3), 50, 16)
    for y in range(17, 34):
        loading.putpixel((57, y), (126, 82, 40, 255))
    lay(loading, basket, 57 - basket.width // 2, 33)
    save('pbStage144', loading)
    perch = stage(48, [(3, 48), (38, 48)], walk=0)
    save('pbPerch48', perch)
    save('pbPalm160', palm())


def palm():
    """The fallen palm laid level: its root mass, its trunk, its crown, on two crossed props."""
    painted = bit('trunk-bridge', 0).copy()
    # its own two props go, as ours are cut to the creek's depth
    for box in ((26, 26, 60, 56), (138, 28, 166, 56)):
        painted.paste(Image.new('RGBA', (box[2] - box[0], box[3] - box[1])), box[:2])
    log = painted
    log = small(log, factor=0.86)
    out = canvas(184, 56)
    props = canvas(184, 56)
    for x in (40, 108):
        strut(props, (x, 14), (x + 16, 55), 5)
        strut(props, (x + 16, 14), (x, 55), 5)
    lay(out, graded(props, (0.66, 0.68, 0.6), 0.8), 0, 0)
    lay(out, woody(levelled(log, 8)), (184 - log.width) // 2, 0)

    return out


def woody(log):
    """Grey brown bark along the trunk, dry olive in the root mass and the crown."""
    out = ramped(log, FROND)
    start, end = round(log.width * 0.16), round(log.width * 0.7)
    out.paste(ramped(log.crop((start, 0, end, log.height)), BARK), (start, 0))

    return out


def levelled(picture, walk, span=(0.17, 0.72)):
    """The trunk's columns each moved so that their top lies on the walk row."""
    pixels = np.asarray(picture)
    out = pixels.copy()
    for x in range(round(span[0] * picture.width), round(span[1] * picture.width)):
        solid = np.nonzero(pixels[:, x, 3])[0]
        if len(solid):
            shift = walk - solid[0]
            out[:, x] = 0
            top, end = max(0, shift), min(picture.height, picture.height + shift)
            out[top:end, x] = pixels[top - shift:end - shift, x]

    return Image.fromarray(out)


def thatch(width):
    """The thatch of the fishers' house, its ridge laid level on the walk row, its ends ragged."""
    house = Image.open(BACKDROPS / 'dress' / 'fisher-house.png').convert('RGBA')
    band = levelled(house.crop((48, 0, 48 + width, 31)), 0, span=(0.0, 1.0))
    pixels = np.asarray(band).copy()
    for y in range(band.height):
        pixels[y, :(y * 5) % 7] = 0
        pixels[y, width - (y * 3) % 7:] = 0

    return Image.fromarray(pixels)


def bridge():
    save('pbStage160', stage(160, [(2, 48), (40, 48), (78, 48), (116, 48), (151, 48)]))
    roof = canvas(92, 48)
    under = canvas(92, 48)
    legs(under, [(12, 48), (73, 48)], 10, braces=False)
    lay(roof, under, 0, 0)
    lay(roof, thatch(92), 0, 0)
    save('pbRoof80', roof)
    raft = canvas(68, 14)
    lay(raft, floor(68).crop((0, 0, 68, 12)), 0, 0)
    for x in range(1, 67):
        raft.putpixel((x, 12), (20, 40, 46, 255))
        if (x // 5) % 2:
            raft.putpixel((x, 13), (196, 214, 178, 255))
    save('pbRaft64', raft)
    save('pbRope96', hung_planks())


def hung_planks():
    """Planks slung on ropes between two posts, a hand rope over them (walk row 16)."""
    out = canvas(104, 30)
    for x in (0, 97):
        lay(out, post(28).crop((1, 0, 8, 28)), x, 0)
    lay(out, rope(94, 8), 5, 3)
    for x in range(14, 92, 16):
        sag = round(8 * 4 * (x - 5) * (98 - x) / (93 ** 2))
        for y in range(4 + sag, 16):
            out.putpixel((x, y), (150, 104, 56, 255))
    plank = floor(96).crop((0, 1, 96, 8))
    lay(out, plank, 4, 16)
    lay(out, rope(96, 4), 4, 23)

    return out


def stair():
    save('pbRoots128', roots())
    save('pbGalleryRoof80', gallery_roof(88, ((4, 48), (51, 48)), 3))
    save('pbPavilion128', gallery_roof(136, ((9, 72), (99, 56)), 9))


def roots():
    """Living roots strung over the torn stair (walk row 6), anchored down into both banks."""
    painted = bit('root-bridge', 0)
    bridge = small(painted, width=148)
    bridge = levelled(bridge, 6, span=(0.0, 1.0))
    out = canvas(148, 42)
    lay(out, bridge, 0, 0)
    painted = ramped(painted, PALE_ROOT)
    out = ramped(out, PALE_ROOT)
    for left, depth, flip in ((2, 30, False), (136, 38, True)):
        trunk = small(rows(painted.crop((0, 8, 16, 67)), (0, 59)), height=depth)
        stand(out, mirrored(trunk) if flip else trunk, left, depth + 6)

    return out


def gallery_roof(width, pillars, seed):
    """The painted gate's carved lintel on its own pilasters, broken at both ends."""
    gate = Image.open(BACKDROPS / 'dress' / 'gallery-arch.png').convert('RGBA')
    deep = max(depth for _, depth in pillars)
    out = canvas(width, deep)
    for x, depth in pillars:
        lay(out, pilaster(gate, depth - 20), x, 20)
    band = gate.crop((106, 36, 152, 58))
    lintel = canvas(width, band.height)
    for at in range(0, width, band.width):
        lay(lintel, mirrored(band) if (at // band.width) % 2 else band, at, 0)
    pixels = np.asarray(lintel).copy()
    for y in range(band.height):
        pixels[y, :(y * 7 + seed) % 5 + y // 6] = 0
        pixels[y, width - ((y * 5 + seed) % 6) - y // 6:] = 0
    lay(out, Image.fromarray(pixels), 0, 0)

    return out


def pilaster(gate, tall):
    """The capital, then as much shaft as the drop asks for, then the base."""
    capital, shaft, base = (gate.crop((69, top, 102, end)) for top, end in
                            ((60, 81), (81, 98), (101, 110)))
    # the gate's moss down one side of the shaft does not repeat well
    shaft = ramped(shaft, LATERITE, cool)
    out = canvas(capital.width, tall)
    lay(out, tiled(shaft, shaft.width, max(tall - 24, 1)), 0, 18)
    lay(out, capital, 0, 0)
    lay(out, base, 0, tall - base.height)

    return out


def build():
    river()
    bridge()
    stair()
