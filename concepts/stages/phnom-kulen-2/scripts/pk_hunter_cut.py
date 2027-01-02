"""The Prism Hunter's poses and loose things: plain cuts of ChatGPT's paintings, through Pixelize on one sheet for one set
of colours. Nothing is drawn on him.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_hunter_cut.py

ChatGPT never painted him quite as large twice. `LARGE` tells how large he is in each pose beside the first, measured at
his head, his three eyes and the foot he stands on; each pose goes in at the size that makes them all the same man.

His mirrors and the plates that come off him share his own colours; the dart, the flash and the dust have a set of theirs.

His three mirrors hang free in every painting, so they are cut apart from him, once, and `spots.json` keeps where they hang
in each pose: in the game they hang there again, and can fly off and come back.
"""
import json

import numpy as np
from PIL import Image

from pk_art import MISSION, cleared, labelled, raw_path
from pk_calm import calm, share_alone
from pk_one_sheet import pixelized

OUT = MISSION / 'art/hunter'
COLOURS = 30
GRAIN = 0.16
# painted pixels in one of the sheet, which has two for each of the game's: standing he is 773 painted, 104 in the game
SCALE = 773 / 208
POSES = (
    ('hunter-1-stand', 'rest', 'breath'), ('hunter-2-run', 'stride', 'pass'), ('hunter-3-jump', 'crouch', 'leap'),
    ('hunter-4-stab', 'drawn', 'thrust'), ('hunter-5-aim', 'opens', 'aim'), ('hunter-6-call', 'call', 'sweep'),
    ('hunter-7-hop-rest', 'lunge', 'kneel'), ('hunter-8-hurt-end', 'asleep', 'beaten'),
)
LARGE = {
    'rest': 1, 'breath': 1, 'stride': 0.94, 'pass': 0.94, 'crouch': 1, 'leap': 1, 'drawn': 0.845, 'thrust': 0.845,
    'opens': 0.94, 'aim': 1, 'call': 0.94, 'sweep': 0.94, 'lunge': 1.02, 'kneel': 1.03, 'asleep': 1.22, 'beaten': 1.22,
}
# what lies further back than this share of his body is no part of him
BACK = 0.7
LOOSE = 40
MIRROR = 2000

THINGS = {
    # name: box in the painting, painted pixels in one of the sheet, quarter turns
    'mirror': ((228, 60, 356, 312), 5.2, 0), 'mirror-turned': ((536, 60, 680, 312), 5.2, 0),
    'mirror-edge': ((866, 60, 906, 312), 5.2, 0), 'mirror-cracked': ((1106, 60, 1238, 312), 5.2, 0),
    'dart': ((174, 580, 396, 700), 5.2, 1), 'flash': ((638, 330, 852, 536), 5.2, 0),
    'dust': ((936, 384, 1196, 492), 4.6, 0),
    'plate-1': ((528, 570, 820, 706), SCALE, 0), 'plate-2': ((902, 566, 1096, 710), SCALE, 0), 'plate-3': ((1168, 596, 1312, 696), SCALE, 0),
}


def beside(cells):
    grown = cells.copy()
    grown[1:] |= cells[:-1]
    grown[:-1] |= cells[1:]
    grown[:, 1:] |= cells[:, :-1]
    grown[:, :-1] |= cells[:, 1:]

    return grown


def parts_of(name):
    """what hangs together in a painting, as one mask for each part, largest first; a part's thin rim stays with it"""
    whole = cleared(Image.open(raw_path(f'boss/{name}')))
    pixels = np.asarray(whole)
    solid = pixels[..., 3] > 0
    labels, count = labelled(solid[::2, ::2])
    masks = [(labels == label).repeat(2, 0).repeat(2, 1)[: whole.height, : whole.width] for label in range(1, count + 1)]
    masks = [beside(beside(mask)) & solid for mask in masks]

    return pixels, sorted(masks, key=np.sum, reverse=True)


def box_of(masks):
    down, across = np.nonzero(np.logical_or.reduce(masks))

    return across.min(), down.min(), across.max() + 1, down.max() + 1


def cut(pixels, masks):
    mine = np.logical_or.reduce(masks)
    half = Image.fromarray(np.where(mine[..., None], pixels, 0).astype(np.uint8))

    return half.crop(box_of(masks))


def his_and_theirs(masks):
    """his body with the splinters that come loose of it at his end, and his mirrors from the top down"""
    left, _, right, _ = box_of(masks[:1])
    back = left + (right - left) * BACK
    is_his = [i == 0 or np.nonzero(mask)[1].mean() < back for i, mask in enumerate(masks)]
    mirrors = [mask for mask, his in zip(masks, is_his) if not his and mask.sum() > MIRROR]

    return [mask for mask, his in zip(masks, is_his) if his], sorted(mirrors, key=lambda mask: np.nonzero(mask)[0].mean())


def halves(name):
    """the two poses of one painting: every part goes to the side its middle is on"""
    pixels, masks = parts_of(name)
    middle = pixels.shape[1] / 2 + 12
    sides = [[], []]
    for mask in masks:
        if mask.sum() > LOOSE:
            sides[int(np.nonzero(mask)[1].mean() > middle)].append(mask)

    return pixels, [his_and_theirs(side) for side in sides]


def sized(picture, scale):
    return picture, tuple(max(1, round(side / scale)) for side in picture.size)


def spot_of(mirror, body, scale):
    """the middle of a mirror from the top left of his body, in pixels of the sheet"""
    left, top, right, bottom = box_of([mirror])
    corner = box_of(body)

    return [round(((left + right) / 2 - corner[0]) / scale), round(((top + bottom) / 2 - corner[1]) / scale)]


def painted():
    """{name: (the painting's cut, its size on the sheet)} of every pose and the three mirrors, and where these hang"""
    found, spots = {}, {}
    for name, *poses in POSES:
        pixels, sides = halves(name)
        for pose, (body, mirrors) in zip(poses, sides):
            scale = SCALE * LARGE[pose]
            found[pose] = sized(cut(pixels, body), scale)
            spots[pose] = [spot_of(mirror, body, scale) for mirror in mirrors]
            if pose == 'rest':
                found.update({f'hanging-{i + 1}': sized(cut(pixels, [mirror]), scale) for i, mirror in enumerate(mirrors)})

    return found, spots


def thing(name):
    box, scale, turns = THINGS[name]
    picture = cleared(Image.open(raw_path('boss/hunter-things'))).crop(box)
    picture = picture.crop(picture.getbbox())

    return sized(picture.transpose(Image.ROTATE_90) if turns else picture, scale)


def finished(name, parts):
    for key, picture in zip(parts, pixelized(name, list(parts.values()), COLOURS, agent='Prism Hunter')):
        picture = calm(picture, GRAIN)
        picture.save(OUT / f'{key}.png', optimize=True)
        print(f'{key:15s}', picture.size, 'alone', round(share_alone(picture), 3))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    poses, spots = painted()
    (OUT / 'spots.json').write_text(json.dumps(spots, indent=2) + '\n')
    his = [name for name in THINGS if name.startswith(('mirror', 'plate'))]
    finished('hunter', poses | {name: thing(name) for name in his})
    finished('hunter-things', {name: thing(name) for name in THINGS if name not in his})
