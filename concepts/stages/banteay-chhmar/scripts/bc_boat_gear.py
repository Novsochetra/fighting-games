"""What the war boat carries and rows with: the carved canopy that is her second level, the bronze lamp
at her prow and its flame, and one stone oar through a slow stroke of twelve drawings. `CANOPY`, `LAMP`
and `OAR` say where their marks are.
"""
from bc_boat_tools import BRONZE, Canvas, GLOW, MOSS, RUST, STONE, rgba, save_boat, speckle

# the canopy's walked roof row and its walk, in its own pixels; its foot is the deck row
CANOPY = {'walk': 6, 'left': 6, 'span': 64, 'width': 76, 'height': 55}
LAMP = {'width': 11, 'height': 20, 'frames': 3}
# the port on the hull, in each drawing; the blade's tip from the port through the stroke, seven
# drawings pulling through the water and five swinging forward just over it
OAR = {'width': 40, 'height': 26, 'port': (20, 3), 'frames': 12,
       'reach': [(15, 9), (12, 13), (7, 16), (1, 17), (-6, 16), (-11, 14), (-15, 10), (-14, 7), (-9, 6),
                 (-1, 6), (8, 6), (13, 7)]}
# rows under the port where the water lies: a blade below it is seen through it
OAR_WATER = 6
EAVE = ['KK..........', 'JKK.........', '.JJKK.......', '..HIJJK.....', '...HHIJJKKKK']
CAPITAL = ['.KKKKKK.', 'JIIIIIIG', '.HHHHHF.', '..IGGF..']


# the stone's letters in the drawings below, from its shade to its lit edge
TONES = {name: STONE[step] for name, step in zip('FGHIJK', (3, 4, 5, 6, 8, 9))}


def pillar(canvas, x, top, foot):
    """A turned stone shaft with a lotus capital and a stepped base, lit on its left."""
    canvas.rect(x + 2, top, 2, foot - top, STONE[7])
    canvas.rect(x + 4, top, 2, foot - top, STONE[5])
    canvas.rect(x + 6, top, 1, foot - top, STONE[3])
    for ring in (top + 9, top + 12, foot - 12):
        canvas.rect(x + 2, ring, 5, 1, STONE[8])
        canvas.rect(x + 2, ring + 1, 5, 1, STONE[2])

    canvas.rows(x, top, CAPITAL, TONES)
    canvas.rect(x + 1, foot - 5, 7, 2, STONE[7])
    canvas.rect(x, foot - 3, 9, 3, STONE[5])
    canvas.rect(x, foot - 3, 9, 1, STONE[8])


def arch(canvas, left, right, row):
    """The flame arch cut between the two pillars under the roof."""
    half = (right - left) / 2
    for x in range(left, right):
        far = abs(x - left - half) / half
        drop = row + round(5 * far ** 3)
        canvas.rect(x, row, 1, drop - row + 1, STONE[5])
        canvas.dot(x, drop + 1, STONE[3])
        if x % 4 == 0:
            canvas.rect(x, drop + 2, 1, 2, STONE[6])
    middle = left + int(half)
    canvas.rows(middle - 3, row - 1, ['..kk..', '.kllk.', 'klmmlk', '.kllk.', '..kk..'],
                {'k': STONE[2], 'l': BRONZE[2], 'm': BRONZE[3]})


