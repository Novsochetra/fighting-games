"""The temple's outer gate on the far quay, where the moat ends and the trees begin: a gate tower broken
off over its door, a giant fig standing on what is left, its roots poured down both sides. The scene of
the crossing and the field's own meet behind it, so it is whole from the quay to the top of the screen."""
import numpy as np
from PIL import Image

from bm_art import pieces, snapped, without_specks
from bm_inks import BARK, HAZE, SKY, SUN, in_light
from bm_kit_matter import noise
from bm_pieces import WEIGHTS
from bm_props_lines import grow
from bm_props_matter import blank, painted
from bm_scene_crossing_landmark import landmark
from bm_scene_crossing_parts import RAMPS, clear, lay, only, parts_of, picture, recast, sunlit
from bm_scene_crossing_wall import heap

SIZE = (300, 216)
MIDDLE = 182
# the column of the gate tower's middle in its own cut
AXIS = 51
# the quay's top row, and the row the gate's broken head ends on
QUAY, HEAD = 160, 58
READ = dict(dark=16, light=212, steps=(0, 7), leaf=(0, 6), green='moss', least=4)
BARK_TONES = np.vstack([RAMPS['stone'][:1], in_light(BARK, 'moat')])
# where its door opens in the gate's own cut: left, top, right, foot
DOOR = (41, 34, 58, 67)


def gate():
    """The near painting's gate tower from its door's pediment down, its right side its left one turned."""
    image = snapped('moat-near').crop((433, 86, 522, 196))
    out = clear(101, 110)
    out.paste(image, (0, 0))
    wing = image.crop((0, 0, 12, 110)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    out.paste(wing, (89, 0))
    _, solid = parts_of(out)
    column = np.arange(101)
    broken = 5 + noise((101, 2), (13, 2), 3)[0] * 5 + np.abs(column - 44) * 0.16
    reach = AXIS - np.where(solid.any(1), solid.argmax(1), AXIS)
    keep = (np.arange(110)[:, None] >= broken[None]) & (column[None] <= AXIS + reach[:, None])

    stones = recast(only(out, keep), **READ)
    rgb, solid = parts_of(stones)
    # whoever fights on the quay is seen against its plinth: that lies in the light, and paler than he is
    row = np.arange(110)[:, None]

    return picture(rgb + (np.array(HAZE['moat']) - rgb) * (0.34 * np.clip((row - 66) / 10, 0, 1))[..., None], solid)


def beyond():
    """What one sees through the door: gold air, two pale trunks, the leaves on the ground."""
    left, top, right, foot = DOOR
    wide, tall = right - left, foot - top
    air = SKY['field']
    down = np.arange(tall)[:, None] / tall
    step = np.clip(4.6 - np.abs(down - 0.45) * 3 + noise((wide, tall), (6, 5), 2) * 0.5, 2, 6).round().astype(int)
    rgb = air[np.repeat(step, wide, 1) if step.shape[1] == 1 else step].astype(float)
    for x, broad in ((3, 3), (11, 2)):
        rgb[2:-6, x:x + broad] = air[3]
        rgb[2:-6, x] = air[5]

    rgb[-6:] = RAMPS['moss'][3]
    rgb[-6] = RAMPS['moss'][5]

    return picture(rgb, np.ones((tall, wide), bool))


def shorter(image, rows):
    first, last = rows
    out = clear(image.width, image.height - (last - first))
    out.paste(image.crop((0, 0, image.width, first)), (0, 0))
    out.paste(image.crop((0, last, image.width, image.height)), (0, first))

    return out


def fig():
    """The fig of the roofs' painting without the stones it stood on, its trunk a good deal shorter, in the
    same pale bark as the roots under it."""
    found = pieces(snapped('roofs-mid'), join=1)
    tree = max((piece for _, piece in found), key=lambda piece: piece.height)
    tree = tree.crop((0, 0, tree.width, 209))
    rgb, solid = parts_of(tree)
    crown = recast(tree, **{**READ, 'green': 'leaf', 'least': -4, 'dark': 26})
    light = np.clip((rgb @ WEIGHTS - 20) / 190, 0, 1)
    bark = picture(BARK_TONES[(light * 6).round().astype(int)], solid)
    trunk = np.arange(tree.height)[:, None] > 104 + np.abs(np.arange(tree.width) - 104)[None] * 0.3

    return shorter(Image.composite(bark, crown, Image.fromarray(np.uint8(trunk * 255))), (143, 181))


# (points down the wall from the fig's foot to the quay, how broad), counted from the gate's middle
ROOTS = (
    (((-20, 50), (-30, 66), (-40, 92), (-46, 126), (-58, 162)), 9), (((18, 50), (31, 68), (38, 96), (42, 130), (56, 162)), 9),
    (((-10, 54), (-19, 68), (-25, 92), (-28, 116), (-34, 146)), 5), (((10, 54), (21, 74), (25, 100), (28, 126), (34, 156)), 6),
    (((-28, 60), (-42, 78), (-54, 104), (-62, 134), (-78, 162)), 6),
)


def rooted(out, roots, seed=0):
    """Roots down the stones, the great ones over the small, each with its shade on what lies under it."""
    drawing = blank(*SIZE)
    for number, (path, broad) in sorted(enumerate(roots), key=lambda root: root[1][1]):
        grow(drawing, [(MIDDLE + x, y) for x, y in path], (broad + 1, broad * 0.6), seed + number * 3, 'bark', press=False, base=0.52, swell=0.3)

    out.alpha_composite(painted(drawing, 'moat'))

    return out


def outer_gate():
    out = clear(*SIZE)
    tree = lay(clear(*SIZE), fig(), MIDDLE - 104, HEAD + 6)
    row, column = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    # past the gate's own head its roots go on down as strands: none lies on the air
    out.alpha_composite(only(tree, np.abs(column - MIDDLE) < np.interp(row, (38, 60), (90, 26))))
    lay(out, heap(104, 40, 8), MIDDLE - 114, QUAY + 10)
    lay(out, heap(92, 34, 9), MIDDLE + 22, QUAY + 10)
    body = gate()
    lay(out, body, MIDDLE - AXIS, QUAY + 2)
    lay(out, beyond(), MIDDLE - AXIS + DOOR[0], QUAY + 2 - body.height + DOOR[3])

    return sunlit(without_specks(landmark(rooted(out, ROOTS)), 8), SUN['moat'], 0.3, 1)
