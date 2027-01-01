"""The road's two gates: the village's at its start and the temple's small rose one at its end, each seen three-quarters
on, its doorway in the side wall. A door's picture has two pixels for each of the game's, so each pixel is laid down twice and
the gate is as coarse as the ground it stands on.

    props/doors/banteay-srei-dawn{,-out}.png, props/doors/banteay-srei-village{,-out}.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_gates.py
"""
from PIL import Image

from sd_art import GAME, MISSION, cleared, graded, save, trimmed
from sd_one_sheet import pixelized

DOORS = GAME / 'sprites/props/doors'
RENDER_SCALE = 2
# painting, painted pixels to one of the game's, colours, tone
GATES = {
    'banteay-srei-dawn': ('rose-gate', 8, 20, {'multiply': (0.88, 0.86, 0.8), 'saturation': 0.64}),
    'banteay-srei-village': ('village-gate', 8, 20, {'multiply': (0.86, 0.86, 0.82), 'saturation': 0.72}),
}
# the one the hero sees on this road is laid as painted, its light from the left
AT_THE_START = {'banteay-srei-village'}


def turned(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


if __name__ == '__main__':
    for name, (source, cell, colours, tone) in GATES.items():
        painted = graded(trimmed(cleared(Image.open(MISSION / f'chatgpt/gate/{source}.png'))), **tone)
        size = round(painted.width / cell), round(painted.height / cell)
        [gate] = pixelized(f'gate-{name}', [(painted, size)], colours)
        coarse = gate.resize((gate.width * RENDER_SCALE, gate.height * RENDER_SCALE), Image.NEAREST)
        way_in, way_out = (coarse, turned(coarse)) if name in AT_THE_START else (turned(coarse), coarse)
        save(way_out, DOORS / f'{name}.png')
        save(way_in, DOORS / f'{name}-out.png')
        print(name, gate.size)
