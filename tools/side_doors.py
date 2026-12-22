"""Build the side-on doors that end every road but the Tonle Sap's.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 tools/side_doors.py [<paintings>]

reads the Krea paintings of concepts/stages/side-doors/scripts/batch3.json (by default from
~/ComfyUI-Shared/output/side-doors/), keys each picked one off its magenta, scales it so its doorway
stands DOOR_HEIGHT sprite pixels tall, folds it to a palette of its own and writes it and its
turned-round twin, the next road's way in, to apps/web/games/steel-and-dust-2/assets/sprites/props/doors/;
the Bayon's twin also in the Tonle Sap's night. It prints each door's numbers for
src/data/doors.js: the doorway, the columns its steps climb and its feet.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 tools/side_doors.py --own [<name> ...]

builds only the doors painted in a mission's own batch (OWN_PAINTINGS), all of them or those named.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'concepts/stages/phnom-kulen/scripts'))
sys.path.insert(0, str(ROOT / 'tools'))
from kulen_cut import fold, main_part, resized, unmixed  # noqa: E402
from tonle_sap_sprites import night  # noqa: E402

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/side-doors'
OUT = ROOT / 'apps/web/games/steel-and-dust-2/assets/sprites/props/doors'
# the hero stands about 60 sprite pixels tall: a doorway a third again leaves room over its head
DOOR_HEIGHT = 80
# a building stands on the road at GROUND_Y 184 and no taller than the screen above it, the
# doorway a little shorter where the building would be taller
MOST_HEIGHT = 360
COLOURS = 40
# how far a pixel's colour may stray from the doorway's own and still be the doorway
HOLE_TOLERANCE = 8
# a row painted across this much of the picture is ground, not building
BAND = 0.9
# the try of batch3.json each door is cut from, and a painting pixel inside its doorway, or the
# doorway's own box where Krea shaded its dark too unevenly to run out from a pixel
PICKS = {
    'pine-ridge': ('j', (408, 582)),
    'old-grove': ('g', (449, 548)),
    'bamboo-pass': ('h', (423, 617)),
    'raider-camp': ('h', (466, 540)),
    'ember-woods': ('h', (390, 478, 433, 648)),
    'firefly-hollow': ('h', (447, 554)),
    'sandstorm-pass': ('g', (428, 556)),
    'iron-works': ('h', (398, 513)),
    'mirage-temple': ('g', (368, 448, 410, 648)),
    'warden-fortress': ('g', (429, 576)),
    'angkor-wat': ('h', (301, 675, 342, 864)),
    'bayon': ('g', (295, 684, 327, 859)),
    'phnom-kulen': ('j', (303, 758, 337, 896)),
}
# doors painted in their own mission's batch: its folder under ~/ComfyUI-Shared/output, the
# painting, a pixel inside its doorway (or its box), whether a lamp painted purple on it turns to
# timber, and the painting's rows from which down a ground line Krea drew under it is cleared
OWN_PAINTINGS = {
    'koh-ker-in': ('koh-ker', 'kk-door-entry', (384, 597), True, None),
    'koh-ker': ('koh-ker', 'kk-door-end', (382, 545, 445, 732), False, 935),
    'sambor-prei-kuk': ('sambor-prei-kuk', 'sp-door-end-b', (371, 417, 441, 684), False, None),
}


def doorway(painting, inside):
    # [left, top, right, bottom] of the doorway around the painting's pixel `inside`: Krea paints
    # it one flat dark colour, so it runs out from there along the row and the column until that
    # colour ends, over a speck or two of noise
    values = np.asarray(painting).astype(int)
    x, y = inside
    colour = np.median(values[y - 4:y + 5, x - 4:x + 5].reshape(-1, 3), axis=0)
    hole = np.abs(values - colour).max(axis=2) <= HOLE_TOLERANCE

    def reach(step_x, step_y):
        def inside_hole(distance):
            spot_x, spot_y = x + step_x * distance, y + step_y * distance
            on_picture = 0 <= spot_x < hole.shape[1] and 0 <= spot_y < hole.shape[0]
            return on_picture and hole[spot_y, spot_x]

        distance = 0
        while any(inside_hole(distance + gap) for gap in (1, 2, 3)):
            distance += 1

        return distance

    return [x - reach(-1, 0), y - reach(0, -1), x + reach(1, 0) + 1, y + reach(0, 1) + 1]


def steps(image, sill):
    # the columns the hero climbs over from the road to the doorway's sill: from the building's
    # first painted column to the first painted as high as the sill. Krea's steps often climb past
    # the sill to the top of a wall, so the climb is never steeper than they are
    alpha = np.asarray(image.getchannel('A')) > 0
    rise = alpha.shape[0] - 1 - sill
    tops = [alpha.shape[0] - int(np.argmax(column)) if column.any() else 0 for column in alpha.T]
    foot = next(x for x, top in enumerate(tops) if top > 0)
    head = next(x for x, top in enumerate(tops) if top >= rise)

    return [foot, max(head, foot + rise)]


def without_band(image):
    # some paintings stand the building on a strip of ground run right across the picture: the road
    # is the game's own, so the rows painted almost edge to edge are cleared from the bottom up
    values = np.asarray(image).copy()
    painted = (values[..., 3] > 0).sum(axis=1)
    bottom = len(painted)
    while bottom and painted[bottom - 1] > BAND * values.shape[1]:
        bottom -= 1
    values[bottom:] = 0

    return Image.fromarray(values, 'RGBA')


def even(image):
    # a prop is drawn at half scale, so its sprite must be an even number of pixels wide; a column
    # off the left keeps the paint on both edges
    return image.crop((1, 0, image.width, image.height)) if image.width % 2 else image


def door(name, take, inside, painting=None):
    painting = painting or Image.open(PAINTINGS / f'door-{name}-{take}_00001_.png').convert('RGB')
    box = list(inside) if len(inside) == 4 else doorway(painting, inside)

    keyed = without_band(unmixed(painting))
    _, painted_top, _, painted_bottom = keyed.getchannel('A').getbbox()
    scale = min(DOOR_HEIGHT / (box[3] - box[1]), MOST_HEIGHT / (painted_bottom - painted_top))
    building = main_part(resized(keyed, scale))

    left, top, right, bottom = building.getchannel('A').getbbox()
    sprite = fold(building.crop((left, top, right, bottom)), COLOURS)
    shift = left + sprite.width % 2
    sprite = even(sprite)

    opening = [round(box[0] * scale) - shift, round(box[1] * scale) - top,
               round(box[2] * scale) - shift, round(box[3] * scale) - top]

    return sprite, {'width': sprite.width, 'feetY': sprite.height - 1, 'opening': opening,
                    'steps': steps(sprite, opening[3])}


def at_night(image):
    values = np.asarray(image).copy()
    for y, x in zip(*np.nonzero(values[..., 3])):
        values[y, x, :3] = night(tuple(int(channel) for channel in values[y, x, :3]), 1)

    return Image.fromarray(values, 'RGBA')


def save(image, path):
    # a door has only COLOURS colours and clear, so it keeps them in a palette, at a third the bytes
    values = np.asarray(image).copy()
    values[values[..., 3] == 0] = 0
    colours, indices = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    indexed = Image.fromarray(indices.reshape(values.shape[:2]).astype(np.uint8), 'P')
    indexed.putpalette(colours[:, :3].flatten().tolist())
    indexed.info['transparency'] = bytes(colours[:, 3].tolist())
    indexed.save(path, optimize=True)


def unpurpled(image):
    # Krea paints an iron lamp purple-grey; it is folded onto warm timber at its own lightness
    timber = np.array([(58, 42, 34), (90, 62, 42), (138, 98, 56), (184, 137, 90), (216, 180, 124)])
    values = np.asarray(image).astype(int).copy()
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    purple = (values[..., 3] > 0) & (blue > green + 12) & (red > green + 4)
    light = values[..., :3].mean(axis=2)
    index = np.clip((light / 255 * len(timber) * 1.3).astype(int), 0, len(timber) - 1)
    values[purple, :3] = timber[index[purple]]

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def own_door(name):
    folder, file, inside, lamp, line = OWN_PAINTINGS[name]
    painting = Image.open(Path.home() / f'ComfyUI-Shared/output/{folder}/{file}_00001_.png').convert('RGB')

    if line:
        values = np.asarray(painting).copy()
        values[line:] = (255, 0, 255)
        painting = Image.fromarray(values)

    sprite, numbers = door(name, None, inside, painting)
    sprite = unpurpled(sprite) if lamp else sprite

    save(sprite, OUT / f'{name}.png')
    save(ImageOps.mirror(sprite), OUT / f'{name}-out.png')
    print(name, numbers)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (take, inside) in PICKS.items():
        sprite, numbers = door(name, take, inside)
        save(sprite, OUT / f'{name}.png')
        turned = ImageOps.mirror(sprite)
        save(turned, OUT / f'{name}-out.png')
        if name == 'bayon':
            save(at_night(turned), OUT / 'bayon-out-night.png')
        print(name, numbers)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--own':
        for own in sys.argv[2:] or OWN_PAINTINGS:
            own_door(own)
    else:
        if len(sys.argv) > 1:
            PAINTINGS = Path(sys.argv[1])
        main()
