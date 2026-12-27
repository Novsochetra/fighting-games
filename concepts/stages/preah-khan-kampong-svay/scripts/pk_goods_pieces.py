"""What flies off the goods of this road as they are struck (assets/sprites/fx/goodsPieces.png), one pixel to a world pixel:
for each ware (`WARES`, the order of src/data/goods-pieces.js) three pieces of its own make, each in eight turns, lit from the
right whichever way up it is, and last the crumbs it goes in. A pot's shard shows its raw inside half of the way round. The shards
of the red clay jars were painted by PixelLab (`pk_pixellab_shards.py`) and are only laid here.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_goods_pieces.py
"""
import numpy as np
from PIL import Image, ImageDraw

from pk_pixellab_shards import shards
from pk_strip import strip

CELL, TURNS, FINE = 14, 8, 6
CRUMBS = ((-3, 0), (0, 1), (2, 0), (3, 1), (-1, 0))
# dark line, shade, body, light, and the light at its edge
RAMPS = {
    'clay': ('2a1713', '5a3024', '8c4e33', 'a5653f', 'd2a06c'),
    'clayInside': ('2a1713', '3e241d', '5a3024', '743d2a', 'd59a64'),
    'glaze': ('1f1512', '35201a', '4e2c20', '6b3f2a', 'a28968'),
    'glazeInside': ('1f1512', '4a352a', '665041', '836b53', 'c9ab80'),
    'krama': ('2a1713', '93352a', 'c65a44', 'c9ab80', 'ead9b4'),
    'gourd': ('3c2a1a', '644626', '8a6636', 'ae8848', 'e6c67e'),
    'gourdInside': ('3c2a1a', '8a6636', 'b9a57c', 'd2bf96', 'f2e4be'),
    'wood': ('2c1a12', '603a22', '986538', 'b37f49', 'e6cc94'),
    'cane': ('2a2018', '5a4224', '946a34', 'b88c48', 'e4d094'),
    'cloth': ('1c1a1a', '5f5644', '857652', 'aa9468', 'dcc794'),
}


def arc(outer, inner, half, steps=7):
    """A band of a round side: `half` its half angle."""
    turns = np.linspace(-half, half, steps)
    over = [(outer * np.sin(turn), inner / 2 + outer / 2 - outer * np.cos(turn)) for turn in turns]
    under = [(inner * np.sin(turn), inner / 2 + outer / 2 - inner * np.cos(turn)) for turn in turns[::-1]]

    return over + under


RIM = ((-5, -2.6), (4.6, -2.9), (5, -1), (2.4, 0.4), (3, 2.6), (0.4, 3.2), (-1.8, 1.4), (-4, 2.2))
SHARD, SLIVER = ((-3.4, -1.8), (0.6, -3), (3.6, 0.6), (0.2, 3)), ((-2.2, -1), (2.4, -0.6), (0.2, 1.6))
PLANK, SPLINTER = ((-6, -1.6), (4.6, -1.6), (5.8, -0.4), (4.4, 0.4), (5.4, 1.6), (-5.2, 1.6), (-6, 0.6)), ((-4.8, -0.9), (2.6, -0.9), (5, 0.6), (-4, 0.9))
BLOCK, WEAVE = ((-2.6, -1.6), (2.2, -1.8), (2.6, 1.4), (-2, 1.8)), ((-4.4, -3), (3.6, -2.6), (4.4, 0.6), (2, 1), (2.4, 3), (-3.4, 2.6))
SCRAP, RAG = ((-4.6, -2.4), (-0.6, -1.6), (4.4, -3), (3.6, 1.4), (0.8, 2.8), (-3.6, 1.8)), ((-2.4, -1.6), (2.6, -0.8), (1, 1.8))
CURL, STRAW, CORD = arc(6, 4.4, 0.95), arc(9, 8, 0.5), arc(3.6, 2.5, 1.5)


def plain(u, v):
    return 2


def rimmed(u, v):
    return 4 if v < -1.7 else 2


def grained(u, v):
    return 1 if abs(v) < 0.45 and int(u * 0.5 + 9) % 3 else 2


def nailed(u, v):
    return 0 if abs(u + 4) < 0.6 and abs(v) < 0.6 else grained(u, v)


def woven(u, v):
    return 3 if (int(np.floor(u / 2)) + int(np.floor(v / 1.5))) % 2 else 1


def checked(u, v):
    return 3 if (int(np.floor(u / 1.6)) + int(np.floor(v / 1.6))) % 2 else 1


