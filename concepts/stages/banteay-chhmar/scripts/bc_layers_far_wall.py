"""The temple over the water at three distances. One long wall seen from the causeway, a nearer reach of it
with its face towers, and the west front that fills the moat's end; each stands on its own shore and in its
own broken mirror.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from bc_art import painting
from bc_layers_cuts import chatgpt, fig, palms
from bc_layers_kit import aired, blank, few, mirror, mirrored, relit, shoreline, stand, sunk
from bc_layers_woods import woods
from bc_pieces import pieces

PALE = ['#8da9b2', '#a2b9bb', '#b7c8c3', '#cdd6c9', '#e6e6d0']
MIDDLE = ['#54768a', '#72909a', '#93a9a6', '#b8c0ab', '#dfd9ba']
PALE_WOODS = ('#a9bfbf', '#bccdc6', '#d2dacb')
MIDDLE_WOODS = ('#6f9096', '#89a6a2', '#abbfae')
# of the west front in its 460 wide size: the row its roof is over, the first column of its first tower, and
# the top row and last column of the serpent on its corner
FRONT_ROOF, FRONT_TOWER, SERPENT = 80, 46, (66, 27)
NEAR_WOODS = ('#3f6a6e', '#5b8579', '#8aa67e')


@lru_cache(None)
def temple(width):
    whole = chatgpt('far-temple', width)

    return whole.crop(whole.getchannel('A').getbbox())


# the painted wall in its 330 wide size: towers as (middle, top row, foot row, half their width at the foot),
# the row of its top between two columns, and the steps its broken left end goes down in
TOWERS = [(42, 58, 98, 15), (102, 54, 98, 16), (173, 36, 90, 24), (152, 64, 98, 17), (235, 58, 98, 15), (293, 54, 98, 16)]
TOPS = [(0, 330, 96), (115, 206, 84)]
BROKEN = [(0, 7, 122), (7, 15, 112), (15, 24, 104)]


def outline(size, share):
    """Which pixels of the painting are wall and tower: its own woods are left out, so the sky and the sun
    come through between the towers."""
    wide, tall = size
    rows, columns = np.mgrid[:tall, :wide] / share
    kept = np.zeros((tall, wide), bool)
    for left, right, row in TOPS:
        kept |= (columns >= left) & (columns < right) & (rows >= row)

    for middle, top, foot, half in TOWERS:
        down = np.clip((rows - top) / (foot - top), 0, 0.999)
        # seven storeys, each a step wider than the one on it, its roof edge a little out over it
        storey = np.floor(down * 7) / 7 + 0.1 - 0.05 * (down * 7 % 1)
        kept |= (np.abs(columns - middle) <= half * (0.12 + 0.86 * storey ** 0.7)) & (rows >= top) & (rows <= foot)

    for left, right, row in BROKEN:
        kept &= ~((columns >= left) & (columns < right) & (rows < row))

    return kept


@lru_cache(None)
def reach(width):
    """The painted wall with its towers alone, a whole tower for the one the raiders' scaffold stands round."""
    share = width / 330
    wall = painting('cause-far', width).copy()
    box = [round(edge * share) for edge in (20, 40, 66, 98)]
    wall.paste(mirrored(wall.crop(box)), (round(212 * share), box[1]))
    wall = sunk(wall, round(10 * share))
    pixels = np.asarray(wall).copy()
    pixels[~outline(wall.size, share)] = 0

    return Image.fromarray(pixels)


def far():
    """Low woods all along the far shore."""
    out = woods(588, [(-8, 178, 97, 15, 13), (150, 330, 97, 9, 10), (300, 596, 97, 14, 12)], PALE_WOODS, 31)

    return lying(out, {'row': 99, 'deep': 14, 'water': '#c4d3cb', 'seed': 33}, 20)


def five_towers():
    """The wall with its five towers, long and low in silver haze."""
    out = blank(588)
    stand(out, relit(temple(236), PALE, 9), 154, 98)
    out = woods_over(out, [(132, 168, 98, 7, 9), (376, 420, 98, 9, 10)], PALE_WOODS, 32)

    return lying(out, {'row': 99, 'deep': 18, 'water': '#c4d3cb', 'seed': 35}, 20)


def lying(canvas, look, colours):
    """The canvas with all that stands on row `row` mirrored in the water under it, and a bright shore."""
    row = look['row']
    seen = canvas.crop((0, max(0, row - look['deep'] - 4), canvas.width, row))
    columns = np.nonzero(np.asarray(seen)[..., 3].any(axis=0))[0]
    out = mirror(canvas, seen, 0, row, {'share': 0.35, **look})

    return few(shoreline(out, columns[0], columns[-1], row, '#f2f0da', look['seed'] + 1, 0.55), colours)


def woods_over(canvas, stretches, tones, seed):
    canvas.alpha_composite(woods(canvas.width, stretches, tones, seed))

    return canvas


def middle():
    """A low wooded point, then a nearer reach of the wall with its faces, broken off at its near end."""
    out = woods(907, [(404, 590, 104, 13, 12), (806, 915, 104, 30, 19)], MIDDLE_WOODS, 41)
    for x, size, row in [(414, 420, 104), (432, 450, 105), (846, 450, 105), (872, 420, 104)]:
        kinds = palms(size)
        stand(out, relit(kinds[x % len(kinds)], MIDDLE, 6), x, row)

    stand(out, relit(mirrored(fig(280)), MIDDLE, 7), 812, 105)
    stand(out, relit(reach(270), MIDDLE, 11), 560, 105)
    out = woods_over(out, [(400, 584, 105, 8, 10), (640, 690, 105, 6, 9), (800, 915, 105, 15, 15)], MIDDLE_WOODS, 42)

    return lying(out, {'row': 106, 'deep': 28, 'water': '#8fb4b0', 'seed': 43}, 26)


def west_front(width):
    """The temple without the tree at its near corner: only the serpent's head stands there over the roof."""
    front = np.asarray(temple(width)).copy()
    front[:SERPENT[0], :FRONT_TOWER] = 0
    front[SERPENT[0]:FRONT_ROOF, SERPENT[1]:FRONT_TOWER] = 0
    corner = front[:FRONT_ROOF, :SERPENT[1]]
    red, green = corner[..., 0].astype(int), corner[..., 1].astype(int)
    corner[(red < green) & (red + green > 110)] = 0

    return max(pieces(Image.fromarray(front), 1, 40), key=lambda piece: piece.width)


def near():
    """The west front on its bank: towers with faces, trees between them, its image under it. Nothing stands
    before its first tower, where the sun goes down behind the roof as the boat comes in."""
    out = woods(1470, [(930, 1150, 121, 15, 15)], NEAR_WOODS, 51)
    stand(out, aired(fig(300), '#b9cbc8', 0.3, 12), 976, 121)
    stand(out, aired(west_front(460), '#b9cbc8', 0.2, 26), 1100, 121)
    out = woods_over(out, [(918, 1112, 122, 14, 14)], NEAR_WOODS, 52)

    return lying(out, {'row': 123, 'deep': 54, 'water': '#5b9496', 'seed': 53}, 32)
