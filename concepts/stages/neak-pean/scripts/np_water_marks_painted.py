"""What the water does where someone falls in, stands, wades or where it runs, out of the painted pieces.
Every picture keeps its size and the row that lies on the waterline (np_water_marks.py lists them)."""
from functools import lru_cache

from PIL import Image

from np_spray import REWORK, cells, rows, tinted, water
from np_water_join import placed, turned
from np_water_pieces import crowns, fronts, low_foam
from np_water_ring import hushed

PAINTED = 1536


def trimmed(picture):
    return picture.crop(picture.getbbox())


@lru_cache
def low_waves():
    """w-wave's low ones: one torn up by the wind, a flat one, a small heap and a longer one, on their
    feet, all running to the right."""
    painted = water(REWORK / 'w-wave.png', width=256)
    boxes = [(1034, 300, 1237, 436), (1283, 300, 1487, 436), (45, 300, 260, 436), (50, 60, 500, 212)]

    return [trimmed(one) for one in cells(painted, boxes, PAINTED)]


def on_foot(out, picture, left, foot):
    out.alpha_composite(placed(picture, out.size, (left, foot + 1 - picture.height)))


def plunge(beat):
    """A body goes in: w-column boiling up, then the clot of w-ball breaking."""
    if beat == 0:
        column = water(REWORK / 'w-column.png', width=256)
        burst = trimmed(cells(column, [(270, 0, 522, 420)], PAINTED)[0])
    else:
        ball = water(REWORK / 'w-ball.png', width=288)
        bursts = cells(ball, rows([48, 412, 778, 1146], 320, (490, 679)), PAINTED)
        burst = trimmed(bursts[(1, 2, 3, 3)[beat - 1]])
        burst = turned(burst) if beat == 4 else burst

    out = Image.new('RGBA', (62, 38))
    on_foot(out, burst, (62 - burst.width) // 2, 37)

    return tinted(out, alpha=0.7) if beat == 4 else out


def drop(beat):
    """Something small goes in."""
    out = Image.new('RGBA', (22, 12))
    crown = crowns()[(0, 1, 2, 3, 0)[beat]]
    on_foot(out, crown, (22 - crown.width) // 2, 11)

    return tinted(out, alpha=(1, 1, 1, 0.8, 0.5)[beat])


def wade(look):
    """Two tufts of low foam with their own torn ends, one at each side of the legs."""
    out = Image.new('RGBA', (44, 9))
    flat = low_foam()[1]
    left, right = (trimmed(flat.crop((start, 0, start + 17, flat.height))) for start in (9, 35))
    on_foot(out, turned(right) if look % 2 else left, 2 + look // 2, 5)
    on_foot(out, turned(left) if look > 1 else right, 27 - look % 2, 5)

    return hushed(out, (0.68, 0.8, 0.7), roof=150, colour=0.7)


def wake(look):
    """A wader going right: the water he pushes before him, and foam falling back from it."""
    out = Image.new('RGBA', (56, 12))
    trail = low_foam()[look % 2]
    trail = turned(trail) if look > 1 else trail
    on_foot(out, tinted(trail.crop((0, 0, 40, trail.height)), alpha=0.6), 2 - look, 9)
    bow = fronts()[look % 2]
    on_foot(out, bow, 54 - bow.width, 8)

    return hushed(out, (0.8, 0.88, 0.8), roof=172)


def lap(look):
    """Froth against a wall to its right."""
    out = Image.new('RGBA', (14, 6))
    flat = low_waves()[1]
    on_foot(out, flat.crop((look * 4, flat.height - 3, look * 4 + 8, flat.height)), 6, 4)

    return hushed(out, (0.56, 0.64, 0.56), roof=120, colour=0.5)


def surge(look):
    """The long low swell that tells a rise, going right: its crest at column 128, two lesser ones behind."""
    out = Image.new('RGBA', (150, 24))
    torn, flat, heap, long = low_waves()
    for wave, crest, share in ((flat, 34, 0.7), ((heap, torn)[look % 2], 78, 0.85), (long, 128, 1)):
        on_foot(out, tinted(wave, alpha=share), crest - wave.width // 2 + (0, 1, 2, 1)[look], 18)

    return out


def rush(look, pitch=32):
    """Wavelets that run to the left; in the loop's four looks each comes to where the next one stood."""
    out = Image.new('RGBA', (256, 22))
    torn, flat, heap, _ = (turned(one) for one in low_waves())
    for i in range(9):
        wave = (flat, torn, flat, heap, torn)[(i % 8 + look * 2) % 5]
        left = i * pitch - look * pitch // 4 - 4
        on_foot(out, tinted(wave, alpha=0.85), left, 19)

    return out


def build():
    made = {}
    for beat in range(5):
        made |= {f'splash-s-{beat}': drop(beat), f'splash-l-{beat}': plunge(beat)}

    kinds = {'wade': wade, 'wake': wake, 'flood-lap': lap, 'flood-surge': surge, 'rush': rush}
    for look in range(4):
        made |= {f'{name}-{look}': draw(look) for name, draw in kinds.items()}

    return {name: hushed(one, (0.94, 0.97, 0.9), roof=205) for name, one in made.items()}
