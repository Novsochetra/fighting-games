"""The raiders' crane on the last quay with the temple's stone lotus on its hook (`cw-crane`, 16 frames
that repeat), put together from the parts of ../chatgpt/rework/c-crane.png: the beam lies in the fork of
the two legs, the lotus hangs from its wheel and swings a pixel or two, the netted stone at its tail
answers a beat later. Each leg stands on a flat block of the quay's old wall (cw-wall-b.png), as at this size
the painted ones shrink to round caps. Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_crane.py"""
import numpy as np
from PIL import Image

from np_art import pieces, save
from np_settle import settled
from np_zone_causeway_lookout import inked
from np_zone_causeway_painted import cut, masonry, tinted

FRAMES = 16
WIDTH, SMALLER, THIN = 160, 132, 110
# old bamboo and rope, browner and darker than any stone; and the stones on its ropes, which are pale
DRY = dict(multiply=(0.79, 0.84, 0.79), saturation=0.76)
LOAD = dict(multiply=(0.9, 1.0, 0.95), saturation=0.7)
# wood and rope are orange in the painting: from so much of a pixel's red less its blue
ORANGE = 0.48
SIZE = (132, 97)
LEGS, BEAM = (34, 0), (13, 6)
# where the two ropes leave the beam, and how long they are; the lotus is wound up close under its wheel, clear of
# the stones on the sledge
HOOK, TAIL = (114, 13, 1), (20, 20, 12)
# the row the painted feet begin on; a block of the wall [left, top, right, foot] and the middle of the leg on it
FEET, BLOCKS = 90, (((87, 18, 105, 26), 42), ((190, 37, 207, 45), 81))
SUNLIT, INK = (1.2, 1.22, 1.24), (52, 42, 31)


def toned(width):
    raw = cut('rework/c-crane', width)
    red, _, blue, _ = np.moveaxis(np.asarray(raw).astype(float), -1, 0)
    wood = (red - blue) / np.maximum(red, 1) > ORANGE
    out = tinted(raw, **LOAD)
    out.paste(tinted(raw, **DRY), (0, 0), Image.fromarray((wood * 255).astype(np.uint8)))

    return out


def footed(legs):
    """Both legs on their blocks, each closed all round by the wall's own dark joint."""
    out = Image.new('RGBA', (SIZE[0], SIZE[1]))
    out.paste(legs.crop((0, 0, legs.width, FEET)), LEGS)
    wall = tinted(masonry('cw-wall-b', 256, colours=28, keyed=False), SUNLIT)
    for box, middle in BLOCKS:
        block = np.asarray(wall.crop(box)).copy()
        block[[0, -1], :, :3] = block[:, [0, -1], :3] = INK
        block[[0, 0, -1, -1], [0, -1, 0, -1]] = 0
        out.paste(Image.fromarray(block), (middle - block.shape[1] // 2, SIZE[1] - len(block)))

    return out


def parts():
    """The legs, the beam, the lotus in its sling, the netted stone, and the loose rope."""
    alone = lambda width: [settled(inked(one), 0.02) for one in pieces(toned(width), gap=2, smallest=40)]
    legs, beam, *_ = alone(WIDTH)
    lotus, stone = alone(SMALLER)[2:4]

    return footed(legs), beam, lotus, stone, alone(THIN)[4]


def swung(picture, sway, over):
    """Every row moved over by its depth under the beam, `sway` pixels at the row `over`."""
    pixels = np.asarray(picture)
    out = np.zeros_like(pixels)
    for row, line in enumerate(pixels):
        out[row] = np.roll(line, int(round(sway * min(row / over, 1))), axis=0)

    return Image.fromarray(out)


def hung(rope, load, spot):
    """The load on its rope, in a picture of its own whose first row is the beam's."""
    x, top, long = spot
    out = Image.new('RGBA', (SIZE[0], SIZE[1] - top))
    out.alpha_composite(rope.crop((0, 6, rope.width, 6 + long + 2)), (x - rope.width // 2, 0))
    out.alpha_composite(load, (x - load.width // 2, long))

    return out


def crane():
    legs, beam, lotus, stone, rope = parts()
    load, weight = hung(rope, lotus, HOOK), hung(rope, stone, TAIL)
    for number in range(FRAMES):
        turn = number / FRAMES * 2 * np.pi
        out = Image.new('RGBA', SIZE)
        out.alpha_composite(swung(load, 1.7 * np.sin(turn), HOOK[2]), (0, HOOK[1]))
        out.alpha_composite(swung(weight, 1.2 * np.sin(turn - 1.1), TAIL[2]), (0, TAIL[1]))
        out.alpha_composite(beam, BEAM)
        out.alpha_composite(legs)
        yield out


if __name__ == '__main__':
    for number, picture in enumerate(crane()):
        save(picture, f'dress/cw-crane-{number}.png')
