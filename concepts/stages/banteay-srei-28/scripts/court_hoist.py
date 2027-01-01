"""The hoist ride up the temple's outer wall, from the Moat to the Courts: three storeys of wall set together from three
paintings (`chatgpt/hoist/`), and the raiders' frame it hangs from. Two paintings meet along the joints of their stones.

    ride/court-wall.png         the wall, its broken end at the left
    dress/moat-wall-high.png    its foot, as the Moat's last screen shows it
    dress/court-hoist-frame.png
    ride/court-rope.png         one turn of the rope of the hoist's floor

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_hoist.py
"""
import numpy as np
from PIL import Image

from court_pieces import dull_rims
from sd_art import BACKDROPS, MISSION, cleared, graded, trimmed
from sd_one_sheet import pixelized
from way_pieces import no_plum

HOIST = MISSION / 'chatgpt/hoist'
SPOTS = 6
WIDE = 384
STOREY = 166
# the painted row each cornice begins on, and the wall's broken end in its painting
CORNICE = {'end': 24, 'middle': 0, 'old': 24}
EDGE = 148
WALL_COLOURS, WOOD_COLOURS = 64, 24
STONE = {'multiply': (1.16, 1.17, 1.16), 'saturation': 0.76, 'lift': -12}
WOOD = {'multiply': (0.94, 0.98, 1.0), 'saturation': 0.68}
DEEP, TEAL, DEEP_LIGHT = 260, 0.86, (1.5, 1.62, 1.6)
FRAME = 0.082
OVERLAP = 130
# storeys from the top, each its paintings from the wall's end on: [where it begins, painting, the painted column it begins at]
STOREYS = [
    [(0, 'end', EDGE), (90, 'old', 440), (1056, 'old', 0), (1760, 'middle', 860)],
    [(0, 'end', EDGE), (90, 'middle', 40), (1446, 'end', 640)],
    [(0, 'end', EDGE), (1250, 'middle', 640), (2010, 'old', 440)],
]
# the frame's own rope end, whose place the hoist's rope takes; and the rope over the knot of the hoist's floor
ROPE_END = 530, 330, 585, 620
ROPE = 33, 4, 37, 12
FOOT = 236, 96


def storey(name):
    top = CORNICE[name]
    picture = Image.open(HOIST / f'wall-{name}.png')
    picture = cleared(picture) if name == 'end' else picture.convert('RGBA')

    return np.asarray(picture.crop((0, top, picture.width, min(top + STOREY * SPOTS, picture.height)))).astype(float)


def toned_like(picture, other):
    """both by one painter, one a little redder"""
    solid = picture[..., 3] > 0
    out = picture.copy()
    for i in range(3):
        here, there = picture[..., i][solid], other[..., i]
        out[..., i] = (picture[..., i] - here.mean()) * (there.std() / here.std()) + there.mean()

    return np.clip(out, 0, 255)


def seam(cost):
    """the way down through the overlap that costs least: along the dark joints, where both are alike"""
    total = cost.copy()
    for y in range(1, len(total)):
        near = np.pad(total[y - 1], 1, constant_values=np.inf)
        total[y] += np.minimum(np.minimum(near[:-2], near[1:-1]), near[2:])

    way = [int(total[-1].argmin())]
    for y in range(len(total) - 2, -1, -1):
        left = max(way[-1] - 1, 0)
        way.append(left + int(total[y, left:way[-1] + 2].argmin()))

    return way[::-1]


def joined(parts):
    out = None
    tone = storey(parts[1][1])
    for at, name, begins in parts:
        piece = toned_like(storey(name), tone)[:, begins:begins + WIDE * SPOTS - at]
        if out is None:
            out = np.zeros((len(piece), WIDE * SPOTS, 4))
            out[:, :piece.shape[1]] = piece
            continue

        a, b = out[:, at:at + OVERLAP, :3], piece[:, :OVERLAP, :3]
        for y, cut in enumerate(seam(np.abs(a - b).sum(-1) + (a + b).sum(-1) * 0.5)):
            out[y, at + cut:] = 0
            out[y, at + cut:at + piece.shape[1]] = piece[y, cut:]

    return Image.fromarray(out.round().astype(np.uint8))


def deep_lit(picture):
    """the inside of the hole keeps its painted stones to see: its dark is lifted, a little to teal"""
    pixels = np.asarray(picture).astype(float)
    rgb = pixels[..., :3]
    teal = (rgb[..., 2] > rgb[..., 0] * TEAL) & (rgb.sum(-1) < DEEP)
    rgb[teal] = rgb[teal] * DEEP_LIGHT + 8

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def wall():
    whole = Image.new('RGBA', (WIDE * SPOTS, STOREY * SPOTS * len(STOREYS)))
    for i, each in enumerate(STOREYS):
        whole.paste(joined(each), (0, STOREY * SPOTS * i))

    return deep_lit(graded(whole, **STONE)), (WIDE, STOREY * len(STOREYS))


def frame():
    wood = cleared(Image.open(HOIST / 'frame.png'))
    wood.paste((0, 0, 0, 0), ROPE_END)
    wood = graded(trimmed(dull_rims(no_plum(wood))), **WOOD)

    return wood, (round(wood.width * FRAME), round(wood.height * FRAME))


def colours_of(picture):
    return sum(colour[3] > 0 for _, colour in picture.getcolors(1 << 18))


if __name__ == '__main__':
    high, = pixelized('court-wall', [wall()], WALL_COLOURS)
    high.save(BACKDROPS / 'ride/court-wall.png', optimize=True)
    high.crop((0, high.height - FOOT[0], FOOT[1], high.height)).save(BACKDROPS / 'dress/moat-wall-high.png', optimize=True)
    post, = pixelized('court-hoist-frame', [frame()], WOOD_COLOURS)
    post = trimmed(post)
    post.save(BACKDROPS / 'dress/court-hoist-frame.png', optimize=True)
    Image.open(BACKDROPS / 'dress/moat-hoist-floor.png').crop(ROPE).save(BACKDROPS / 'ride/court-rope.png')
    print('wall', high.size, colours_of(high), 'colours; frame', post.size, colours_of(post))
