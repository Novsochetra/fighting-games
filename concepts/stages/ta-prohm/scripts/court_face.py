"""The Great Tree's stone face, cut from ../krea/krea-court-face.png (Krea's, cleaned by Pixelize onto its
own pixels). The face before it was a head stuck on the wall; this one is carved across the wall's own
stones, and ends on whole ones. Halved, it takes the wall's own shades: a carving is no darker than
the joints beside it and no brighter than the stones. `python3 court_face.py`.
"""
from PIL import Image

from chatgpt_props import lightness
from chatgpt_tiles import CLEAR, HERE, OUT

PICTURE = HERE.parent / 'krea' / 'krea-court-face.png'
# the picture's pixels to one of its own
PIXEL = 1024 / 174
# each course of stones kept, in the picture's pixels: its top and bottom, and its stones' ends
COURSES = [
    (90, 209, 350, 690),
    (209, 311, 208, 848),
    (311, 410, 288, 824),
    (410, 511, 198, 808),
    (511, 605, 274, 836),
    (605, 708, 196, 814),
    (708, 784, 274, 760),
]
# the stretch of the court's wall (tree-court.png) whose colours the face takes, and the shades, dark to
# light, it lies between
WALL = (80, 92, 150, 146)
DARK, LIGHT = 62, 178
# how much of its own colour a shade keeps beside how light it is, as it looks for the wall's
HUE = 0.5
# its eyes while the boss is up: each slit's row, where it starts, and its glow from there
EYES = [(37, 17, 'eccce'), (37, 32, 'eccce')]
AMBER = {'c': (255, 214, 120), 'e': (232, 142, 52)}


def own(value):
    return round(value / PIXEL)


def kept(picture):
    out = Image.new('RGBA', picture.size, CLEAR)
    for top, bottom, left, right in COURSES:
        box = (own(left), own(top), own(right), own(bottom))
        out.paste(picture.crop(box), box[:2])

    return out.crop(out.getbbox())


def wall_colours():
    wall = Image.open(OUT / 'tree-court.png').convert('RGB').crop(WALL)

    return sorted(set(wall.get_flattened_data()))


def nearest(colour, colours):
    def far(other):
        shade = lightness(colour) - lightness(other)
        hue = sum(abs((one - lightness(colour)) - (two - lightness(other))) for one, two in zip(colour, other))

        return abs(shade) + HUE * hue

    return min(colours, key=far)


def settled(face):
    shades = [lightness(pixel) for pixel in face.get_flattened_data() if pixel[3]]
    lowest, highest = min(shades), max(shades)
    colours = wall_colours()

    out = Image.new('RGBA', face.size, CLEAR)
    for y in range(face.height):
        for x in range(face.width):
            *colour, alpha = face.getpixel((x, y))
            if alpha > 127:
                shade = lightness(colour)
                wanted = DARK + (shade - lowest) * (LIGHT - DARK) / (highest - lowest)
                moved = tuple(channel + wanted - shade for channel in colour)
                out.putpixel((x, y), (*nearest(tuple(round(channel) for channel in moved), colours), 255))

    return out


def awake(face):
    out = face.copy()
    for y, left, glow in EYES:
        for x, key in enumerate(glow, left):
            out.putpixel((x, y), (*AMBER[key], 255))

    return out


def main():
    face = kept(Image.open(PICTURE).convert('RGBA'))
    face = settled(face.resize((face.width // 2, face.height // 2), Image.BOX))
    face.save(OUT / 'face.png')
    awake(face).save(OUT / 'face-lit.png')
    print('face', face.size)


if __name__ == '__main__':
    main()
