"""Whole stones where two walls of the Drowned Causeway meet, so that no joint is one upright line: between the
stair and the weir (`cw-joint-weir`), between the quay and the boat house (`cw-joint-boathouse`), and the free
end of the shore's wall over the ferry's gap (`cw-end-shore`), all out of ../chatgpt/rework/cw-wall-ends.png.
Each is made of the painting's own courses, from under the kerb down to the bed; laid over the kit's stones.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_joints.py"""
import numpy as np
from PIL import Image, ImageDraw

from np_art import pieces, save
from np_settle import settled
from np_zone_causeway_painted import LAKE, LINE, SHADE, WET, cut, masonry, tinted

# eight of the painting's px to one of the game's
WIDTH, FOOT = 192, 224
# from this row on the painter has the stones wet; under the clear water they are as teal as all that lies there
DRY = 58
SUNK, DEEP = dict(multiply=(0.7, 0.98, 0.98), saturation=0.7), (20, 34, 34)
TIDE = 4
# each one's first row on the screen, its water's row, and its courses: (which of the four ends, from its row, to its row)
JOINTS = {
    'cw-end-shore': (145, LINE, [(0, 20, 47), (0, DRY, 91), (1, DRY, 77)]),
    'cw-joint-boathouse': (145, LINE, [(2, 31, DRY), (2, DRY, 90), (3, DRY, 78)]),
    'cw-joint-weir': (150, LAKE, [(3, 12, DRY), (3, DRY, 86)]),
}
# what of it would lie over a step or over open air
CLEAR = {'cw-joint-weir': [(0, 0, 17, 19), (0, 0, 32, 3)]}


def ends():
    """The four ends dry, and the same four under the water."""
    sunk = tinted(cut('rework/cw-wall-ends', WIDTH, 40), **SUNK)
    pixels = np.asarray(sunk).copy()
    pixels[..., :3] = np.where(pixels[..., 3:] > 0, np.maximum(pixels[..., :3], DEEP), 0)

    both = (masonry('cw-wall-ends', WIDTH), Image.fromarray(pixels))

    return [pieces(settled(whole, 0.02), gap=2, smallest=60) for whole in both]


def laid(first, line, courses):
    dry, sunk = ends()
    out = Image.new('RGBA', (max(end.width for end in dry), FOOT - first))
    row = 0
    for which, top, foot in courses:
        end = (dry if first + row < line else sunk)[which]
        out.alpha_composite(end.crop((0, top, end.width, foot)), (0, row))
        row += foot - top

    pixels = np.asarray(out).astype(float)
    tide = slice(line - first - TIDE, line - first)
    pixels[tide, :, :3] = np.maximum(pixels[tide, :, :3] * WET, np.array(SHADE) * (pixels[tide, :, 3:] > 0))

    return Image.fromarray(pixels.round().astype(np.uint8))


if __name__ == '__main__':
    for name, (first, line, courses) in JOINTS.items():
        picture = laid(first, line, courses)
        for box in CLEAR.get(name, []):
            ImageDraw.Draw(picture).rectangle(box, fill=(0, 0, 0, 0))

        print(save(picture, f'dress/{name}.png').name, picture.size)
