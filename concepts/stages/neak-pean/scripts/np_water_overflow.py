"""The well running over as the raft comes to its rim, out of rework/w-overflow and w-overflow-2: it heaps up at both ends, goes
over in tongues, then in a closed sheet down the drum into the lake, thins again and is gone. One picture for
every five ticks (neak-pean-well-head.js); from the sixth on the sheet hides the drum."""
import numpy as np
from PIL import Image

from np_art import save
from np_water_bodies import landing
from np_water_falls import ISLAND, inked, overflowing, poured, stream
from np_water_join import placed, turned
from np_water_overflow_under import FACE, LAKE, PLUMES, RIM, SIZE, plume, spread
from np_water_pieces import crowns, films

LOOKS = 13
# the four painted looks, tongues to a sheet, and the row of each its foam bends over the rim on
PAINTED = ((8, 3, 86, 60), (102, 3, 180, 60), (8, 67, 86, 124), (102, 67, 180, 124))
BENDS = 13
# where the two halves of the rim begin; the right one is turned round, so the water stands highest at both ends
HALVES = (3, 64)
# for each look, the painted one of its left and right half, how many rows its heap has sunk again, and how many
# rows of the fall are there
FALLS = {
    1: ((0, 1), 5, 0), 2: ((0, 1), 1, 17), 3: ((1, 1), 0, 40), 4: ((2, 1), 0, 40), 5: ((2, 3), 0, 40),
    6: ((3, 2), 1, 40), 7: ((2, 3), 3, 40), 8: ((3, 1), 5, 40), 9: ((1, 0), 8, 40), 10: ((0, 1), 13, 15),
}
# where a fall begins and ends, column by column: no level line over the rim, none across its tongues
TORN = np.array((0, 1, 1, 2, 1, 0, 0, 1, 2, 2, 1, 1, 0))
CLOSED = (5, 6, 7)
# what goes over in the middle, out of rework/w-overflow-2: the painted moment of each look, the rows its foam bends
# over the rim on, and the column its middle hangs from. It lies over the two halves, whose gaps it closes
MIDDLE = {3: (7, 8, 88, 56), 4: (102, 8, 183, 58), 5: (5, 69, 91, 121), 6: (102, 8, 183, 58), 7: (5, 69, 91, 121),
          8: (100, 69, 186, 118)}
HANGS, OVER_RIM = 72, 9
# the drum is round: how many rows lower its fall strikes in the middle than at both ends
BOW, HIGHER = 9, 3
# how far down its two ends reach, column by column from the outermost: loose tongues, each on its own, not a side
FRAYS = (3, 7, 9, 5, 2, 10, 15, 17, 12, 6, 4, 13, 21, 24, 23, 16, 9, 22, 29, 31, 25)
# where it strikes the lake, at no even step, and its foam a tone under the crests, or it is a row of white stars
FEET = (24, 36, 54, 91, 104, 119)
FOAM = ((184, 210, 192), (156, 194, 180), *ISLAND[2:])


def half(look, side):
    """One half of the rim: what stands over it, sunk so many rows, and what hangs from it."""
    painted, sunk, rows = FALLS[look]
    piece = overflowing().crop(PAINTED[painted[side]])
    piece = turned(piece) if side else piece
    down, torn = np.arange(piece.height)[:, None] - BENDS, np.resize(TORN, piece.width)
    pixels = np.asarray(piece).copy()
    pixels[(down < torn) | (down >= rows - torn * 4)] = 0
    out = Image.new('RGBA', piece.size)
    out.alpha_composite(piece.crop((0, 0, piece.width, BENDS + 2 - sunk)), (0, sunk))
    out.alpha_composite(Image.fromarray(pixels))

    return out


def strikes(columns):
    """The row the fall strikes the lake on, column by column: a shallow bow, as the drum it runs down is round."""
    aside = np.clip(np.abs(np.asarray(columns) - HANGS) / ((FACE[1] - FACE[0]) / 2), 0, 1)

    return LAKE + 2 - HIGHER + np.round((BOW + HIGHER) * (1 - aside ** 2)).astype(int)


def level(piece):
    """The painted rim hangs through in its middle, the stone one does not: each column up on to it."""
    pixels = np.asarray(piece)
    out = np.zeros_like(pixels)
    solid = pixels[..., 3] > 0
    first = np.where(solid.any(0), solid.argmax(0), 0)
    along = np.arange(piece.width)
    sag = np.round(np.polyval(np.polyfit(along, first, 2), along)).astype(int)
    for column, up in enumerate(sag - sag.min()):
        out[:piece.height - up, column] = pixels[up:, column]

    return Image.fromarray(out)


