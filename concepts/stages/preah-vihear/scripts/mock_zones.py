"""One screen of each walking zone, its layers stacked as the game stacks them, to look at.

    python3 mock_zones.py <out folder> [<scale>]
"""
import sys
from pathlib import Path

from PIL import Image

import backdrops
import mock_kits
import tiles

ZONES = {
    'foot': ('back-foot', 'foot', ['foot-far', 'foot-mid', 'foot-near'], 'foot-front'),
    'stairs': ('back-ridge', 'stairs', ['stairs-far', 'stairs-mid', 'stairs-near'], 'stairs-front'),
    'causeway': ('back-ridge', 'cause', ['causeway-far', 'causeway-mid', 'causeway-near'], 'causeway-front'),
    'edge': ('back-edge', 'edge', ['edge-clouds', 'edge-sanctuary'], 'edge-front'),
}
SHIFT = {'far': 30, 'mid': 90, 'near': 200, 'front': 300, 'clouds': 10, 'sanctuary': 0}


def stack(sky, kit, back, front, layers):
    screen = sky.convert('RGBA').crop((0, 0, 384, 216))
    for name in back:
        layer = layers[name]
        shift = SHIFT[name.split('-')[-1]] % max(1, layer.width - 384)
        screen.alpha_composite(layer.crop((shift, 0, shift + 384, 216)))
    mock_kits.lay_run(screen, *kit, 0, 384, mock_kits.GROUND)
    screen.paste(mock_kits.HERO[:3], (180, mock_kits.GROUND - 30, 184, mock_kits.GROUND))
    layer = layers[front]
    screen.alpha_composite(layer.crop((SHIFT['front'], 0, SHIFT['front'] + 384, 216)), (0, 12))

    return screen


if __name__ == '__main__':
    out = Path(sys.argv[1])
    scale = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    skies, layers, kits = backdrops.skies(), backdrops.layers(), tiles.kits()
    for zone, (sky, kit, back, front) in ZONES.items():
        screen = stack(skies[sky], kits[kit], back, front, layers)
        screen.resize((384 * scale, 216 * scale), Image.Resampling.NEAREST).save(out / f'mock-zone-{zone}.png')
    for name, layer in layers.items():
        print(name, layer.size)
