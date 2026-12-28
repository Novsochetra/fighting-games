"""The great terrace the last fight stands on, its ruined end on the way to it, and the walls behind both, cut from
ChatGPT's paintings chatgpt/sun-terrace.png and sun-rail.png. The quay the moat's boat waits at is cut the same way, from
chatgpt/quay-wall.png. Each is laid over the road's tiles from the walk line
down to the foot of the screen; the walls go into the picture `sanct-temple` (bc_layers_temple_sanctuary)."""
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

from bc_art import MISSION, graded, painting, save

COLOURS = 40
# game rows from the walk line to the foot of the screen
DEEP = 66
GRASS = 5
# rows of a course at a front's end, and how much each falls short
COURSE = 9
TEETH = (0, 9, 3, 12, 5, 10, 2)
# painted pixels to one of the game's
SCALE = 4
SHADE = {'multiply': (0.98, 1.1, 1.3), 'saturation': 0.62}


def rows_of(name, box, bands, wide):
    """the painting's box with only its `bands` of rows, so that what matters fits over the foot of the screen"""
    whole = Image.open(MISSION / 'chatgpt' / f'{name}.png').convert('RGB').crop(box)
    kept = [whole.crop((0, top, whole.width, foot)) for top, foot in bands]
    out = Image.new('RGB', (whole.width, sum(part.height for part in kept)))
    y = 0
    for part in kept:
        out.paste(part, (0, y))
        y += part.height

    with tempfile.TemporaryDirectory() as folder:
        cut = Path(folder) / f"{name}-calm2-{'-'.join(map(str, (*box, *sum(bands, ()))))}.png"
        # the painted lichen is a speckle of single dots, which at this size would be noise on every stone
        out.filter(ImageFilter.MedianFilter(5)).save(cut)

        # the moat's lotus is pink, near the backdrop's own colour
        return painting(cut, wide, COLOURS, 'violet' if name.startswith('quay') else True)


def terrace(box, bands, line, name='sun-terrace', deep=DEEP, light=None):
    """a front whose walk line lies at row `line` of the painting's box: its grass over it, its foot off the screen"""
    wide = round((box[2] - box[0]) / SCALE)
    picture = rows_of(name, box, bands, wide)
    top = round(line / SCALE) - GRASS
    out = Image.new('RGBA', (wide, deep + GRASS))
    out.alpha_composite(picture.crop((0, max(0, top), wide, min(picture.height, top + deep + GRASS))), (0, max(0, -top)))

    return grounded(graded(out, **(light or SHADE)))


def grounded(picture):
    """down to its last row: a painting that ends a row or two short is given its own last row again"""
    out = picture.copy()
    last = picture.getchannel('A').getbbox()[3]
    foot = picture.crop((0, last - 1, picture.width, last))
    for row in range(last, picture.height):
        out.paste(foot, (0, row))

    return out


def joined(picture, left_out):
    kept, x = [], 0
    for start, end in [*left_out, (picture.width, picture.width)]:
        kept.append(picture.crop((x, 0, min(start, picture.width), picture.height)))
        x = end
    out = Image.new('RGBA', (sum(part.width for part in kept), picture.height))
    x = 0
    for part in kept:
        out.paste(part, (x, 0))
        x += part.width

    return out


def toothed(picture, left=0, right=0):
    """the end of a front in courses, some stones longer than others, so that it is bound into the road's own stone and
    not cut off; from the row `left` or `right` down, 0 for an end that stands free"""
    out = picture.copy()
    for side, start in (('left', left), ('right', right)):
        for i, row in enumerate(range(start, picture.height, COURSE) if start else ()):
            short = TEETH[i % len(TEETH)]
            x = 0 if side == 'left' else picture.width - short
            out.paste((0, 0, 0, 0), (x, row, x + short, min(row + COURSE, picture.height)))

    return out


def rail(box):
    wide = round((box[2] - box[0]) / SCALE)
    picture = rows_of('sun-rail', box, [(0, box[3] - box[1])], wide)

    return graded(picture.crop(picture.getchannel('A').getbbox()), **SHADE)


# the carved scroll band is left out of the front with the arches: their candles must stand over the foot of the screen
FRONT = {'box': (12, 60, 1536, 411), 'bands': [(0, 108), (158, 351)], 'line': 43}
RUIN = {'box': (0, 580, 1536, 925), 'bands': [(0, 345)], 'line': 40}

# the quay by the moat, in the soft morning light: its wave band is left out, so that the boat under it is seen
QUAY = {'name': 'quay-wall', 'box': (0, 500, 1536, 1000), 'bands': [(0, 126), (186, 500)], 'line': 70, 'deep': 74,
        'light': {'multiply': (0.94, 1.02, 1.02), 'saturation': 0.8}}
QUAY_LEFT_OUT = [(0, 66), (330, 352), (376, 384)]

# columns of the ruined end that are left out: it is shorter than its painting, and ends in its great root
LEFT_OUT = [(142, 180), (333, 384)]

# the walls: a balustrade with two breaks, a low wall with trees on it, and the two sides of a gate
RAILS = {'balustrade': (0, 60, 1536, 262), 'wall': (0, 415, 1536, 608), 'gate': (0, 730, 1536, 956)}

if __name__ == '__main__':
    front = terrace(**FRONT)
    east = front.crop((front.width - 130, 0, front.width, front.height)).transpose(Image.FLIP_LEFT_RIGHT)
    save(front, 'dress/sa-terrace.png')
    save(east, 'dress/sa-terrace-east.png')
    ruin = toothed(joined(terrace(**RUIN), LEFT_OUT), left=29)
    save(ruin, 'dress/sa-ruin.png')
    quay = toothed(joined(terrace(**QUAY), QUAY_LEFT_OUT), left=21, right=21)
    save(quay, 'dress/mt-quay.png')
    print(quay.size, front.size, east.size, ruin.size)
