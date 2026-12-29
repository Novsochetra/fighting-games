"""The scenery behind and before the day zones, into `assets/backdrops/phnom-banan/`:

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_layers_day.py [sky|glints|hill|river|bridge|stair|cliff]
"""
import importlib
import sys

from pb_art import save

# module, then the picture each of its functions paints
PICTURES = {
    'sky': ('pb_layers_day_sky', {'plate': 'river-plate'}),
    'glints': ('pb_layers_day_sky', {'glints': 'river-glints'}),
    'river': ('pb_layers_day_river', {'far': 'river-far', 'mid': 'river-mid', 'near': 'river-near', 'front': 'river-front'}),
    'bridge': ('pb_layers_day_bridge', {'far': 'bridge-far', 'mid': 'bridge-mid', 'front': 'bridge-front'}),
    'stair': ('pb_layers_day_stair', {
        'plate': 'valley-plate', 'far': 'stair-far', 'towers': 'stair-towers', 'mid': 'stair-mid', 'near': 'stair-near',
        'front': 'stair-front',
    }),
    'cliff': ('pb_layers_day_cliff', {'spurs': 'cliff-spurs', 'face': 'cliff-face', 'front': 'cliff-front'}),
}


def paint(name):
    if name == 'hill':
        from pb_layers_day_hill import WIDTHS, hill
        for step in range(len(WIDTHS)):
            save(hill(step), f'hill-{step}.png')
        return

    module, pictures = PICTURES[name]
    module = importlib.import_module(module)
    for function, picture in pictures.items():
        done = getattr(module, function)()
        save(done, f'{picture}.png')
        print(picture, done.size)


if __name__ == '__main__':
    for name in sys.argv[1:] or ['sky', 'glints', 'hill', 'river', 'bridge', 'stair', 'cliff']:
        paint(name)
