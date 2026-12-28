"""The small things of the causeway: what the raiders left at their loading place, the lotus and the
heaps of fallen stone, and the myna and the frog at their own size beside a man of 30.

    ~/flux3-env/bin/python bc_zone_causeway_small.py
"""
from PIL import Image

from bc_art import BACKDROPS, save
from bc_dress_morning_tools import drawn, finished, mirrored, ordered, shifted, sized, stack, trim
from bc_zone_causeway_tones import HONEY, MOSS, STONE, WOOD, is_leaf, ramped

# (name, picture, its box there, how tall it stands)
THINGS = (
    ('cz-tea', 'mason-things', (1490, 400, 1760, 700), 19),
    ('cz-basket-pegs', 'mason-things', (770, 50, 1040, 330), 17),
    ('cz-jar-ladle', 'mason-things', (1470, 50, 1760, 330), 17),
    ('cz-mallet', 'mason-things', (50, 50, 320, 330), 15),
    ('cz-coil', 'mason-things', (410, 50, 700, 330), 11),
    ('cz-lotus-tall', 'moat-things', (1540, 200, 1800, 600), 40),
    ('cz-raft', 'moat-things', (1230, 380, 1560, 600), 20),
)
# the great fig's roots, down the wall where the two roads meet
ROOTS = (0, 60, 275, 740)
HANGING_MOSS = (590, 62, 815, 600)
BRASS_LAMP = (1712, 40, 1940, 408)
BRASS = ('#3a332c', '#6b4d33', '#9a6d3c', '#c79350', '#ecc67e')
FIG = ('#33453f', '#566650', '#7f8a68', '#a9ad86', '#cfcca4')
FERN = ('#23403c', '#3d5c42', '#66804b', '#9aa65c')
HEAPS = (
    ('cz-heap-low', (10, 350, 330, 724), 22),
)


def fern(frame):
    """A fern of the near bank at a man's knee, its fronds' tips a pixel over in the wind."""
    plant = ramped(trim(ordered('front-plants', (480, 200, 744, 540), 25)), (FERN,), (), lift=0.8)

    return shifted(plant, range(0, 9), lambda y: frame)


FLAMES = (
    ('..y.', '.yw.', 'oww.', '.oo.'),
    ('.y..', '.wy.', '.wwo', '.oo.'),
    ('....', '.yy.', 'owwo', '.oo.'),
)
FIRE = {'o': '#d9822b', 'y': '#f4c04e', 'w': '#fff3c4'}


def lanterns():
    """The crooked lamp in the crane's own wood, its small flame in three frames."""
    lamp = ramped(Image.open(BACKDROPS / 'dress/cw-lantern-crook.png').convert('RGBA'), (WOOD,), (), lift=0.9)

    return [stack(lamp.width, lamp.height, [(lamp, 0, 0), (drawn(flame, FIRE), 20, 9)]) for flame in FLAMES]


def brass_lamps():
    """The raiders' oil lamp on its chain, under the lookout's floor."""
    lamp = trim(ordered('hanging-things', BRASS_LAMP, 26))
    bare = ramped(lamp, (BRASS,), (), lift=0.95)
    spout = lamp.width - 4

    return [stack(lamp.width + 1, 26, [(bare, 0, 0), (drawn(flame, FIRE), spout, 14)]) for flame in FLAMES]


def lotus_low():
    plant = mirrored(ordered('moat-things', (1540, 200, 1800, 600), 40))

    return trim(plant.crop((0, 13, plant.width, 40)))


def stony(picture):
    return ramped(picture, (MOSS, STONE), (is_leaf,))


if __name__ == '__main__':
    for name, source, box, tall in THINGS:
        save(finished(trim(ordered(source, box, tall))), f'dress/{name}.png')
    root = trim(ordered('hanging-things', ROOTS, 86))
    save(finished(ramped(root, (FIG,), ())), 'dress/cz-fig-root.png')
    for i, frame in enumerate(lanterns()):
        save(finished(frame), f'dress/cz-lantern-{i}.png')
    for i, frame in enumerate(brass_lamps()):
        save(finished(frame), f'dress/cz-lamp-{i}.png')
    post = Image.open(BACKDROPS / 'dress/cw-mooring-post.png').convert('RGBA')
    save(finished(ramped(post, (WOOD,), ())), 'dress/cz-mooring-post.png')
    moss = trim(ordered('hanging-things', HANGING_MOSS, 24))
    save(finished(ramped(moss, (FERN,), (), lift=0.9)), 'dress/cz-moss.png')
    for i in (0, 1):
        save(finished(fern(i)), f'dress/cz-fern-{i}.png')
    save(finished(lotus_low()), 'dress/cz-lotus-low.png')
    lion = ordered('moat-things', (1820, 280, 2140, 600), 36)
    save(finished(ramped(lion, (MOSS, HONEY), (is_leaf,))), 'dress/cz-lion.png')
    bowl = Image.open(BACKDROPS / 'dress/br-marigold-bowl.png').convert('RGBA')
    save(finished(sized(bowl, height=8)), 'dress/cz-offering.png')
    for name, box, tall in HEAPS:
        save(finished(stony(trim(ordered('block-heaps', box, tall)))), f'dress/{name}.png')