def middle(look):
    painted = level(poured().crop(MIDDLE[look]))
    painted = turned(painted) if look == 7 else painted

    return placed(painted, SIZE, (HANGS - painted.width // 2, RIM - OVER_RIM))


def frayed(pixels, look):
    """Its two ends in tongues that break off, the one a look before the other; a few drops go on under them."""
    rows = np.arange(SIZE[1])
    for start, step in ((FACE[0] - 3, 1), (FACE[1] + 3, -1)):
        for i in range(len(FRAYS)):
            column = start + step * i
            ends = RIM + FRAYS[i] + (look + i // 5) % 3 * 2
            drop = (rows > ends + 3) & ((rows + look * 5 + i * 7) % 19 < 2) & (i % 3 != 1)
            pixels[(rows > ends) & ~drop, column] = 0

    pixels[RIM + 4:, :FACE[0] - 3] = 0
    pixels[RIM + 4:, FACE[1] + 4:] = 0

    return pixels


def closed(out):
    """The narrow gaps left between two painted ribbons, in the ink beside them; the wide ones stay open."""
    pixels = np.asarray(out).copy()
    for _ in range(GAP):
        clear = pixels[..., 3] == 0
        left, right = np.roll(pixels, 1, 1), np.roll(pixels, -1, 1)
        rows = np.arange(SIZE[1])[:, None]
        between = clear & (left[..., 3] > 0) & (np.roll(clear, -GAP, 1) == 0) & (rows > RIM + 3)
        pixels[between] = left[between]
        clear = pixels[..., 3] == 0
        between = clear & (right[..., 3] > 0) & (np.roll(clear, GAP, 1) == 0) & (rows > RIM + 3)
        pixels[between] = right[between]

    return Image.fromarray(pixels)


# how wide a gap between two ribbons is closed, how light a thread is that runs down over them, and those
# threads: few, or the painted ribbons are lost in a comb
GAP, DULL = 5, (170, 210, 196)
THREADS = [('thin-a', 10, 0), ('single-a', 27, 30), ('thin-b', 49, 21), ('single-b', 70, 50), ('thin-a', 86, 40, True),
           ('single-a', 108, 9), ('thin-b', 117, 33, True)]


def running(out, look):
    """The lightest threads of the falls' own body over the sheet, a little further down in every look."""
    size = (FACE[1] - FACE[0] + 4, LAKE - RIM - 2)
    threads = np.asarray(stream(size, THREADS, look * 14)).copy()
    threads[threads[..., 1] < 205] = 0
    threads[..., :3] = np.minimum(threads[..., :3], DULL)
    out.alpha_composite(Image.fromarray(threads), (FACE[0] - 2, RIM + 4))


def ends(out, look):
    """Drops thrown up where the raft's two ends first press the water over."""
    for left, beat in ((20, look), (124, look + 1)):
        crown = crowns()[min(beat, 3)]
        out.alpha_composite(placed(crown, SIZE, (left - crown.width // 2, RIM + 2 - crown.height)))


def beside(out, look):
    """What runs along the paving to the right of the drum."""
    film = films()[look % 2]
    out.alpha_composite(placed(film, SIZE, (134 + look, RIM + 2 - film.height)))


def falling(look):
    out = Image.new('RGBA', SIZE)
    for side, left in enumerate(HALVES):
        out.alpha_composite(placed(half(look, side), SIZE, (left, RIM - BENDS)))

    if look in MIDDLE:
        out.alpha_composite(middle(look))

    if look in CLOSED:
        out = closed(out)
        running(out, look)

    # what hangs lower than the lake is in it
    pixels = np.asarray(out).copy()
    pixels[np.arange(SIZE[1])[:, None] >= strikes(np.arange(SIZE[0]))[None]] = 0

    return Image.fromarray(frayed(pixels, look))


def struck(look):
    """The foam at the fall's foot, in two rows while it is closed."""
    out = Image.new('RGBA', SIZE)
    for nearer, feet in enumerate((FEET[::2], FEET[1::2])[: 1 + (4 < look < 9)]):
        for i, left in enumerate(feet):
            row = int(strikes(left)) + nearer * 2
            out.alpha_composite(landing(look * 2 + nearer * 2 + i * 2, SIZE, row, (left,)))

    return out


def overflow(look):
    out = falling(look) if look in FALLS else Image.new('RGBA', SIZE)
    if look < 3:
        ends(out, look)

    if 3 <= look <= 9:
        beside(out, look)

    under = Image.new('RGBA', SIZE)
    if look in PLUMES:
        plume(under, look)

    if look >= 4:
        spread(under, look, float(np.clip(1.5 - look / 11, 0.35, 1)))

    under.alpha_composite(inked(out, ISLAND))
    if 3 <= look <= 9:
        under.alpha_composite(inked(struck(look), FOAM))

    return under


def build():
    for look in range(LOOKS):
        save(overflow(look), f'ride/np-overflow-{look}.png')
