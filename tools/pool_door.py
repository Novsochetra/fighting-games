"""Build the door that closes Croc's Pool, whole and broken open.

    python3 tools/pool_door.py [<concepts>]

reads the round 8 cut-out of the Khmer gate tower (concepts/stages/tonle-sap/game-size/r8/, cut by
tools/tonle_sap_round8.py) and writes assets/sprites/props/pool-door.png and pool-door-broken.png.
The tower is seen from the side: its porch turns its door to the hero, who runs right, so he runs
straight in. Krea paints a thing only once, so the broken door is the whole one's own pixels with
its doors burst in: the stone stays put pixel for pixel when the one is drawn over the other.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tonle_sap_sprites import CONCEPTS, save, without_specks  # noqa: E402

PROPS = Path(__file__).resolve().parent.parent / 'apps/web/games/steel-and-dust-2/assets/sprites/props'
CUT_OUT = 'r8/r8b-door-side-s2808.png'
# a wall and its broken twin are drawn on even columns of the screen, two sprite pixels to each
WIDTH = 218
# the stage ends at the tower's right edge, and the smash's shake throws the world up to 3 screen
# pixels left, which would bare the sky beside it: the wall runs on past the edge, mirrored
BLEED = 8
# the door leaves between their jambs, from the lintel to the sill, in the sprite's own pixels
LEAVES = (64, 240, 89, 364)
# how far the burst leaves still hang from each jamb, row by row down the door, as splintered ends
HINGE_STUBS = (5, 3, 6, 2, 4, 6, 1, 3, 5, 2)
# plank ends thrown onto the sill's step, two rows thick: where each lands and how long it is
SPLINTERS = ((50, 367, 5), (59, 371, 4), (93, 366, 6), (101, 371, 4), (71, 374, 3), (82, 376, 5))
# the plinth tools/tonle_sap_round8.py runs down to the water starts this far down; its left end is
# a straight cut through the stone, which takes the painting's own outline
PLINTH_TOP = 382
OUTLINE = (8, 6, 22, 255)


def whole(concepts):
    cut_out = Image.open(concepts / CUT_OUT).convert('RGBA')
    cell = Image.new('RGBA', (WIDTH + BLEED, cut_out.height))
    cell.alpha_composite(cut_out, (WIDTH - cut_out.width, 0))

    edge = cell.crop((WIDTH - BLEED, 0, WIDTH, cell.height)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    cell.alpha_composite(edge, (WIDTH, 0))

    return cell


def with_plinth_outlined(door):
    out = door.copy()
    for y in range(PLINTH_TOP, door.height):
        drawn = [x for x in range(door.width) if door.getpixel((x, y))[3]]
        if drawn:
            out.putpixel((drawn[0], y), OUTLINE)

    return out


def colours_in(image, box):
    left, top, right, bottom = box
    colours = {image.getpixel((x, y)) for x in range(left, right) for y in range(top, bottom)}

    return sorted((colour for colour in colours if colour[3]), key=lambda colour: sum(colour[:3]))


def reddest(colours, count):
    return sorted(colours, key=lambda colour: colour[0] - colour[2], reverse=True)[:count]


def burst(door):
    out = door.copy()
    left, top, right, bottom = LEAVES
    dark = colours_in(door, LEAVES)[0]
    for y in range(top, bottom):
        stub = HINGE_STUBS[(y - top) // 12 % len(HINGE_STUBS)]
        for x in range(left + stub, right - stub):
            out.putpixel((x, y), dark)

    # the planks' own lit red, which shows on the grey step where their dark faces would not
    plank = reddest(colours_in(door, LEAVES)[-12:], 3)
    for x, y, length in SPLINTERS:
        for spot in ((x + step, y + row) for step in range(length) for row in (0, 1)):
            if door.getpixel(spot)[3]:
                out.putpixel(spot, plank[(spot[0] + spot[1]) % len(plank)])

    return out


def build(concepts):
    door = save(whole(concepts), PROPS / 'pool-door.png', 40, 6, 0.5,
                lambda out: with_plinth_outlined(without_specks(out)))
    broken = burst(door)
    broken.save(PROPS / 'pool-door-broken.png')
    print('pool-door-broken.png', broken.size)


if __name__ == '__main__':
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else CONCEPTS)