def roof(canvas):
    left, span, walk = CANOPY['left'], CANOPY['span'], CANOPY['walk']
    canvas.rect(left, walk, span, 1, STONE[9])
    canvas.rect(left, walk + 1, span, 1, STONE[7])
    canvas.rect(left - 1, walk + 2, span + 2, 2, STONE[5])
    canvas.rect(left - 1, walk + 4, span + 2, 1, STONE[2])
    for i in range(span // 6):
        canvas.rows(left + 1 + i * 6, walk + 2, ['kiiik', '.kik.'], {'i': STONE[7], 'k': STONE[3]})
    canvas.rect(left, walk + 5, span, 1, STONE[4])
    # the eaves' ends curl up like a serpent's tail, outside the walk
    canvas.rows(0, walk - 4, EAVE, TONES)
    canvas.rows(left + span - 6, walk - 4, [line[::-1] for line in EAVE], TONES)


def canopy():
    canvas = Canvas(CANOPY['width'], CANOPY['height'])
    walk, foot = CANOPY['walk'], CANOPY['height'] - 1
    arch(canvas, 18, 58, walk + 6)
    pillar(canvas, 9, walk + 6, foot + 1)
    pillar(canvas, 58, walk + 6, foot + 1)
    roof(canvas)
    speckle(canvas, 10, walk, 22, 5, MOSS[1:], 12, 0.35)
    speckle(canvas, 46, walk + 2, 24, 4, RUST[1:3], 13, 0.25)
    speckle(canvas, 56, foot - 14, 12, 12, MOSS[:2], 14, 0.3)
    canvas.outline(STONE[0])

    return canvas.image()


def lamp(flame):
    """A bronze lamp on its chain; `flame` is how the wick leans in this drawing."""
    canvas = Canvas(LAMP['width'], LAMP['height'])
    for row in range(0, 7, 2):
        canvas.dot(5, row, BRONZE[2])
        canvas.dot(5, row + 1, BRONZE[1])
    canvas.rows(1, 7, ['..bbbbb..', '.bcdddcb.', 'ab.....ba'], {'a': BRONZE[0], 'b': BRONZE[1],
                                                              'c': BRONZE[2], 'd': BRONZE[3]})
    lean = (0, 1, -1)[flame]
    canvas.rows(4 + lean, 9, ['.o.', 'oyo', 'ywy'], {'o': GLOW[1], 'y': GLOW[2], 'w': GLOW[3]})
    canvas.rows(1, 12, ['abcdddcba', '.abccbba.', '..abbba..', '...aaa...', '....c....'],
                {'a': BRONZE[0], 'b': BRONZE[1], 'c': BRONZE[2], 'd': BRONZE[3]})

    return canvas.image()


def oar(frame):
    """A stone oar from its port to its blade: a pale shaft, a broad leaf blade edged in dark, both
    greener and dimmer where the water covers them."""
    canvas = Canvas(OAR['width'], OAR['height'])
    px, py = OAR['port']
    dx, dy = OAR['reach'][frame]
    end = (px + dx, py + dy)
    shaft = (px + round(dx * 0.6), py + round(dy * 0.6))
    canvas.line((px - 1, py - 1), shaft, STONE[7], 3)
    canvas.line((px - 1, py - 1), shaft, STONE[9], 2)
    for step, thick in [(0.64, 4), (0.74, 6), (0.84, 6), (0.93, 5), (1.0, 3)]:
        x, y = px + round(dx * step) - thick // 2, py + round(dy * step) - thick // 2
        canvas.rect(x, y, thick, thick, STONE[7])
        canvas.rect(x, y, thick - 1, 1, STONE[9])
    canvas.line(shaft, end, STONE[8])
    canvas.dot(end[0], end[1], RUST[3])
    canvas.outline(STONE[0])
    submerge(canvas, py + OAR_WATER)

    return canvas.image()


def submerge(canvas, water):
    """Below the water each pale tone turns to the lake's own, and keeps its edge."""
    wet = canvas.pixels[water:]
    for dry, under in [(STONE[9], STONE[7]), (STONE[8], STONE[6]), (STONE[7], STONE[5]), (STONE[0], STONE[1])]:
        wet[(wet[..., :3] == rgba(dry)[:3]).all(axis=2) & (wet[..., 3] > 0)] = rgba(under)


def strip(pictures):
    canvas = Canvas(pictures[0].width * len(pictures), pictures[0].height)
    for index, picture in enumerate(pictures):
        canvas.paste(picture, index * picture.width, 0)

    return canvas.image()


def paint_gear():
    return (save_boat(canopy(), 'bc-warboat-canopy.png'),
            save_boat(strip([lamp(i) for i in range(LAMP['frames'])]), 'bc-warboat-lamp.png'),
            save_boat(strip([oar(i) for i in range(OAR['frames'])]), 'bc-warboat-oar.png'))
