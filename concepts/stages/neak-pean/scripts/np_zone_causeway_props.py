"""The smaller things on the Drowned Causeway, each cut from a painting: the lintel that has slid under the quay
(`cw-sunk-lintel`), the post of the drowned gallery at the foot of the stair (`cw-gallery-post`), the raiders'
lamp on its worn post (`cw-lamp-post`), the oil lamps set out for the lake (`cw-offering`), and the lake's lotus
(`cw-lotus`). What the raiders hide behind is cut by
np_zone_causeway_covers.py.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_props.py"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, painting, pieces, save
from np_layers_temple_kit import ramped
from np_settle import settled
from np_zone_causeway_covers import lintel
from np_zone_causeway_painted import LAKE, cut, drowned, tinted

# the first zone's brown stores, a little greyer here over the lake
STORES = dict(multiply=(0.82, 0.83, 0.76), saturation=0.8)
# (which thing of the painting, how wide the painting is cut)
LAMP = (3, 170)
# its log in the grey of the boardwalk it stands behind; the lantern, right of the column, keeps its warmth
WALK_WOOD, LANTERN = dict(multiply=(0.93, 1.0, 0.93), saturation=0.72), (13, 9)
# under the deck its own log goes on down into the lake: which of its rows come again, how often, every second time
# upside down so that its grain runs on, and the row of the screen the whole of it begins on
LOG, TIMES, LAMP_TOP = (0, 14, 13, 33), 3, 74
# the rows of the painted lintel without the stones that hold it up on the road, and how many columns it slopes a
# row in
BEAM, SLOPE = 19, 8
# as pale as it is, the lake's own tint over it leaves it a quiet thing at the bottom
SUNKEN = dict(multiply=(1.12, 1.36, 1.16), saturation=0.4)
# the post: how wide its painting is cut, in the brown of the weir, and the row of the screen its foot stands on
POST, POST_FOOT = 165, 202
WEIR = dict(multiply=(0.76, 0.79, 0.71), saturation=0.72)
POST_SHADE = (42, 44, 36)
# it was painted for the hazy distance, without the dark line of what stands by the road
OUTLINE = 0.52
FRAMES = 8
# the lotus in the turf's own greens, so it is never the brightest green on its screen: one for each light of it
LEAF = dict(multiply=(0.86, 1.0, 0.9), saturation=0.62)
SAGE = [(0, (45, 56, 40)), (54, (54, 71, 47)), (70, (64, 83, 53)), (80, (74, 95, 58)), (97, (88, 111, 64)), (118, (106, 128, 70)),
        (130, (120, 143, 76)), (150, (134, 154, 80)), (175, (160, 168, 118)), (205, (190, 192, 148)), (225, (212, 211, 172))]


def sunk_lintel():
    """The raiders' own cover is this same painting; this one lies with its left end deep in the sand."""
    beam = lintel().crop((0, 0, 73, BEAM))
    out = Image.new('RGBA', (beam.width, beam.height + (beam.width - 1) // SLOPE))
    for x in range(0, beam.width, SLOPE):
        out.paste(beam.crop((x, 0, min(x + SLOPE, beam.width), BEAM)), (x, (beam.width - 1 - x) // SLOPE))

    return settled(tinted(out, **SUNKEN), 0.02)


def gallery_post():
    """The free post beside the painter's gallery, whole: its wet foot stands in the lake."""
    post = pieces(tinted(cut('rework/c-gallery', POST), **WEIR), gap=2, smallest=60)[-1]
    pixels = np.asarray(settled(post, 0.02)).copy()
    solid = pixels[..., 3] > 0
    inside = np.pad(solid, 1)
    edge = solid & ~(inside[1:-1, :-2] & inside[1:-1, 2:] & inside[2:, 1:-1])
    pixels[edge, :3] = (pixels[edge, :3] * OUTLINE).round()
    pixels[solid, :3] = np.maximum(pixels[solid, :3], POST_SHADE)

    return drowned(Image.fromarray(pixels), POST_FOOT - post.height, LAKE)


def store(which, width):
    return settled(pieces(tinted(cut('rework/edge-props', width), **STORES), gap=2, smallest=60)[which], 0.025)


def lengthened(post):
    more = post.crop(LOG)
    out = Image.new('RGBA', (post.width, post.height + TIMES * more.height))
    out.paste(post, (0, 0))
    for i in range(TIMES):
        out.paste(more, (0, post.height + i * more.height))
        more = more.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    return out


def lamp_post():
    post = store(*LAMP)
    toned = tinted(post, **WALK_WOOD)
    toned.paste(post.crop((*LANTERN, *post.size)), LANTERN)

    return drowned(lengthened(toned), LAMP_TOP)


def lotus(frame):
    return ramped(tinted(Image.open(BACKDROPS / f'dress/lotus-a-{frame}.png').convert('RGBA'), **LEAF), SAGE)


def offering(frame):
    """Five lamps in their bowls; one flame after another ducks by a pixel."""
    lamps = pieces(painting('dress-offerings', width=145, colours=32), gap=2, smallest=10)[7]
    lamps = tinted(lamps, (1, 1, 1), 0.85)
    left = frame * lamps.width // FRAMES
    right = (frame + 1) * lamps.width // FRAMES
    flame = lamps.crop((left, 0, right, 4))
    lamps.paste((0, 0, 0, 0), (left, 0, right, 1))
    lamps.paste(flame.crop((0, 0, flame.width, 3)), (left, 1))

    return lamps


if __name__ == '__main__':
    pictures = {
        'dress/cw-sunk-lintel': sunk_lintel(), 'dress/cw-gallery-post': gallery_post(),
        'dress/cw-lamp-post': lamp_post(),
        **{f'dress/cw-lotus-{frame}': lotus(frame) for frame in range(3)},
        **{f'dress/cw-offering-{i}': offering(i) for i in range(FRAMES)},
    }
    for name, picture in pictures.items():
        print(save(picture, f'{name}.png').name, picture.size)
