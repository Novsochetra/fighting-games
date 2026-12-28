"""The causeway's carved things: the two serpent heads, the older one mossed, their rail, and the piers
that carry the broken road.

    ~/flux3-env/bin/python bc_zone_causeway_stones.py
"""
import numpy as np
from PIL import Image

from bc_art import painting, pieces, save
from bc_dress_morning_tools import blank, finished, mirrored, ordered, trim
from bc_kit_tones import noise
from bc_zone_causeway_tones import HONEY, MOSS, colours, light_of, ramped

HEAD = (40, 30, 500, 690)
RAIL = (550, 400, 1625, 690)
# the serpent stands on a low foot: these rows of its tall pedestal are left out
FOOT_ROWS = (89, 105)
HEAD_TALL = 111
SUNLIT = '#fbf0c8'
# what stands behind the raiders on the flat keeps clear of their dark
PALE_WALL = ('#3d5450', '#5c6e62', '#7d876f', '#999a7c', '#b0ac8a', '#c6be9a')


def without_rows(picture, first, last):
    out = blank(picture.width, picture.height - (last - first))
    out.paste(picture.crop((0, 0, picture.width, first)), (0, 0))
    out.paste(picture.crop((0, last, picture.width, picture.height)), (0, first))

    return out


def honeyed(picture):
    """The serpent's gold in the road's honey."""
    return ramped(picture, (HONEY,), (), lift=0.88)


def rimmed(picture):
    """The sun stands high on the left: a lit edge wherever the stone meets the sky on that side."""
    values = np.asarray(picture).copy()
    solid = np.pad(values[..., 3] > 0, 2)
    inner = solid[2:-2, 2:-2]
    # one row or column in from the dark line the painter put round it
    edge = inner & (~solid[2:-2, :-4] | ~solid[:-4, 2:-2]) & solid[2:-2, 1:-3] & solid[1:-3, 2:-2]
    values[edge, :3] = colours((SUNLIT,))[0]

    return Image.fromarray(values, 'RGBA')


def mossed(picture, seed, share):
    """Moss where the light falls on it, in soft pads."""
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    size = (picture.width, picture.height)
    pad = noise(size, (11, 8), seed) + 0.6 * noise(size, (4, 3), seed + 1)
    light = light_of(values[..., :3].astype(float))
    grown = solid & (pad > share) & (light > 60)
    steps = np.clip((light - 80) / 150 * len(MOSS), 0, len(MOSS) - 1).astype(int)
    values[grown, :3] = colours(MOSS)[steps[grown]]

    return Image.fromarray(values, 'RGBA')


def serpent():
    head = ordered('serpent-heads', HEAD, HEAD_TALL)

    return honeyed(without_rows(head, *FOOT_ROWS))


def rail():
    """The serpent's body on five short posts, low enough to stand behind a man's chest."""
    return without_rows(honeyed(ordered('serpent-heads', RAIL, 43)), 17, 34)


def lowered(pier, parts):
    """A pier of the kit made low enough to stand under the broken road: (first, last) rows of it kept."""
    out = blank(pier.width, sum(last - first for first, last in parts))
    y = 0
    for first, last in parts:
        out.paste(pier.crop((0, first, pier.width, last)), (0, y))
        y += last - first

    return ramped(out, (PALE_WALL,), (), lift=0.7)


def piers():
    """Two stout piers with a lintel between them; one broad one; and what is left of a fourth."""
    broad, _, stump, pair = pieces(painting('tile-cause-piers'))
    ragged = np.asarray(lowered(stump, ((11, 37),))).copy()
    for x, worn in enumerate((9, 9, 9, 8, 8, 7, 7, 5, 4, 4, 2, 2, 0, 0, 0, 1, 1, 3, 3, 4, 6, 6, 7, 9, 9, 9, 9, 9)):
        ragged[:worn, x] = 0

    return {
        'cz-piers': mossed(lowered(pair, ((0, 13), (25, 44), (52, 66))), 3, 0.6),
        'cz-pier-broad': mossed(lowered(broad, ((0, 13), (26, 44), (93, 107))), 12, 0.6),
        'cz-pier-stump': mossed(Image.fromarray(ragged, 'RGBA'), 21, 0.5),
    }


if __name__ == '__main__':
    made = {
        'cz-serpent': rimmed(serpent()),
        'cz-serpent-old': mossed(rimmed(mirrored(serpent())), 5, 0.42),
        'cz-serpent-rail': mossed(rimmed(rail()), 8, 0.7),
        **piers(),
    }
    for name, picture in made.items():
        cut = finished(trim(picture))
        save(cut, f'dress/{name}.png')
        print(name, cut.size, len(cut.getcolors()))
