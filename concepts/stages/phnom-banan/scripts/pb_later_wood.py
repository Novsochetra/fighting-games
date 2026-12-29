"""The wood of the scenes past the bridge: the planks of the cliff walk and the bar across the stair's head out of the
painted old bamboo, and the shine and the orange taken off what the paintings hold (carts, crates, the palisade). Run
after pb_true_pixels.py, before pb_poles_over.py; the first pictures are kept in the cache.

    ~/flux3-env/bin/python -B pb_later_wood.py
"""
import shutil

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, CACHE, save
from pb_bamboo_parts import blank, crossed_rope, deck_run
from pb_bamboo_sheet import enlarged, on_pixels, through_pixelize
from pb_bridge_calm import LIGHT, cloth
from pb_bridge_span import HEIGHT, LONG, PIVOT, TOLL, WALK, WIDTH, toll
from pb_pole_layer import sunned, toned
from pb_river_calm import dull, moved

SPRITES = BACKDROPS.parents[1] / 'sprites/lake'
INKS, FIRE_INKS = 8, 16
# the stair's bar: its picture, the column its post stands in, how far its long end reaches
BAR, POST, REACH = (85, 68), 48, 44
# where the stair's cooking fire burns between the poles of its tripod: columns, first row
FIRE = (11, 41), 26


def weathered(colours):
    """painted wood keeps half its warmth: these scenes are red stone and evening sun"""
    red, green, blue = colours.T
    warm = (red > blue * 1.35) & (red >= green)
    old = dull(colours) * 0.56 + colours * 0.36

    return np.where(warm[:, None], old, colours)


def bamboo_rail(colours):
    """the orange of rope and rail alone; a flame and its lamp are lighter than that"""
    red, _, blue = colours.T
    orange = (red > blue * 1.9) & (colours @ LIGHT < 205)

    return np.where(orange[:, None], dull(colours) * 0.6 + colours * 0.28, colours)


PROPS = {**{f'dress/{name}': weathered for name in ('st-shelter', 'hide-juice-cart', 'hide-sack-sledge', 'hide-crates',
                                                    'hide-tub-sledge', 'zs-barrels', 'hide-boat', 'raider-gong')},
         'dress/rb-raider-boat': cloth}


def walk_tones(values):
    """a run of deck on the sunlit cliff: its walked pole paler than the pole under it"""
    out = toned(values, sunned)
    top = np.arange(len(values)) < 5
    out[top] = toned(values[top], lambda colours: sunned(colours) * 1.28)

    return out


def boards(order):
    """two lengths of old bamboo roped to the pole that stays in the rock under them"""
    sheet = blank(LONG, 16)
    sheet.alpha_composite(deck_run(LONG, order))
    knot = crossed_rope().resize((60, 90), Image.LANCZOS)
    for x in (30, 550):
        sheet.alpha_composite(knot, (x, 34))

    return sheet


def cliff_planks():
    """whole, shaking, and coming down in two"""
    sheet, out = boards((3, 1)), Image.new('RGBA', (WIDTH * 3, HEIGHT))
    run = walk_tones(on_pixels(sheet))
    for frame, slack in ((0, 0), (1, 2.6)):
        cell = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
        for x in range(LONG):
            down = WALK + round(slack * np.sin(np.pi * (x + 0.5) / LONG))
            cell[down:down + len(run), x + 1] = run[:, x]
        out.alpha_composite(Image.fromarray(cell), (frame * WIDTH, 0))

    fallen = blank(WIDTH, HEIGHT)
    for piece, degrees, spot in ((sheet.crop((0, 0, 300, 160)), 24, (0, 120)), (sheet.crop((340, 0, 640, 160)), -38, (350, 300))):
        fallen.alpha_composite(piece.rotate(degrees, Image.BICUBIC, expand=True), spot)
    out.alpha_composite(Image.fromarray(walk_tones(on_pixels(fallen))), (WIDTH * 2, 0))

    return out


def stair_bar():
    """the Riverbank's toll bar turned about, a shorter one"""
    whole = Image.fromarray(toned(toll(14, REACH), lambda colours: colours * 0.74)).transpose(Image.FLIP_LEFT_RIGHT)
    left = TOLL[0] - 1 - PIVOT[0] - POST

    return whole.crop((left, TOLL[1] - BAR[1], left + BAR[0], TOLL[1]))


def tripod(frame):
    """the poles over the stair's cooking fire alone: pot, stones and flame stay as they are"""
    name = f'dress/st-cooking-fire-{frame}'
    moved(name, lambda colours: colours)
    picture = np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))
    ys, xs = np.mgrid[0:picture.shape[0], 0:picture.shape[1]]
    (left, right), first = FIRE
    lean = (ys - first) * 0.52
    poles = (ys < first) | (xs < left + 6 - lean) | (xs > right - 6 + lean)
    out = np.where(poles[..., None], toned(picture, straw), picture)

    return on_pixels(enlarged(Image.fromarray(out)))


def straw(colours):
    return dull(colours) * 0.66 + colours * 0.2


def sheet_moved(name, change):
    path, first = SPRITES / f'{name}.png', CACHE / f'busy-{name}.png'
    if not first.exists():
        shutil.copy(path, first)
    pixels = np.asarray(Image.open(first).convert('RGBA')).copy()
    Image.fromarray(toned(pixels, change)).save(path, optimize=True)


def build():
    for name, change in PROPS.items():
        moved(name, change)
    for look in range(8):
        moved(f'ride/pb-hoist-{look}', bamboo_rail)
    sheet_moved('pb-barricade', weathered)
    fires = through_pixelize('stair-fire', FIRE_INKS, lambda: [tripod(frame) for frame in range(4)])
    for frame, fire in enumerate(fires):
        save(Image.fromarray(fire), f'dress/st-cooking-fire-{frame}.png')
    planks, bar = through_pixelize('bamboo-cliff-walk', INKS, lambda: (cliff_planks(), stair_bar()))
    save(planks, SPRITES / 'pb-cliff-planks.png')
    save(bar, 'dress/st-toll-bar.png')


if __name__ == '__main__':
    build()
