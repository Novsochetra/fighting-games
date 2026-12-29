"""The guano tub that hangs over the Deep's rock island, from the dressing's own hung tub: held by its
rope, the rope cut, and the tub alone. The game draws the first two standing on the road with the tub's
foot 40 over it, and the tub on its own by its foot (`src/sim/hazards/timber-props.js`)."""
from PIL import Image

from pb_art import BACKDROPS

DRESS = BACKDROPS / 'dress'
# from the island's walk up to the roof over it
DROP = 112
FOOT = 40
# the pulley and its rope over the tub's rim
RIG = 37


def rope_down(rig, height):
    """The cut rope: its straight part, repeated, with a frayed end."""
    strand = rig.crop((0, 0, rig.width, 20))
    out = Image.new('RGBA', (rig.width, height), (0, 0, 0, 0))
    out.alpha_composite(strand, (0, 0))
    middle = rig.width // 2
    for y in range(18, 40):
        light, dark = ((176, 142, 94, 255), (74, 56, 48, 255))
        sway = (0, 0, 1, 1, 1, 0)[(y // 4) % 6]
        out.putpixel((middle - 1 + sway, y), light if y % 3 else dark)
        out.putpixel((middle + sway, y), dark)
    for dx, y in ((-2, 40), (0, 41), (2, 40)):
        out.putpixel((middle + dx, y), (176, 142, 94, 255))

    return out


def build():
    hung = Image.open(DRESS / 'dp-hung-tub.png').convert('RGBA')
    top = DROP - FOOT - hung.height
    held = Image.new('RGBA', (hung.width, DROP), (0, 0, 0, 0))
    held.alpha_composite(hung.crop((0, max(0, -top), hung.width, hung.height)), (0, max(0, top)))
    tub = hung.crop((0, RIG, hung.width, hung.height))
    for name, picture in (('dp-tub-held', held), ('dp-tub-cut', rope_down(hung, DROP)),
                          ('dp-tub-down', tub)):
        picture.save(DRESS / f'{name}.png', optimize=True)
        print(name, picture.size, tub.getbbox())


if __name__ == '__main__':
    build()