def folded(u, v):
    return 1 if abs(u * 0.7 + v - 0.6) < 0.5 else 2


# a ware: its ramp, the ramp of its inside, and its three pieces, each an outline and what is on it
WARES = {
    'glaze': ('glaze', 'glazeInside', ((RIM, rimmed), (SHARD, plain), (SLIVER, plain))),
    'krama': ('krama', 'clayInside', ((RIM, checked), (SHARD, checked), (SLIVER, plain))),
    'gourd': ('gourd', 'gourdInside', ((CURL, plain), (SHARD, plain), (SLIVER, plain))),
    'wood': ('wood', 'wood', ((PLANK, nailed), (SPLINTER, grained), (BLOCK, plain))),
    'staves': ('wood', 'wood', ((arc(20, 17.4, 0.3), grained), (CURL, plain), (SPLINTER, plain))),
    'wicker': ('cane', 'cane', ((WEAVE, woven), (CURL, plain), (STRAW, plain))),
    'mats': ('cane', 'cane', ((CURL, woven), (STRAW, plain), (STRAW, plain))),
    'cloth': ('cloth', 'cloth', ((SCRAP, folded), (RAG, plain), (CORD, plain))),
}


def covered(outline, turn):
    """Which pixels it covers, and where on the piece each of them is."""
    cosine, sine, middle = np.cos(turn), np.sin(turn), CELL * FINE / 2
    points = [((x * cosine - y * sine) * FINE + middle, (x * sine + y * cosine) * FINE + middle) for x, y in outline]
    fine = Image.new('L', (CELL * FINE, CELL * FINE))
    ImageDraw.Draw(fine).polygon(points, fill=1)
    share = np.asarray(fine).reshape(CELL, FINE, CELL, FINE).mean((1, 3))
    y, x = np.mgrid[:CELL, :CELL] + 0.5 - CELL / 2

    return share > 0.42, x * cosine + y * sine, y * cosine - x * sine


def beside(mask, across, down):
    """The pixels whose neighbour so far off is not of the piece."""
    wide = np.pad(mask, 1)

    return mask & ~wide[1 + down:CELL + 1 + down, 1 + across:CELL + 1 + across]


def inked(tones, ramp):
    out = np.zeros((*tones.shape, 4), np.uint8)
    for tone, code in enumerate(ramp):
        out[tones == tone] = [*bytes.fromhex(code), 255]

    return out


def turned(piece, turn, ramp):
    outline, painted = piece
    mask, across, down = covered(outline, turn * 2 * np.pi / TURNS)
    tones = np.full(mask.shape, -1)
    for y, x in np.argwhere(mask):
        tones[y, x] = painted(across[y, x], down[y, x])

    lit, shaded = beside(mask, 1, 0) | beside(mask, 0, -1), beside(mask, -1, 0) | beside(mask, 0, 1)
    tones[lit & ~shaded] = np.minimum(tones[lit & ~shaded] + 1, 4)
    tones[shaded & ~lit & (tones > 1)] -= 1
    # the line runs under it and on its shaded side, all round what is large enough to carry it
    wide = np.pad(mask, 1)
    sides = [wide[1:-1, 2:], wide[:-2, 1:-1]] + ([wide[1:-1, :-2], wide[2:, 1:-1]] if mask.sum() > 16 else [])
    tones[np.logical_or.reduce(sides) & ~mask] = 0

    return inked(tones, ramp)


def stood(cell):
    """It is laid by its lowest pixel, so none sinks in the floor or hangs over it."""
    lowest = np.flatnonzero(cell[..., 3].any(1))[-1]

    return np.roll(cell, CELL - 1 - lowest, 0)


def crumbs(which, ramp):
    tones = np.full((CELL, CELL), -1)
    for place, (across, up) in enumerate(CRUMBS[which:]):
        tones[CELL - 1 - up, CELL // 2 + across] = 1 + place % 3

    return inked(tones, ramp)


def main():
    cells = []
    for which, turns in enumerate(shards(CELL)):
        cells += [*map(stood, turns), crumbs(which, RAMPS['clay'])]

    for outer, inner, pieces in WARES.values():
        for which, piece in enumerate(pieces):
            cells += [stood(turned(piece, turn, RAMPS[outer if turn % 8 < 4 else inner])) for turn in range(TURNS)]
            cells.append(crumbs(which, RAMPS[outer]))

    strip('goodsPieces', [Image.fromarray(cell, 'RGBA') for cell in cells])


if __name__ == '__main__':
    main()
