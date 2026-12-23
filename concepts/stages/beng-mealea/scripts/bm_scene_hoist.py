"""The shaft of the block hoist: up between the heap's own stones, first out of the raiders' lamps, then out
of all light but the evening's, slate going to blue-jade on the way.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist.py

`ride/hoist-back` is the far wall of the shaft, `ride/hoist-shaft` the heap on both its sides, open between,
`ride/hoist-join` the cornice over the hall's last row, `ride/hoist-rim` the underside of the court. All go
across the screen with the deck, so they are as much wider than it as the deck goes. The court's own mouth of
the shaft is cut from `hoist-back` (bm_scene_sanctuary_shaft.py): make it again after this.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import noise
from bm_props_matter import lay
from bm_save import BACKDROPS, home_of
from bm_scene_hoist_day import breach_view, fallen_day
from bm_scene_hoist_drifts import DRIFTS, cavity, dug
from bm_scene_hoist_foot import cornice, footed
from bm_scene_hoist_lamps import lamplit
from bm_scene_hoist_light import in_gloom, painted
from bm_scene_hoist_moon import moonlit, slabs
from bm_scene_hoist_peg import tied
from bm_scene_hoist_parts import LAMPS, SHELF, TALL, WIDE, WINDOW, carved, pillar, posts, roots, window
from bm_scene_hoist_rim import rim
from bm_scene_hoist_root import great_root, under_the_rim
from bm_scene_hoist_things import THINGS
from bm_scene_hoist_wall import back
from bm_scene_pass_ledges import ledge
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import painted as inked

FOLDER = 'backdrops/beng-mealea/ride'
# how light a stone of its sides is that is neither lit nor in the shade
EVEN = 0.31
# the open shaft: its left and right side from the rim down
LEFT = ((0, 208), (120, 197), (300, 205), (430, 200), (520, 207), (684, 209))
RIGHT = ((0, 408), (140, 424), (300, 416), (430, 424), (560, 414), (684, 408))


def edges():
    return [np.interp(np.arange(TALL), *zip(*side)) for side in (LEFT, RIGHT)]


def sides():
    """The heap on both sides, whole blocks down to the open shaft."""
    left, right = (edge[:, None] for edge in edges())
    x = np.arange(WIDE)[None]
    torn = [8 * noise((TALL, 16), (17, 16), seed)[0][:, None] + 4 * noise((TALL, 16), (6, 16), seed + 1)[0][:, None] for seed in (61, 67)]

    return edged(rubble(WIDE, TALL, 3, where=(x < left - 7 + torn[0]) | (x > right + 7 + torn[1]), inside=0.7, form=0.45))


def edged(out):
    """Light along whatever faces the shaft from the right, and the dark under every overhang."""
    solid = ~np.isnan(out.light)
    toward = solid & ~np.roll(solid, 1, 1)
    toward[:, 0] = False
    out.light[toward] = np.maximum(out.light[toward], 0.7)
    away = solid & ~np.roll(solid, -1, 1)
    away[:, -1] = False
    out.light[away] = 0.08

    return out


def depth_of_day(drawing):
    """The heap is in the shade of the court over it, takes the evening under its rim, and loses it going down."""
    y = np.arange(drawing.height)[:, None]
    light = drawing.light * np.interp(y, (0, 44, 80, 150, 330, 520, TALL), (0.3, 0.38, 0.62, 0.92, 0.72, 0.62, 0.6))
    # where the climb is longest nothing else tells its stones apart: what is lit of them more so, their gaps deeper
    more = np.interp(y, (110, 180, 400, 470), (0, 0.4, 0.4, 0))
    drawing.light = np.clip(light + (light - EVEN) * more, 0.03, 0.86)

    return drawing


def heap():
    out = depth_of_day(sides())
    for thing, x, y in ((carved(), 474, 190), (window(), *WINDOW), (pillar(), 142, 300)):
        thing.light *= 0.86
        lay(out, thing, x, y)

    under_the_rim(roots(out))
    slabs(out)
    posts(out)
    for drift in DRIFTS:
        dug(out, drift)

    return out


def in_the_window(shape):
    """The hollow of the gallery's window: a lamp on its sill lights all of that, and the stones round it a little."""
    y, x = np.indices(shape)
    left, top = WINDOW

    return (x >= left) & (x < left + window().width) & (y >= top) & (y < top + window().height)


def shaft():
    drawing = heap()
    pixels, light = footed(painted(drawing), np.nan_to_num(drawing.light), edges())
    image = Image.fromarray(pixels)
    image.alpha_composite(inked(ledge(94, 44, (12, 47, 82), 6, ((30, 24, 2), (66, 30, 3)))), SHELF)
    for name, x, y in THINGS:
        thing = Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')
        image.alpha_composite(thing, (x, y - thing.height))

    tied(image)
    pixels = in_gloom(np.asarray(image), day=fallen_day())
    for drift, lamp in zip(DRIFTS, LAMPS):
        pixels = lamplit(pixels, lamp, cavity(drift))

    ledge_lamp, window_lamp = LAMPS[2:]
    pixels = lamplit(pixels, ledge_lamp, np.ones(light.shape, bool), 84, 66)
    pixels = lamplit(pixels, window_lamp, in_the_window(light.shape), 58, 84, leaks=0.62)
    pixels = moonlit(breach_view(pixels), light)
    root = great_root()
    pixels = np.where(root[..., 3:] > 0, root, pixels)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    print(save(Image.fromarray(back(edges())), f'{FOLDER}/hoist-back.png', most=900))
    print(save(cornice(), f'{FOLDER}/hoist-join.png', most=900))
    print(save(rim(), f'{FOLDER}/hoist-rim.png', most=900))
    print(save(shaft(), f'{FOLDER}/hoist-shaft.png', most=3200))
