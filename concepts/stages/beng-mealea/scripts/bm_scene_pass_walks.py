"""The upper road of the passages: what is left of the galleries' inner cornice, a length on the wall over the
outer gallery, two over the hall on its pillars with a break between them where the day falls through, and one
over the thorns. The game lays the zone's light over them (bm_scene_pass_light.py).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_walks.py
"""
from bm_art import save
from bm_inks import KRAMA, TARP, in_light
from bm_props_covers import SCARF, SCARF_INKS
from bm_props_matter import drawn, lay
from bm_scene_pass_ledges import ledge
from bm_scene_pass_stone import INKS, painted

TALL = 46
# (width, its corbels' middles, seed, (a root's column, how far down, how thick))
WALKS = {
    'cornice-80': (80, (9, 42, 72), 3, ((25, 30, 3), (57, 18, 2), (61, 34, 3))),
    'walk-64': (64, (12, 53), 5, ((4, 22, 2), (31, 34, 3), (36, 20, 2))),
    'walk-96': (96, (10, 71), 8, ((28, 20, 2), (47, 36, 3), (52, 24, 2), (90, 28, 3))),
    'shelf-64': (64, (10, 54), 12, ((24, 26, 2), (39, 35, 3))),
}

# somebody who slept up there left his krama knotted over the edge, past where the day comes through: how far along
KNOTTED = {'walk-96': 58}


def walk(name):
    wide, corbels, seed, hung = WALKS[name]
    out = ledge(wide, TALL, corbels, seed, hung)

    return lay(out, drawn(SCARF, SCARF_INKS), KNOTTED[name], 0) if name in KNOTTED else out


if __name__ == '__main__':
    inks = {**INKS, 'krama': in_light(KRAMA, 'pass'), 'tarp': in_light(TARP, 'pass')}
    for name in WALKS:
        print(save(painted(walk(name), inks), f'backdrops/beng-mealea/decks/pass-{name}.png'))
