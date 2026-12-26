"""The scenery layers of the Gallop, into assets/backdrops/neak-pean/; the Edge and the Causeway have
their own, from np_zone_edge.py and np_zone_causeway_sky.py.

    cd concepts/stages/neak-pean/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_layers_water.py
"""
import np_layers_water_gallop as gallop
from np_art import save
from np_gallop_lake import calm_plate, lanes
from np_gallop_sky import gallop_shore, gallop_sky

LAYERS = ('isle0', 'isle1', 'isle2', 'far', 'trees', 'mid', 'near')


def build():
    save(calm_plate().convert('RGB'), 'gallop-plate.png')
    save(lanes(), 'fx/gallop-lanes.png')
    save(gallop_sky(), 'gallop-sky.png')
    save(gallop_shore(), 'gallop-shore.png')

    for layer in LAYERS:
        picture = getattr(gallop, layer)()
        out = save(picture, f'gallop-{layer}.png')
        print(out.name, picture.size, out.stat().st_size)


if __name__ == '__main__':
    build()
